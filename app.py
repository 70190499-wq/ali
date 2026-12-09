from functools import wraps
from contextlib import contextmanager
import hmac
import os
import re
import sqlite3
import subprocess
import sys

from flask import Flask, jsonify, request, send_from_directory


ROOT_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_PATH = os.path.join(ROOT_PATH, "frontend")
DATABASE_PATH = os.path.join(ROOT_PATH, "database")
DB_PATH = os.path.abspath(os.environ.get(
    "ALYN_DB_PATH", os.path.join(DATABASE_PATH, "alyn.db")
))
SCHEMA_PATH = os.path.join(DATABASE_PATH, "schema.sql")
SEED_PATH = os.path.join(DATABASE_PATH, "seed_db.py")
PAYMENT_METHODS = {"Cash on Delivery (PKR)", "Bank Transfer (IBFT)"}
ORDER_STATUSES = {
    "Order Confirmed",
    "Dispatched via Courier",
    "Out for Delivery",
    "Delivered",
    "Cancelled",
}
PAYMENT_STATUSES = {"Pending", "Paid", "Failed", "Refunded"}

app = Flask(__name__, static_folder=FRONTEND_PATH, static_url_path="")


def get_db():
    connection = sqlite3.connect(DB_PATH, timeout=10)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


@contextmanager
def db_connection():
    connection = get_db()
    try:
        with connection:
            yield connection
    finally:
        connection.close()


def initialize_database():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with open(SCHEMA_PATH, "r", encoding="utf-8") as schema_file:
        schema = schema_file.read()

    with db_connection() as connection:
        connection.executescript(schema)
        existing_columns = {
            row["name"] for row in connection.execute("PRAGMA table_info(orders)")
        }
        migrations = {
            "payment_method": "TEXT NOT NULL DEFAULT 'Cash on Delivery (PKR)'",
            "payment_status": "TEXT NOT NULL DEFAULT 'Pending'",
            "created_at": "TEXT NOT NULL DEFAULT ''",
            "updated_at": "TEXT NOT NULL DEFAULT ''",
        }
        for column, definition in migrations.items():
            if column not in existing_columns:
                connection.execute(
                    f"ALTER TABLE orders ADD COLUMN {column} {definition}"
                )
        connection.execute(
            "UPDATE orders SET created_at = datetime('now') WHERE created_at = ''"
        )
        connection.execute(
            "UPDATE orders SET updated_at = datetime('now') WHERE updated_at = ''"
        )
        connection.execute(
            """INSERT INTO order_status_history (order_id, status)
               SELECT o.id, o.status FROM orders o
               WHERE NOT EXISTS (
                   SELECT 1 FROM order_status_history h WHERE h.order_id = o.id
               )"""
        )
    subprocess.run([sys.executable, SEED_PATH], check=True)


def require_admin(handler):
    @wraps(handler)
    def wrapped(*args, **kwargs):
        username = os.environ.get("ALYN_ADMIN_USER")
        password = os.environ.get("ALYN_ADMIN_PASSWORD")
        if not username or not password:
            return jsonify({
                "error": "Admin login is not configured. Set ALYN_ADMIN_USER and ALYN_ADMIN_PASSWORD."
            }), 503

        credentials = request.authorization
        valid_user = credentials and hmac.compare_digest(
            credentials.username or "", username
        )
        valid_password = credentials and hmac.compare_digest(
            credentials.password or "", password
        )
        if not (valid_user and valid_password):
            response = jsonify({"error": "Admin credentials are invalid."})
            response.status_code = 401
            return response
        return handler(*args, **kwargs)

    return wrapped


def serialize_order(connection, row):
    order = dict(row)
    order["items"] = [
        dict(item)
        for item in connection.execute(
            """SELECT product_id AS productId, sku, product_title AS title,
                      quantity, unit_price_pkr AS unitPricePkr
               FROM order_items WHERE order_id = ? ORDER BY id""",
            (order["id"],),
        ).fetchall()
    ]
    order["timeline"] = [
        dict(item)
        for item in connection.execute(
            """SELECT status AS step, created_at AS time
               FROM order_status_history WHERE order_id = ? ORDER BY id""",
            (order["id"],),
        ).fetchall()
    ]
    return order


