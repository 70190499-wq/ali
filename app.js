const RATES = { PKR: 1, USD: 0.0036, GBP: 0.0028, AED: 0.0132 };
const SYMBOLS = { PKR: "PKR ", USD: "$", GBP: "£", AED: "AED " };

const CATEGORIES = [
  "Traditional",
  "Formal",
  "Casual & Contemporary",
  "Streetwear",
  "Outerwear, Footwear & Accessories"
];
const SEED_ITEMS = [
  ["ALYN-TRD-001", "Ivory Tonal Embroidered Cotton Kurta", "Traditional", 6890],
  ["ALYN-TRD-002", "Sandstone Bandhgala Ceremonial Suit", "Traditional", 18900],
  ["ALYN-TRD-003", "Espresso Wool-Blend Waistcoat Set", "Traditional", 7990],
  ["ALYN-TRD-004", "Sage Green Raw Silk Shalwar Kameez", "Traditional", 9490],
  ["ALYN-TRD-005", "Charcoal Boski Weave Kurta", "Traditional", 7490],
  ["ALYN-TRD-006", "Midnight Royal Navy Shalwar Kameez", "Traditional", 8890],
  ["ALYN-TRD-007", "Oatmeal Raw Silk Prince Coat", "Traditional", 16500],
  ["ALYN-TRD-008", "Antique Gold Tilla Embroidered Kurta", "Traditional", 8200],
  ["ALYN-TRD-009", "Teak Textured Nehru Vest", "Traditional", 6490],
  ["ALYN-TRD-010", "Hand-woven Pashmina Shawl (Ivory/Gold)", "Traditional", 12500],
  ["ALYN-FRM-011", "Crisp Poplin Non-Iron Dress Shirt", "Formal", 5490],
  ["ALYN-FRM-012", "Slate Twill Spread-Collar Shirt", "Formal", 5790],
  ["ALYN-FRM-013", "Charcoal Tailored Italian Wool Blazer", "Formal", 17900],
  ["ALYN-FRM-014", "Navy Wool-Blend Suit Trousers", "Formal", 6800],
  ["ALYN-FRM-015", "Camel Double-Breasted Wool Overcoat", "Formal", 24500],
  ["ALYN-FRM-016", "Black Double-Breasted Dinner Tuxedo", "Formal", 28900],
  ["ALYN-FRM-017", "Off-White Structured Linen Blazer", "Formal", 15200],
  ["ALYN-FRM-018", "Herringbone Tailored Formal Vest", "Formal", 6200],
  ["ALYN-FRM-019", "Hand-burnished Leather Oxford Shoes", "Formal", 12490],
  ["ALYN-FRM-020", "Espresso Leather Monk Strap Shoes", "Formal", 13200],
  ["ALYN-CAS-021", "Oatmeal Linen-Blend Resort Shirt", "Casual & Contemporary", 4890],
  ["ALYN-CAS-022", "Pique Knit Polo (Jet Black)", "Casual & Contemporary", 4290],
  ["ALYN-CAS-023", "Sage Linen Camp Collar Shirt", "Casual & Contemporary", 4690],
  ["ALYN-CAS-024", "Tailored Pleated Chino (Sand)", "Casual & Contemporary", 5990],
  ["ALYN-CAS-025", "Olive Garment-Dyed Casual Shirt", "Casual & Contemporary", 4990],
  ["ALYN-CAS-026", "French Terry Crewneck Sweater", "Casual & Contemporary", 5800],
  ["ALYN-CAS-027", "Navy Breton Stripe Casual Top", "Casual & Contemporary", 3890],
  ["ALYN-CAS-028", "Terracotta Waffle-Knit Henley", "Casual & Contemporary", 4200],
  ["ALYN-CAS-029", "Stone Cotton Gabardine Chinos", "Casual & Contemporary", 5490],
  ["ALYN-CAS-030", "Suede Chelsea Casual Boots (Tan)", "Casual & Contemporary", 14800],
  ["ALYN-STR-031", "420 GSM Boxy Heavyweight Hoodie", "Streetwear", 7990],
  ["ALYN-STR-032", "Utility Ripstop Cargo Pant (Olive)", "Streetwear", 6790],
  ["ALYN-STR-033", "Heavyweight Graphic Studio Tee (Ecru)", "Streetwear", 3290],
  ["ALYN-STR-034", "Washed Selvedge Loose Denim (Charcoal)", "Streetwear", 8490],
  ["ALYN-STR-035", "Nylon Technical Coach Jacket", "Streetwear", 11200],
  ["ALYN-STR-036", "Oversized Drop-Shoulder Sweatshirt", "Streetwear", 6490],
  ["ALYN-STR-037", "Technical Field Cargo Pant (Black)", "Streetwear", 6990],
  ["ALYN-STR-038", "Vintage-Washed Indigo Denim Jacket", "Streetwear", 9800],
  ["ALYN-STR-039", "Court White Leather Sneakers", "Streetwear", 10990],
  ["ALYN-STR-040", "Suede Retro Skate Sneakers", "Streetwear", 9500],
  ["ALYN-OUT-041", "Espresso Suede Bomber Jacket", "Outerwear, Footwear & Accessories", 22500],
  ["ALYN-OUT-042", "Technical Water-Repellent Mac Coat", "Outerwear, Footwear & Accessories", 19800],
  ["ALYN-OUT-043", "Cable-Knit Merino Wool Sweater", "Outerwear, Footwear & Accessories", 8900],
  ["ALYN-OUT-044", "Shearling-Collared Flight Jacket", "Outerwear, Footwear & Accessories", 24900],
  ["ALYN-FTW-045", "Handcrafted Peshawari Leather Sandals", "Outerwear, Footwear & Accessories", 7500],
  ["ALYN-FTW-046", "Espresso Leather Penny Loafers", "Outerwear, Footwear & Accessories", 11490],
  ["ALYN-FTW-047", "Classic Black Leather Derby Shoes", "Outerwear, Footwear & Accessories", 12200],
  ["ALYN-ACC-048", "ALYN Oud & Cedar Extrait (100ml)", "Outerwear, Footwear & Accessories", 8500],
  ["ALYN-ACC-049", "ALYN Bergamot & Musk EDP (100ml)", "Outerwear, Footwear & Accessories", 7990],
  ["ALYN-ACC-050", "Chronograph Steel & Leather Watch", "Outerwear, Footwear & Accessories", 14500],
  ["ALYN-ACC-051", "Braided Full-Grain Leather Belt", "Outerwear, Footwear & Accessories", 3800],
  ["ALYN-ACC-052", "Saffiano Leather Bifold Wallet", "Outerwear, Footwear & Accessories", 3490],
  ["ALYN-ACC-053", "Acetate Tortoise Sunglasses", "Outerwear, Footwear & Accessories", 4200],
  ["ALYN-ACC-054", "Waxed Canvas Weekend Duffel Bag", "Outerwear, Footwear & Accessories", 11800]
];

