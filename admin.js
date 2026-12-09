const ORDER_STATUSES = [
  "Order Confirmed",
  "Dispatched via Courier",
  "Out for Delivery",
  "Delivered",
  "Cancelled"
];
const PAYMENT_STATUSES = ["Pending", "Paid", "Failed", "Refunded"];
const dashboardState = { authorization: "", orders: [] };

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, (character) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;"
  })[character]);
}

function formatPkr(amount) {
  return `PKR ${Number(amount || 0).toLocaleString("en-PK")}`;
}

function showMessage(element, message) {
  element.textContent = message;
  element.classList.remove("hidden");
}

async function adminRequest(url, options = {}) {
  const headers = {
    Authorization: dashboardState.authorization,
    ...(options.body ? { "Content-Type": "application/json" } : {}),
    ...options.headers
  };
  const response = await fetch(url, { ...options, headers });
  const body = await response.json().catch(() => ({}));
  if (!response.ok) {
    const message = body.error || (response.status === 403
      ? "Access denied (403 Forbidden). Check that you are signed in to the correct store and have admin access."
      : `Request failed (${response.status}).`);
    const error = new Error(message);
    error.status = response.status;
    throw error;
  }
  return body;
}

function selectOptions(options, selected) {
  return options.map((option) => `
    <option value="${escapeHtml(option)}" ${option === selected ? "selected" : ""}>
      ${escapeHtml(option)}
    </option>
  `).join("");
}

function renderOrders() {
  const query = document.getElementById("order-search").value.trim().toLowerCase();
  const statusFilter = document.getElementById("status-filter").value;
  const visibleOrders = dashboardState.orders.filter((order) => {
    const matchesText = `${order.order_number} ${order.customer_name} ${order.city}`
      .toLowerCase().includes(query);
    return matchesText && (statusFilter === "All" || order.status === statusFilter);
  });
  const table = document.getElementById("orders-table");
  table.innerHTML = visibleOrders.map((order) => {
    const items = order.items.length
      ? order.items.map((item) => `${item.quantity} × ${escapeHtml(item.title)}`).join("<br>")
      : "Order details unavailable";
    const placed = order.created_at
      ? new Date(`${order.created_at.replace(" ", "T")}Z`).toLocaleString()
      : "—";
    return `
      <tr data-order="${escapeHtml(order.order_number)}">
        <td><span class="order-number">${escapeHtml(order.order_number)}</span></td>
        <td><span class="customer-name">${escapeHtml(order.customer_name)}</span><span class="subline">${escapeHtml(order.city)}</span></td>
        <td><span class="items-detail">${items}</span></td>
        <td class="total">${formatPkr(order.total_pkr)}</td>
        <td>
          <span class="subline">${escapeHtml(order.payment_method)}</span>
          <select class="table-select payment-select" data-field="paymentStatus" aria-label="Payment status for ${escapeHtml(order.order_number)}">
            ${selectOptions(PAYMENT_STATUSES, order.payment_status)}
          </select>
        </td>
        <td>
          <select class="table-select" data-field="status" aria-label="Order status for ${escapeHtml(order.order_number)}">
            ${selectOptions(ORDER_STATUSES, order.status)}
          </select>
        </td>
        <td><span class="subline">${escapeHtml(placed)}</span></td>
        <td><button class="save-order" type="button" data-action="save">Save</button></td>
      </tr>
    `;
  }).join("");
  document.getElementById("empty-orders").classList.toggle("hidden", visibleOrders.length > 0);
}

async function loadDashboard() {
  const errorBox = document.getElementById("dashboard-error");
  errorBox.classList.add("hidden");
  try {
    const [summary, orders] = await Promise.all([
      adminRequest("/api/admin/summary"),
      adminRequest("/api/admin/orders")
    ]);
    dashboardState.orders = orders;
    document.getElementById("metric-orders").textContent = summary.order_count;
    document.getElementById("metric-active").textContent = summary.active_orders || 0;
    document.getElementById("metric-paid").textContent = formatPkr(summary.paid_revenue_pkr);
    document.getElementById("metric-pending").textContent = formatPkr(summary.pending_pkr);
    renderOrders();
    return true;
  } catch (error) {
    showMessage(errorBox, error.message);
    if (error.status === 401 || error.status === 503) {
      dashboardState.authorization = "";
      document.getElementById("dashboard-section").classList.add("hidden");
      document.getElementById("login-section").classList.remove("hidden");
      document.getElementById("logout-button").classList.add("hidden");
    }
    return false;
  }
}

document.getElementById("login-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const loginError = document.getElementById("login-error");
  loginError.classList.add("hidden");
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;
  const credentials = new TextEncoder().encode(`${username}:${password}`);
  const binaryCredentials = Array.from(credentials, (byte) => String.fromCharCode(byte)).join("");
  dashboardState.authorization = `Basic ${btoa(binaryCredentials)}`;
  document.getElementById("password").value = "";

  const valid = await loadDashboard();
  if (valid) {
    document.getElementById("login-section").classList.add("hidden");
    document.getElementById("dashboard-section").classList.remove("hidden");
    document.getElementById("logout-button").classList.remove("hidden");
  } else {
    showMessage(loginError, document.getElementById("dashboard-error").textContent);
    document.getElementById("dashboard-error").classList.add("hidden");
  }
});

document.getElementById("logout-button").addEventListener("click", () => {
  dashboardState.authorization = "";
  dashboardState.orders = [];
  document.getElementById("dashboard-section").classList.add("hidden");
  document.getElementById("login-section").classList.remove("hidden");
  document.getElementById("logout-button").classList.add("hidden");
  document.getElementById("username").focus();
});

document.getElementById("refresh-button").addEventListener("click", loadDashboard);
document.getElementById("order-search").addEventListener("input", renderOrders);
document.getElementById("status-filter").addEventListener("change", renderOrders);

document.getElementById("orders-table").addEventListener("click", async (event) => {
  const button = event.target.closest("[data-action='save']");
  if (!button) return;
  const row = button.closest("tr");
  const orderNumber = row.dataset.order;
  const payload = {};
  row.querySelectorAll("select[data-field]").forEach((select) => {
    payload[select.dataset.field] = select.value;
  });
  button.disabled = true;
  button.textContent = "Saving…";
  try {
    await adminRequest(`/api/admin/orders/${encodeURIComponent(orderNumber)}`, {
      method: "PATCH",
      body: JSON.stringify(payload)
    });
    await loadDashboard();
  } catch (error) {
    showMessage(document.getElementById("dashboard-error"), error.message);
  } finally {
    button.disabled = false;
    button.textContent = "Save";
  }
});
