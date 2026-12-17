const $ = (s) => document.querySelector(s), view = $("#view");
const esc = (v) => String(v ?? "").replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const rs = (n) => "Rs " + Number(n).toLocaleString("en-PK", { maximumFractionDigits: 2 });
const say = (t) => { $("#msg").textContent = t; clearTimeout(say.t); say.t = setTimeout(() => ($("#msg").textContent = ""), 5000); };
const table = (heads, rows) => rows.length
  ? `<div class="scroll"><table><tr>${heads.map((h) => `<th>${h}</th>`).join("")}</tr>${rows.map((r) => `<tr>${r.map((c) => `<td>${c}</td>`).join("")}</tr>`).join("")}</table></div>`
  : "<p>Nothing to show.</p>";
let user, cart = [], billId;

const pages = {
  stock: ["Alerts", "inventory.view", async () => {
    const low = await api("/inventory/low-stock");
    const exp = user.permissions.includes("expiry.view") ? await api("/inventory/expiring?days=60") : null;
    return () => (view.innerHTML =
      (exp ? "<h2>Expired or expiring in 60 days</h2>" + table(["Medicine", "Batch", "Expiry", "Qty"], exp.items.map((b) =>
        [esc(b.medicine), esc(b.batch_number), `<span class="${b.expired ? "warn" : ""}">${esc(b.expiry_date)}${b.expired ? " (expired)" : ""}</span>`, b.quantity])) : "") +
      "<h2>Low stock</h2>" + table(["Medicine", "In stock", "Minimum"], low.items.map((m) => [esc(m.name), m.stock, m.min_stock_level])));
  }],
  sell: ["New sale", "sales.create", async () => () => {
    view.innerHTML = `<div class="split"><section><h2>Find medicine</h2><input type="search" id="q" placeholder="Name, ingredient or barcode"><div id="found"></div></section>
      <section><h2>Bill</h2><div id="cart"></div><label><input type="checkbox" id="rx"> Prescription checked</label>
      <p><select id="pay" aria-label="Payment method"><option value="cash">Cash</option><option value="card">Card</option></select> <button class="go" id="done">Complete sale</button></p></section></div>`;
    search("#found", (m) => {
      const line = cart.find((l) => l.id === m.id);
      line ? line.qty++ : cart.push({ id: m.id, name: m.name, price: m.selling_price, qty: 1 });
      billId = null; drawCart();
    });
    drawCart();
    $("#done").onclick = async (e) => {
      if (!cart.length) return say("Add a medicine to the bill first.");
      e.target.disabled = true;
      billId ||= "web-" + Date.now() + "-" + Math.random().toString(36).slice(2);
      try {
        const { sale } = await api("/sales", { items: cart.map((l) => ({ medicine_id: l.id, quantity: l.qty })), payment_method: $("#pay").value, rx_confirmed: $("#rx").checked, request_id: billId });
        cart = []; billId = null; $("#rx").checked = false; drawCart();
        say(`Sale completed: ${sale.invoice}, ${rs(sale.total)}`);
      } catch (err) { say(err.message); }
      e.target.disabled = false;
    };
  }],
  medicines: ["Medicines", "medicine.view", async () => () => {
    view.innerHTML = `<h2>Medicines</h2><input type="search" id="q" placeholder="Name, ingredient or barcode"><div id="found"></div>`;
    search("#found");
  }],
  sales: ["Sales", "sales.view", async () => {
    const d = await api("/sales?per_page=50");
    return () => (view.innerHTML = "<h2>Recent sales</h2>" + table(["Invoice", "Date", "Cashier", "Payment", "Total"],
      d.items.map((s) => [esc(s.invoice), new Date(s.date).toLocaleString(), esc(s.cashier), esc(s.payment_method), rs(s.total)])));
  }],
};

function drawCart() {
  $("#cart").innerHTML = table(["Medicine", "Qty", "Amount", ""], cart.map((l, i) =>
    [esc(l.name), `<input type="number" min="1" value="${l.qty}" data-i="${i}" style="width:5rem">`, rs(l.price * l.qty), `<button data-x="${i}">Remove</button>`])) +
    `<p><strong>Subtotal ${rs(cart.reduce((t, l) => t + l.price * l.qty, 0))}</strong></p>`;
  $("#cart").querySelectorAll("[data-i]").forEach((el) => (el.onchange = () => { cart[el.dataset.i].qty = Math.max(1, parseInt(el.value) || 1); billId = null; drawCart(); }));
  $("#cart").querySelectorAll("[data-x]").forEach((el) => (el.onclick = () => { cart.splice(el.dataset.x, 1); billId = null; drawCart(); }));
}

function search(target, add) {
  let timer, latest = 0;
  const run = async () => {
    const n = ++latest;
    try {
      const { items } = await api("/medicines?per_page=30&q=" + encodeURIComponent($("#q").value));
      if (n !== latest || !$(target)) return;
      $(target).innerHTML = table(["Medicine", "Price", "Stock", ...(add ? [""] : [])], items.map((m, i) =>
        [esc([m.name, m.strength].filter(Boolean).join(" ")) + (m.requires_prescription ? " (Rx)" : ""), rs(m.selling_price), m.stock,
         ...(add ? [`<button data-a="${i}" ${m.stock ? "" : "disabled"}>Add</button>`] : [])]));
      $(target).querySelectorAll("[data-a]").forEach((b) => (b.onclick = () => add(items[b.dataset.a])));
    } catch (err) { say(err.message); }
  };
  $("#q").oninput = () => { clearTimeout(timer); timer = setTimeout(run, 250); };
  run();
}

let turn = 0;
async function route() {
  if (!store.token) return login();
  user = JSON.parse(store.user);
  const allowed = Object.keys(pages).filter((k) => user.permissions.includes(pages[k][1]));
  const key = allowed.includes(location.hash.slice(1)) ? location.hash.slice(1) : allowed[0];
  $("#bar").hidden = false;
  $("#nav").innerHTML = allowed.map((k) => `<a href="#${k}" ${k === key ? 'aria-current="page"' : ""}>${pages[k][0]}</a>`).join("");
  if (!key) return (view.textContent = "Your role has no screens here yet.");
  const n = ++turn;
  view.textContent = "Loading…";
  try { const draw = await pages[key][2](); if (n === turn) draw(); } catch (err) { view.textContent = err.message; }
}

function login() {
  $("#bar").hidden = true;
  view.innerHTML = `<form class="login"><h1>PharmaCare</h1><input name="username" placeholder="Username" autocomplete="username" required>
    <input name="password" type="password" placeholder="Password" autocomplete="current-password" required><button class="go">Sign in</button></form>`;
  view.querySelector("form").onsubmit = async (e) => {
    e.preventDefault();
    try {
      const d = await api("/auth/token", Object.fromEntries(new FormData(e.target)));
      store.token = d.token; store.user = JSON.stringify(d.user); route();
    } catch (err) { say(err.message); }
  };
}
$("#out").onclick = () => { store.clear(); cart = []; location.reload(); };
addEventListener("hashchange", route);
route();