@app.route("/")
def index():
    return send_from_directory(FRONTEND_PATH, "index.html")


@app.route("/admin")
@app.route("/admin/")
def admin():
    return send_from_directory(FRONTEND_PATH, "admin.html")


@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "brand": "ALYN", "tagline": "Style That Defines You."})


@app.route("/api/products")
def list_products():
    with db_connection() as connection:
        rows = connection.execute("SELECT * FROM products ORDER BY id ASC").fetchall()
    return jsonify([dict(row) for row in rows])


@app.route("/api/orders", methods=["POST"])
def create_order():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "A JSON order body is required."}), 400

    order_number = data.get("orderNumber")
    customer_name = data.get("customer")
    city = data.get("city")
    payment_method = data.get("paymentMethod")
    items = data.get("items")
    if not isinstance(order_number, str) or not re.fullmatch(r"ALYN-\d{6}", order_number):
        return jsonify({"error": "A valid order number is required."}), 400
    if not isinstance(customer_name, str) or not customer_name.strip() or len(customer_name) > 120:
        return jsonify({"error": "Enter a valid customer name (up to 120 characters)."}), 400
    if not isinstance(city, str) or not city.strip() or len(city) > 100:
        return jsonify({"error": "Enter a valid city (up to 100 characters)."}), 400
    if not isinstance(payment_method, str) or payment_method not in PAYMENT_METHODS:
        return jsonify({"error": "Choose a supported payment method."}), 400
    if not isinstance(items, list) or not items or len(items) > 50:
        return jsonify({"error": "An order must contain between 1 and 50 items."}), 400

    quantities = {}
    for item in items:
        product_id = item.get("productId") if isinstance(item, dict) else None
        quantity = item.get("quantity") if isinstance(item, dict) else None
        if (
            isinstance(product_id, bool)
            or not isinstance(product_id, int)
            or isinstance(quantity, bool)
            or not isinstance(quantity, int)
            or quantity < 1
            or quantity > 50
        ):
            return jsonify({"error": "Each order item needs a valid product and quantity."}), 400
        quantities[product_id] = quantities.get(product_id, 0) + quantity
        if quantities[product_id] > 50:
            return jsonify({"error": "A product quantity cannot exceed 50."}), 400

    try:
        with db_connection() as connection:
            connection.execute("BEGIN IMMEDIATE")
            order_items = []
            subtotal = 0
            for product_id, quantity in quantities.items():
                product = connection.execute(
                    "SELECT id, sku, title, price_pkr, stock FROM products WHERE id = ?",
                    (product_id,),
                ).fetchone()
                if product is None:
                    connection.rollback()
                    return jsonify({"error": f"Product {product_id} was not found."}), 400
                if product["stock"] < quantity:
                    connection.rollback()
                    return jsonify({"error": f"Not enough stock for {product['title']}."}), 409
                subtotal += product["price_pkr"] * quantity
                order_items.append((product, quantity))

            shipping = 0 if subtotal >= 8500 else 350
            total = subtotal + shipping
            order_cursor = connection.execute(
                """INSERT INTO orders
                   (order_number, customer_name, city, total_pkr, status, payment_method, payment_status)
                   VALUES (?, ?, ?, ?, 'Order Confirmed', ?, 'Pending')""",
                (order_number, customer_name.strip(), city.strip(), total, payment_method),
            )
            connection.execute(
                "INSERT INTO order_status_history (order_id, status) VALUES (?, ?)",
                (order_cursor.lastrowid, "Order Confirmed"),
            )
            for product, quantity in order_items:
                connection.execute(
                    """INSERT INTO order_items
                       (order_id, product_id, sku, product_title, quantity, unit_price_pkr)
                       VALUES (?, ?, ?, ?, ?, ?)""",
                    (
                        order_cursor.lastrowid,
                        product["id"],
                        product["sku"],
                        product["title"],
                        quantity,
                        product["price_pkr"],
                    ),
                )
                connection.execute(
                    "UPDATE products SET stock = stock - ? WHERE id = ?",
                    (quantity, product["id"]),
                )
    except sqlite3.IntegrityError:
        return jsonify({"error": "That order number already exists."}), 409

    return jsonify({
        "ok": True,
        "orderNumber": order_number,
        "totalPkr": total,
        "paymentStatus": "Pending",
    }), 201