const PRODUCTS = SEED_ITEMS.map(([sku, title, category, pricePkr], idx) => {
  const image = `assets/products/catalog/${sku.toLowerCase()}.${sku === "ALYN-ACC-049" ? "svg" : "jpg"}`;
  return {
    id: idx + 1,
    sku,
    title,
    category,
    pricePkr,
    compareAtPkr: 0,
    badge: null,
    stock: 8 + ((idx * 5) % 24),
    image,
    styleReference: false
  };
});

const state = {
  currency: "PKR",
  category: "All",
  search: "",
  sort: "featured",
  cart: [{ productId: 1, qty: 1 }],
  wishlist: [1, 4, 9],
  compare: [2, 9],
  orders: {
    "ALYN-100421": {
      orderNumber: "ALYN-100421",
      customer: "Bilal Ahmed",
      city: "Lahore",
      totalPkr: 15850,
      status: "Out for Delivery",
      timeline: [
        { step: "Order Confirmed", time: "Day 1 · 10:15 AM" },
        { step: "Quality & Tailoring Check", time: "Day 1 · 04:40 PM" },
        { step: "Dispatched via Courier", time: "Day 2 · 11:20 AM" },
        { step: "Out for Delivery", time: "Today · 09:05 AM" }
      ]
    },
    "ALYN-100409": {
      orderNumber: "ALYN-100409",
      customer: "Zain Raza",
      city: "Islamabad",
      totalPkr: 24500,
      status: "Delivered",
      timeline: [
        { step: "Order Confirmed", time: "3 Days Ago" },
        { step: "Dispatched via Courier", time: "2 Days Ago" },
        { step: "Delivered", time: "Yesterday · 03:15 PM" }
      ]
    }
  },
};

