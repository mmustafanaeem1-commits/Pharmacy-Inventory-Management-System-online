# PharmaCare: Pharmacy Inventory Management System

University project: Python, Flask, SQLite (SQLAlchemy), Flask-Login, Bootstrap, Chart.js, qrcode, ReportLab, OpenPyXL.
Free and local. No paid APIs or services. **All 10 development stages are complete** (131 automated tests pass).

## Start it (Windows)
Double-click **`start.bat`**. It creates the environment, installs the packages, starts the server and opens your browser at
http://127.0.0.1:5000. Keep the black window open while you use the app.

## Start it (manual / macOS / Linux)
```bash
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python run.py
```
The pages load Bootstrap and Chart.js from a free public CDN, so the browser needs internet access.

## Live demo
**URL:** *(write your deployed address here after deploying, see `docs/DEPLOYMENT.md`)*

## Demo accounts
| Username | Password | Role | Lands on |
|---|---|---|---|
| mustafa | mustafa | Admin | Dashboard |
| alizeh | alizeh | Cashier | Sales & Billing |

Demo passwords only: change them (profile menu, Change Password) before any real use. Create a Pharmacist in
User Management. Set `ENFORCE_FIRST_LOGIN_PASSWORD_CHANGE = True` in `config.py` to force a change at first login.

## What is included
Login and security (hashing, CSRF, lockout, inactivity logout, login/activity logs) · roles and permissions · user management ·
medicines, categories, batches · inventory, adjustments, stock-movement history · expiry management · suppliers and purchases ·
POS with FEFO, discounts, tax, printable receipt, PDF invoice, **QR digital receipt** · returns/refunds · customers and loyalty ·
expenses · cashier shifts with cash reconciliation · dashboard with charts · reports (Excel and PDF) · **smart insights**
(demand forecast, stock-out dates, reorder suggestions, waste warnings, dead stock, unusual-activity flags) ·
temperature log · database backup ·
**strict expired-medicine blocking** (checked in the cart and again at checkout, audited) ·
**loyalty points** (earn/redeem at the POS, on every receipt, full history, refunds, expiry option, works across both branches) ·
**REST API** with token login and interactive docs at `/api/docs` · **online payment by Raast QR** (customer scans, amount pre-filled) ·
quick-add customer at the till · Enter-key navigation · production deployment setup.

## Demo data
A fresh database contains **demo data only**: 20 medicines, 23 batches, 3 suppliers, 3 customers and 90 days of generated sales
(so the insights have something to analyse). To rebuild it: stop the server, delete `instance/pharmacy.db`, start again
(or `python manage.py reset`).

## Helper commands
```bash
python manage.py init      # create tables + seed (safe to repeat)
python manage.py verify    # list tables/row counts and test both logins
python manage.py reset     # DELETE the database and rebuild with demo data
pip install -r requirements-dev.txt && python -m pytest -q     # run the 131 tests
python tools/make_docs_assets.py   # rebuild ER diagram + schema.md from the code (needs Graphviz)
```

## REST API and deployment
* API reference, examples and sequence diagrams: `docs/API.md`; interactive docs at `/api/docs` on the running server.
* Deploying to a live server (gunicorn, environment variables, persistent database, health check): `docs/DEPLOYMENT.md`.
* Project plan, schedule, risks and test strategy: `docs/PROJECT_PLAN.md`.

## Upgrading from an older version
Keep your `instance/pharmacy.db`. When you start the new version it adds the new columns and tables itself and keeps all
your data (older customer points appear as one "Opening balance" entry). Nothing is deleted.

## Branches (Branch 1 and Branch 2 are separate)
Each branch has its **own stock and batches, expiry, supplier bills (unpaid amounts), expenses, cashier shifts, stock history,
sales, dashboard, reports and insights**. A branch can never sell another branch's stock. Customers, the medicine list, suppliers
and loyalty points are shared, so points earned at one branch can be redeemed at the other.

* **Admin:** switch branch with the box at the top of every page. The Dashboard also shows a "Branches at a glance" table
  (expired stock, stock expiring in 30 days, money owed to suppliers for each branch).
* **Other staff:** they work in the branch assigned to them in User Management (Add/Edit user -> Branch).
* **Demo data:** Branch 2 has *different* demo data from Branch 1 (different batches and quantities, an expired batch and
  expired-only stock, different unpaid supplier bills, different expenses and sales history).
* To work as a Branch 2 cashier, create a cashier in User Management with Branch = Branch 2.
* Upgrading: your existing data becomes Branch 1's. If it is a demo database, Branch 2 is filled with demo data automatically.
* Limitation: stock transfers between branches are not built; a lot (batch) number must be unique within a branch.

## Settings (config.py)
`PHARMACY_NAME`, `PHARMACY_ADDRESS`, `TAX_RATE_PERCENT`, `TIMEZONE_OFFSET_HOURS` (5 = Pakistan), `PUBLIC_BASE_URL`
(set to e.g. `http://192.168.1.10:5000` so a phone on your Wi-Fi can open QR receipts), lockout and timeout values.

## Project structure
```
start.bat, run.py, wsgi.py, Procfile, manage.py, config.py, requirements*.txt, .env.example
app/   __init__ (app, security guards)  models  seed  demo  security  services (FEFO, sale, return, purchase, shift)
       analytics (forecast, waste, dead stock, anomalies)  reports (figures, Excel/PDF/invoice)
       auth  users  inventory  sales  purchasing  ops  reporting  main  api (REST v1)  raast (payment QR)  templates/  static/
tests/ 131 automated tests
docs/  PharmaCare_Project_Documentation.docx (+ .md source, diagrams, generated schema), PROJECT_PLAN.md, API.md, DEPLOYMENT.md
```

## Known limitations
No branch transfers, WhatsApp, automatic temperature sensors, email password reset, or medicine-authenticity verification
(only record checks). Backup restore is manual. See section 4 of the documentation.