@app.route("/api/orders/<order_number>")
def track_order(order_number):
    with db_connection() as connection:
        row = connection.execute(
            "SELECT id, order_number, status FROM orders WHERE order_number = ?",
            (order_number,),
        ).fetchone()
        if row is None:
            return jsonify({"error": "Order not found"}), 404
        order = serialize_order(connection, row)
    return jsonify(order)


@app.route("/api/admin/summary")
@require_admin
def admin_summary():
    with db_connection() as connection:
        summary = connection.execute(
            """SELECT COUNT(*) AS order_count,
                      COALESCE(SUM(CASE WHEN payment_status = 'Paid' THEN total_pkr ELSE 0 END), 0) AS paid_revenue_pkr,
                      COALESCE(SUM(CASE WHEN payment_status = 'Pending' THEN total_pkr ELSE 0 END), 0) AS pending_pkr,
                      SUM(CASE WHEN status NOT IN ('Delivered', 'Cancelled') THEN 1 ELSE 0 END) AS active_orders
               FROM orders"""
        ).fetchone()
    return jsonify(dict(summary))


@app.route("/api/admin/orders")
@require_admin
def admin_orders():
    with db_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM orders ORDER BY datetime(created_at) DESC, id DESC"
        ).fetchall()
        orders = [serialize_order(connection, row) for row in rows]
    return jsonify(orders)


@app.route("/api/admin/orders/<order_number>", methods=["PATCH"])
@require_admin
def update_order(order_number):
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Provide at least one order update."}), 400
    if any(key not in {"status", "paymentStatus"} for key in data):
        return jsonify({"error": "Only order and payment statuses can be updated."}), 400
    if "status" in data and (
        not isinstance(data["status"], str) or data["status"] not in ORDER_STATUSES
    ):
        return jsonify({"error": "The selected order status is not supported."}), 400
    if "paymentStatus" in data and (
        not isinstance(data["paymentStatus"], str)
        or data["paymentStatus"] not in PAYMENT_STATUSES
    ):
        return jsonify({"error": "The selected payment status is not supported."}), 400

    updates = []
    values = []
    if "status" in data:
        updates.append("status = ?")
        values.append(data["status"])
    if "paymentStatus" in data:
        updates.append("payment_status = ?")
        values.append(data["paymentStatus"])
    updates.append("updated_at = datetime('now')")
    values.append(order_number)

    with db_connection() as connection:
        existing = connection.execute(
            "SELECT id, status FROM orders WHERE order_number = ?", (order_number,)
        ).fetchone()
        if existing is None:
            return jsonify({"error": "Order not found."}), 404
        previous_status = existing["status"]
        connection.execute(
            f"UPDATE orders SET {', '.join(updates)} WHERE order_number = ?",
            values,
        )
        if "status" in data and data["status"] != previous_status:
            connection.execute(
                "INSERT INTO order_status_history (order_id, status) VALUES (?, ?)",
                (existing["id"], data["status"]),
            )
        row = connection.execute(
            "SELECT * FROM orders WHERE order_number = ?", (order_number,)
        ).fetchone()
        order = serialize_order(connection, row)
    return jsonify(order)


initialize_database()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "5000")), debug=False)