function formatMoney(pkr) {
  const rate = RATES[state.currency] || 1;
  const sym = SYMBOLS[state.currency] || "PKR ";
  const val = state.currency === "PKR" ? Math.round(pkr).toLocaleString() : (pkr * rate).toFixed(2);
  return `${sym}${val}`;
}

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, (character) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;"
  })[character]);
}

function getProduct(id) {
  return PRODUCTS.find((p) => p.id === id);
}

function renderProducts() {
  const grid = document.getElementById("product-grid");
  const term = state.search.trim().toLowerCase();
  let list = PRODUCTS.filter((p) => {
    const matchCat = state.category === "All" || p.category === state.category;
    const matchTerm = !term || p.title.toLowerCase().includes(term) || p.sku.toLowerCase().includes(term) || p.category.toLowerCase().includes(term);
    return matchCat && matchTerm;
  });

  if (state.sort === "price-asc") list.sort((a, b) => a.pricePkr - b.pricePkr);
  if (state.sort === "price-desc") list.sort((a, b) => b.pricePkr - a.pricePkr);
  if (state.sort === "name-asc") list.sort((a, b) => a.title.localeCompare(b.title));

  grid.innerHTML = list.map((p) => `
    <article class="product-card">
      <div class="product-media">
        ${p.styleReference ? `<span class="badge">Style reference</span>` : p.badge ? `<span class="badge">${p.badge}</span>` : ""}
        <img src="${p.image}" alt="${p.styleReference ? `Editorial style reference for ${p.title}; not an exact product photo` : p.title}" loading="lazy" />
      </div>
      <div class="product-body">
        <div class="product-cat">${p.category}</div>
        <h3 class="product-title">${p.title}</h3>
        <div class="product-sku">SKU: ${p.sku} · Stock: ${p.stock}</div>
        <div class="price-row">
          <span>${formatMoney(p.pricePkr)}</span>
          ${p.compareAtPkr ? `<span class="compare-price">${formatMoney(p.compareAtPkr)}</span>` : ""}
        </div>
        <div class="card-actions">
          <button type="button" class="primary-btn" onclick="addToCart(${p.id})" ${p.stock < 1 ? "disabled" : ""}>
            ${p.stock < 1 ? "Sold Out" : "Add to Bag"}
          </button>
          <button type="button" class="outline-btn" onclick="toggleWishlist(${p.id})">
            ${state.wishlist.includes(p.id) ? "Saved" : "Save"}
          </button>
          <button type="button" class="pill-btn" onclick="toggleCompare(${p.id})">
            ${state.compare.includes(p.id) ? "Comparing" : "Compare"}
          </button>
        </div>
      </div>
    </article>
  `).join("");
}

function addToCart(id) {
  const prod = getProduct(id);
  if (!prod || prod.stock < 1) return;
  const existing = state.cart.find((c) => c.productId === id);
  if (existing) {
    existing.qty = Math.min(prod.stock, existing.qty + 1);
  } else {
    state.cart.push({ productId: id, qty: 1 });
  }
  syncCounts();
  openDrawer("cart");
}

function toggleWishlist(id) {
  if (state.wishlist.includes(id)) {
    state.wishlist = state.wishlist.filter((x) => x !== id);
  } else {
    state.wishlist.push(id);
  }
  syncCounts();
  renderProducts();
}

