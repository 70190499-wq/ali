import os
import sqlite3

from catalog import PRODUCT_PHOTO_PATHS, PRODUCT_SKUS, PRODUCTS

ROOT_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.abspath(os.environ.get(
    "ALYN_DB_PATH", os.path.join(os.path.dirname(__file__), "alyn.db")
))
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "schema.sql")

def catalog_records():
    for index, base in enumerate(PRODUCTS):
        title, category, price, compare_at, badge, _ = base
        sku = PRODUCT_SKUS[index]
        image_path = PRODUCT_PHOTO_PATHS[sku]
        yield (
            index + 1,
            sku,
            title,
            category,
            price,
            compare_at,
            badge,
            image_path,
        )


os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
conn = sqlite3.connect(DB_PATH)
with open(SCHEMA_PATH, "r", encoding="utf-8") as schema_file:
    conn.executescript(schema_file.read())

for record in catalog_records():
    product_id, sku, title, category, price, compare_at, badge, image_path = record
    conn.execute(
        """INSERT INTO products
           (id, sku, title, category, price_pkr, compare_at_pkr, badge, stock, image_path)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
           ON CONFLICT(id) DO UPDATE SET
             sku = excluded.sku,
             title = excluded.title,
             category = excluded.category,
             price_pkr = excluded.price_pkr,
             compare_at_pkr = excluded.compare_at_pkr,
             badge = excluded.badge,
             image_path = excluded.image_path""",
        (
            product_id,
            sku,
            title,
            category,
            price,
            compare_at,
            badge,
            8 + ((product_id - 1) * 5 % 24),
            image_path,
        ),
    )

conn.execute(
    """INSERT OR IGNORE INTO orders
       (order_number, customer_name, city, total_pkr, status, payment_method, payment_status)
       VALUES (?, ?, ?, ?, ?, ?, ?)""",
    ("ALYN-100421", "Bilal Ahmed", "Lahore", 15850, "Out for Delivery",
     "Cash on Delivery (PKR)", "Pending")
)
conn.execute(
    """INSERT OR IGNORE INTO orders
       (order_number, customer_name, city, total_pkr, status, payment_method, payment_status)
       VALUES (?, ?, ?, ?, ?, ?, ?)""",
    ("ALYN-100409", "Zain Raza", "Islamabad", 24500, "Delivered",
     "Bank Transfer (IBFT)", "Paid")
)
conn.execute(
    """INSERT INTO order_status_history (order_id, status)
       SELECT o.id, o.status FROM orders o
       WHERE NOT EXISTS (
           SELECT 1 FROM order_status_history h WHERE h.order_id = o.id
       )"""
)
conn.commit()
conn.close()
print("Initialized ALYN database with 54 products and sample orders.")