function toggleCompare(id) {
  if (state.compare.includes(id)) {
    state.compare = state.compare.filter((x) => x !== id);
  } else if (state.compare.length < 3) {
    state.compare.push(id);
  }
  syncCounts();
  renderProducts();
}

function syncCounts() {
  const totalQty = state.cart.reduce((sum, item) => sum + item.qty, 0);
  document.getElementById("cart-count").textContent = totalQty;
  document.getElementById("wishlist-count").textContent = state.wishlist.length;
  document.getElementById("compare-count").textContent = state.compare.length;
}

function openDrawer(mode) {
  const drawer = document.getElementById("drawer");
  const title = document.getElementById("drawer-title");
  const body = document.getElementById("drawer-body");
  const footer = document.getElementById("drawer-footer");
  drawer.classList.remove("hidden");

  if (mode === "wishlist") {
    title.textContent = `Saved Wishlist (${state.wishlist.length})`;
    body.innerHTML = state.wishlist.length ? state.wishlist.map((id) => {
      const p = getProduct(id);
      return `<div class="admin-row">
        <div><strong>${p.title}</strong><br/><span class="muted">${formatMoney(p.pricePkr)}</span></div>
        <div>
          <button type="button" class="primary-btn" onclick="addToCart(${p.id})">Move to Bag</button>
          <button type="button" class="outline-btn" onclick="toggleWishlist(${p.id}); openDrawer('wishlist');">Remove</button>
        </div>
      </div>`;
    }).join("") : "<p class='muted'>No saved items yet.</p>";
    footer.innerHTML = "";
    return;
  }

  title.textContent = "Shopping Bag";
  let subtotal = 0;
  body.innerHTML = state.cart.length ? state.cart.map((item) => {
    const p = getProduct(item.productId);
    subtotal += p.pricePkr * item.qty;
    return `<div class="admin-row">
      <div><strong>${p.title}</strong><br/><span class="muted">${formatMoney(p.pricePkr)} × ${item.qty}</span></div>
      <div>
        <button type="button" class="outline-btn" onclick="changeQty(${p.id}, -1)">-</button>
        <button type="button" class="outline-btn" onclick="changeQty(${p.id}, 1)">+</button>
      </div>
    </div>`;
  }).join("") : "<p class='muted'>Your bag is currently empty.</p>";

  const shipping = subtotal >= 8500 || subtotal === 0 ? 0 : 350;
  footer.innerHTML = `
    <div class="admin-row"><span>Subtotal</span><strong>${formatMoney(subtotal)}</strong></div>
    <div class="admin-row"><span>Shipping</span><span>${shipping === 0 ? "Complimentary" : formatMoney(shipping)}</span></div>
    <div class="admin-row"><span>Total</span><strong>${formatMoney(subtotal + shipping)}</strong></div>
    <button type="button" class="primary-btn" style="width:100%;margin-top:0.75rem;" onclick="openCheckoutModal()" ${subtotal === 0 ? "disabled" : ""}>Proceed to Checkout</button>
  `;
}

function changeQty(id, delta) {
  const item = state.cart.find((c) => c.productId === id);
  const prod = getProduct(id);
  if (!item || !prod) return;
  item.qty += delta;
  if (item.qty <= 0) {
    state.cart = state.cart.filter((c) => c.productId !== id);
  } else {
    item.qty = Math.min(prod.stock, item.qty);
  }
  syncCounts();
  openDrawer("cart");
}

function openCheckoutModal() {
  closeDrawer();
  const modal = document.getElementById("modal");
  document.getElementById("modal-title").textContent = "ALYN Checkout";
  document.getElementById("modal-body").innerHTML = `
    <form id="checkout-form" style="display:grid;gap:0.75rem;">
      <label>Full Name <input type="text" id="co-name" required placeholder="e.g. Hamza Tariq" style="width:100%;margin-top:0.25rem;" /></label>
      <label>City <input type="text" id="co-city" required placeholder="Lahore / Karachi / Islamabad" style="width:100%;margin-top:0.25rem;" /></label>
      <label>Payment Method
        <select id="co-payment" style="width:100%;margin-top:0.25rem;">
          <option value="Cash on Delivery (PKR)">Cash on Delivery (PKR)</option>
          <option value="Bank Transfer (IBFT)">Bank Transfer (IBFT)</option>
        </select>
      </label>
      <button type="submit" class="primary-btn">Place Order & Generate Tracking ID</button>
    </form>
  `;
  modal.classList.remove("hidden");

  document.getElementById("checkout-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const customer = document.getElementById("co-name").value.trim();
    const city = document.getElementById("co-city").value.trim();
    const subtotal = state.cart.reduce((sum, i) => sum + getProduct(i.productId).pricePkr * i.qty, 0);
    const shipping = subtotal >= 8500 ? 0 : 350;
    const paymentMethod = document.getElementById("co-payment").value;
    const orderNumber = `ALYN-${Math.floor(100500 + Math.random() * 899000)}`;
    const items = state.cart.map((item) => ({
      productId: item.productId,
      quantity: item.qty
    }));

    try {
      const response = await fetch("/api/orders", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ orderNumber, customer, city, paymentMethod, items })
      });
      const result = await response.json();
      if (!response.ok) throw new Error(result.error || "Could not save your order.");

      const totalPkr = result.totalPkr || subtotal + shipping;
      state.cart.forEach((item) => {
        const product = getProduct(item.productId);
        if (product) product.stock = Math.max(0, product.stock - item.qty);
      });
      state.orders[orderNumber] = {
        orderNumber,
        customer,
        city,
        totalPkr,
        status: "Order Confirmed",
        paymentMethod,
        paymentStatus: result.paymentStatus,
        timeline: [{ step: "Order Confirmed", time: "Just now" }]
      };
      state.cart = [];
      syncCounts();
      renderProducts();
    } catch (error) {
      const existingMessage = document.getElementById("checkout-error");
      if (existingMessage) existingMessage.remove();
      const message = document.createElement("p");
      message.id = "checkout-error";
      message.className = "muted";
      message.setAttribute("role", "alert");
      message.textContent = `Your order was not placed: ${error.message}`;
      document.getElementById("checkout-form").prepend(message);
      return;
    }

    document.getElementById("modal-body").innerHTML = `
      <h4>Order Confirmed — <code>${escapeHtml(orderNumber)}</code></h4>
      <p>Thank you, <strong>${escapeHtml(customer)}</strong> (${escapeHtml(city)}). Total: <strong>${formatMoney(state.orders[orderNumber].totalPkr)}</strong>.</p>
      <p class="muted">Payment status: <strong>${escapeHtml(state.orders[orderNumber].paymentStatus)}</strong> · ${escapeHtml(paymentMethod)}</p>
      <p class="muted">You can track this order immediately in the Order Status Tracker using <code>${escapeHtml(orderNumber)}</code>.</p>
      <button type="button" class="primary-btn" onclick="document.getElementById('track-input').value='${escapeHtml(orderNumber)}'; closeModal(); document.getElementById('track-form').requestSubmit();">Track ${escapeHtml(orderNumber)}</button>
    `;
  });
}

function openCompareModal() {
  const modal = document.getElementById("modal");
  document.getElementById("modal-title").textContent = "Compare Selected Items";
  const items = state.compare.map(getProduct).filter(Boolean);
  document.getElementById("modal-body").innerHTML = items.length ? `
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:1rem;">
      ${items.map((p) => `
        <div class="product-card" style="padding:0.85rem;">
          <img src="${p.image}" alt="${p.title}" style="height:140px;object-fit:cover;border-radius:8px;" />
          <h4 style="margin:0.5rem 0 0.25rem;">${p.title}</h4>
          <div class="muted">${p.category} · ${p.sku}</div>
          <div style="margin:0.5rem 0;"><strong>${formatMoney(p.pricePkr)}</strong></div>
          <button type="button" class="primary-btn" onclick="addToCart(${p.id}); closeModal();">Add to Bag</button>
        </div>
      `).join("")}
    </div>
  ` : "<p class='muted'>Select up to 3 products using the Compare button to compare them side by side.</p>";
  modal.classList.remove("hidden");
}

function closeDrawer() {
  document.getElementById("drawer").classList.add("hidden");
}

function closeModal() {
  document.getElementById("modal").classList.add("hidden");
}

document.getElementById("currency-select").addEventListener("change", (e) => {
  state.currency = e.target.value;
  renderProducts();
});
document.getElementById("search-input").addEventListener("input", (e) => {
  state.search = e.target.value;
  renderProducts();
});
document.getElementById("category-filter").addEventListener("change", (e) => {
  state.category = e.target.value;
  renderProducts();
});
document.getElementById("sort-filter").addEventListener("change", (e) => {
  state.sort = e.target.value;
  renderProducts();
});

document.querySelectorAll(".main-nav a[data-cat]").forEach((a) => {
  a.addEventListener("click", () => {
    state.category = a.dataset.cat;
    document.getElementById("category-filter").value = a.dataset.cat;
    renderProducts();
  });
});

document.getElementById("open-cart-btn").addEventListener("click", () => openDrawer("cart"));
document.getElementById("open-wishlist-btn").addEventListener("click", () => openDrawer("wishlist"));
document.getElementById("hero-compare-btn").addEventListener("click", openCompareModal);
document.getElementById("close-drawer-btn").addEventListener("click", closeDrawer);
document.getElementById("drawer-backdrop").addEventListener("click", closeDrawer);
document.getElementById("close-modal-btn").addEventListener("click", closeModal);
document.getElementById("modal-backdrop").addEventListener("click", closeModal);

document.getElementById("track-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  const code = document.getElementById("track-input").value.trim().toUpperCase();
  const out = document.getElementById("track-result");
  out.textContent = "Looking up your order…";
  try {
    const response = await fetch(`/api/orders/${encodeURIComponent(code)}`);
    const found = await response.json();
    if (!response.ok) {
      out.textContent = found.error || `No order found for ${code}.`;
      return;
    }
    found.timeline = found.timeline || [];
    out.innerHTML = `
      <div><strong>Order ${escapeHtml(found.order_number || code)}</strong> — Status: <strong>${escapeHtml(found.status)}</strong></div>
      <div style="margin-top:0.5rem;">
        ${found.timeline.map((t) => `<div class="timeline-step"><span>${escapeHtml(t.step)}</span><span class="muted">${escapeHtml(t.time)}</span></div>`).join("")}
      </div>
    `;
  } catch (error) {
    out.textContent = `Could not connect to the order service: ${error.message}`;
  }
});

setInterval(() => {
  const el = document.getElementById("live-clock");
  if (el) el.textContent = new Date().toLocaleTimeString();
}, 1000);

syncCounts();
renderProducts();
fetch("/api/products")
  .then((response) => {
    if (!response.ok) throw new Error("Could not load products from the store.");
    return response.json();
  })
  .then((products) => {
    if (!Array.isArray(products) || !products.length) {
      throw new Error("The store returned an empty product catalogue.");
    }
    PRODUCTS.splice(0, PRODUCTS.length, ...products.map((product) => ({
      id: product.id,
      sku: product.sku,
      title: product.title,
      category: product.category,
      pricePkr: product.price_pkr,
      compareAtPkr: product.compare_at_pkr,
      badge: product.badge,
      stock: product.stock,
      image: product.image_path,
      styleReference: product.image_path.startsWith("assets/photos/")
    })));
    const syncMessage = document.getElementById("catalog-sync-message");
    syncMessage.classList.add("hidden");
    syncMessage.textContent = "";
    renderProducts();
  })
  .catch((error) => {
    console.error("Product catalogue could not be synchronized:", error);
    const syncMessage = document.getElementById("catalog-sync-message");
    syncMessage.textContent = "Live inventory is unavailable. Product availability may be out of date; please try again shortly.";
    syncMessage.classList.remove("hidden");
  });
