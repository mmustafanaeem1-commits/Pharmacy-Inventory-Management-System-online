---
title: "PharmaCare: Pharmacy Inventory Management System"
subtitle: "University Project Documentation"
---

# 1. Project introduction

PharmaCare is a web-based **Pharmacy Inventory Management System** built with Python (Flask), SQLite, Bootstrap and Chart.js. It helps a pharmacy keep the right medicines in stock, sell them quickly and safely, avoid wasting expired medicines, and understand its sales and profit.

It is more than a simple stock list. It sells medicines **earliest-expiry-first (FEFO)**, blocks expired stock from being sold, keeps a permanent history of every stock change, gives digital **QR receipts**, and uses local statistics to **predict** stock-outs, spot **dead stock** and warn about **medicines likely to expire unsold**.

# 2. Problem statement

Many small pharmacies manage stock on paper or in basic spreadsheets. This causes real problems:

- **Stock-outs:** popular medicines run out because nobody notices in time.
- **Expiry waste:** medicines expire on the shelf, which loses money and can harm patients if sold by mistake.
- **No traceability:** it is hard to know which batch was sold, who changed the stock, or why stock is missing.
- **Money is unclear:** profit, expenses, supplier debts and cash-drawer differences are calculated by hand.
- **Weak control:** everyone uses the same login, so nobody is accountable.

# 3. Project objectives

1. Prevent stock-outs with low-stock alerts and predicted stock-out dates.
2. Reduce expiry waste with 90/60/30-day alerts, FEFO selling and waste-prevention warnings.
3. Track every medicine by batch, each with its own expiry date, cost and quantity.
4. Record every stock change with its reason, date and responsible user.
5. Automate purchases, sales, returns, supplier balances and cash-shift reconciliation.
6. Calculate sales, expenses and profit accurately.
7. Provide secure login with role-based access (Admin, Pharmacist, Cashier).
8. Detect dead stock and unusual inventory activity.

# 4. Project scope

**Included:** authentication and roles; **strict expired-medicine sale blocking with audit log**; **two separate branches, each with its own stock, expiry, supplier bills, expenses, shifts, sales and dashboard**; **customer loyalty points that work across both branches**; user management; medicines, categories and batches; inventory and stock history; expiry management; purchases and suppliers; point of sale with FEFO, invoices, PDF and QR receipts; returns; customers and loyalty points; expenses; cashier shifts; dashboard; financial, expiry, wastage and inventory reports (Excel and PDF); smart insights; temperature log; database backup.

**Not included (honest limitations):**

| Feature | Status |
|---|---|
| Moving stock from one branch to another (transfers) | Not built. Each branch has its own stock, but a transfer between them would have to be recorded as a stock adjustment at one branch and a purchase at the other |
| WhatsApp receipts / owner notifications | Not built (needs a paid or external service) |
| Automatic temperature sensors | Manual entry only (sensors need hardware) |
| Email-based password reset | Admin resets passwords (email needs a mail server) |
| Verifying that a medicine is genuine | Not possible in software. The system only keeps and checks batch/supplier *records* |
| Purchase orders before delivery | Purchases are recorded when stock is received |
| Supplier delivery-time scoring | Not collected; purchase history and payment status are tracked |
| Prescription records | The POS asks the pharmacist to confirm a prescription for Rx medicines; prescriptions are not stored |
| Restoring a backup from inside the app | Done manually, on purpose (safer) |

# 5. Functional requirements

| ID | Requirement |
|---|---|
| FR1 | Users log in with a username and password; the system supports logout, password change and Admin password reset. |
| FR2 | After login, Admin and Pharmacist go to the Dashboard and Cashier goes to Sales & Billing. |
| FR3 | The Admin can add, edit, activate and deactivate users and assign the roles Admin, Pharmacist or Cashier. |
| FR4 | Access to every page and action is checked on the server using the user's role permissions. |
| FR5 | Staff can add, edit, search and filter medicines, each with categories, prices, barcode and minimum stock level. |
| FR6 | A medicine can have many batches, each with its own batch number, expiry date, cost and quantity. |
| FR7 | Stock can be adjusted (damaged, missing, expired disposal, count correction); a reason is mandatory. |
| FR8 | Every stock change is saved in a stock-movement history with date, reason and user. |
| FR9 | The system alerts for stock expiring within 90, 60 and 30 days, and blocks sale of expired batches. |
| FR10 | The POS searches by name or barcode, builds a bill, applies discount and tax, and selects batches by FEFO. |
| FR11 | Each sale gets a unique invoice number, a printable receipt, a PDF invoice and a QR code to a private digital receipt. |
| FR12 | Sales can be fully or partly returned and refunded, optionally putting items back in stock. |
| FR13 | Purchases from suppliers create batches, add stock and track payments. Supplier balances and price comparison are available. |
| FR14 | Customers are stored separately from staff, with optional phone/email, purchase history and loyalty points. |
| FR15 | Expenses are recorded; cashiers open and close shifts with cash reconciliation. |
| FR16 | Reports show sales, profit, margin per medicine, inventory value, expiry, wastage and supplier debts, exportable to Excel and PDF. |
| FR17 | Smart insights predict stock-outs and reorder quantities, warn about waste, list dead stock and flag unusual activity. |
| FR18 | Temperature readings are recorded and an alert is raised when outside the safe range. |
| FR19 | The Admin can download a backup of the database. |
| FR20 | An expired batch can never be sold: it is blocked when added to the cart and again when the sale is completed, using the real expiry date in the database. The warning shows the medicine, batch number and expiry date and suggests a valid batch. |
| FR21 | Every attempt to sell expired medicine is recorded in the audit log and shown as a dashboard alert. Expired stock is kept apart from sellable stock. |
| FR22 | Customers earn loyalty points on the final amount after all discounts. The Admin sets the rule (default Rs 100 = 1 point), the value of a point (default Rs 1) and an optional expiry period in Settings. |
| FR23 | At the POS the cashier sees the customer's points and can redeem them for a discount. The server rejects redeeming more points than the balance, or a discount larger than the bill. |
| FR24 | Receipts (screen, PDF, QR) show previous points, points used, loyalty discount, final payable, points earned and remaining points. |
| FR25 | Refunds give back the matching share of redeemed points and take back the matching share of earned points. |
| FR26 | Every change to a points balance is a row in a loyalty-transaction history (earned, redeemed, refund adjustment, manual adjustment, expired) with the sale, branch, user and balance after. Manual corrections need a reason and are Admin-only. |
| FR27 | Customers, the medicine list, suppliers and loyalty points are shared; points earned at one branch can be redeemed at another. The Admin sees all branches; other staff see their own branch. |
| FR29 | **Each branch is separate.** Branch 1 and Branch 2 each have their own batches and quantities, expiry alerts, supplier bills and unpaid amounts, expenses, cashier shifts, stock history, sales, dashboard, reports and smart insights. A branch can never sell another branch's stock. |
| FR30 | Staff work in the branch they are assigned to. The Admin switches branch from the top bar, and the dashboard shows a "Branches at a glance" table comparing expired stock, near-expiry stock and unpaid supplier bills for each branch. |
| FR28 | A sale submitted twice (double-click, retry) creates only one sale and awards points only once. |

# 6. Non-functional requirements

| Quality | How the project meets it |
|---|---|
| **Security** | Passwords stored as salted scrypt hashes; CSRF protection on all forms; server-side permission checks; lockout after 5 failed logins for 15 minutes; automatic logout after 20 minutes of inactivity; login and activity logs; safe redirects; unguessable receipt links. |
| **Reliability / accuracy** | Expiry and loyalty maths are done by the server inside one database transaction (a failed sale changes nothing), and a unique key per sale stops duplicates. Database constraints (no negative stock or points, unique batch numbers, foreign keys switched on). Each stock change updates the batch and the history in one transaction, and a failed sale changes nothing. |
| **Usability** | Responsive Bootstrap interface, sidebar showing only permitted pages, toast messages, confirmation dialogs, barcode-scanner friendly POS. |
| **Performance** | Pages open quickly with thousands of rows (tested with about 800 sales and 1,400 stock movements). |
| **Maintainability** | Modular blueprints and services, one place for stock logic and one for loyalty points, 131 automated tests. |
| **Portability and cost** | Runs on any Windows/macOS/Linux computer with Python; no paid APIs; one database file. |
| **Privacy** | Customers need no account or phone number; QR receipts show no customer details. |

# 7. System architecture

![System architecture](diagrams/architecture.png){width=85%}

The browser talks to Flask. A security layer checks the session, CSRF token and the user's permission. Blueprints handle the pages. The **services** contain the business rules (FEFO, stock ledger, returns, cash shifts, forecasting) so rules exist in one place only. SQLAlchemy maps Python classes to SQLite tables.

The same business rules are also exposed as a token-authenticated **REST API** (`/api/v1`, section 18), so other programs can use the system without going through the web pages.

**Technology:** Python 3, Flask, Flask-SQLAlchemy, Flask-Login, SQLite, Bootstrap 5, Chart.js, qrcode, ReportLab, OpenPyXL.

# 8. Use case diagram

![Use cases by role](diagrams/usecase.png){height=15cm}

| Actor | Main use cases |
|---|---|
| Admin (owner) | Everything: users, medicines, stock, purchases, suppliers, expenses, financial reports, insights, backup. |
| Pharmacist | Medicines, batches, stock adjustments, sales and returns, expiry and stock reports, insights, temperature log. |
| Cashier | Sell, return/refund, shifts, customers, own sales history. |
| Customer | Scans the QR code to open a private digital receipt (no account). |

# 9. Data flow diagrams

**Level 0 (context):**

![DFD level 0](diagrams/dfd0.png){width=95%}

**Level 1:**

![DFD level 1](diagrams/dfd1.png){width=100%}

# 10. Entity-relationship (ER) diagram

![ER diagram generated from the code](diagrams/er.png){width=95%}

Key ideas to explain to your teacher:

- **One medicine has many batches** (`medicines` 1 to many `batches`). Each batch has its own expiry date, cost and quantity.
- **Every sale line points to the exact batch** it came from (`sale_items.batch_id`), which makes FEFO and recalls possible.
- **Every stock change is a row in `stock_movements`** (who, when, why, how much, quantity after).
- **Staff (`users`) and customers are separate tables.** Customers never log in.
- **Roles are linked to users by a foreign key**, and permissions to roles through `role_permissions`, so access control is data-driven.

# 11. Database schema

The tables and their columns, keys and rules are listed in Appendix A, generated directly from the code so it always matches the real database.

# 12. How the main algorithms work

**FEFO selling.** When a medicine is sold, the system lists its batches that are not expired and not empty, ordered by earliest expiry. It takes stock from the first batch; if that batch is too small, it continues with the next. If total sellable stock is not enough, the whole sale is rejected and nothing changes.

**Demand forecast (prediction).** Forecast per day = 60% of the average daily sales of the last 14 days + 40% of the last 60 days. Days left = stock / forecast. Suggested reorder quantity = forecast x 30 days + minimum stock - stock now. Reorder date = estimated stock-out date minus 3 days delivery time. Predictions are always labelled as predictions and kept separate from confirmed stock.

**Waste prevention.** For each batch expiring within 90 days, the system estimates how many units will sell before expiry (forecast x days left, using earlier-expiring batches first). Units that will not sell are reported with advice to stop purchasing or discount.

**Expired-medicine protection.** Every time a medicine is added to the cart, the browser asks the server to check the batches in the database. If the only stock is expired, or an expired batch is named, the sale is blocked with the warning "EXPIRED MEDICINE - SALE BLOCKED", the medicine, batch number and expiry date, and a suggested valid batch. The same check runs again when the sale is completed, so a request made directly to the server (not through the screen) is blocked too. Each attempt is written to the audit log.

**Loyalty points.** Earned points = floor(final amount after all discounts / Rs per point). Redeeming n points gives a discount of n x point value, limited to the balance and to the bill. Example: subtotal Rs 2,000, discount Rs 100, 150 points, redeem 50: loyalty discount Rs 50, final bill Rs 1,850, 100 points left, 18 points earned, 118 points remaining. Refunds return and reverse points in proportion to the items returned. Points can optionally expire; the oldest unspent points expire first.

**Dead stock.** A medicine with stock but no sale for 30, 60 or 90+ days is listed with its stock value and a recommended action.

**Unusual activity.** Rule-based flags: large stock reductions, repeated negative adjustments by one user, high refund rates and large discounts. A flag means "please look", not "someone did something wrong".

# 13. Testing documentation

All **131 automated tests pass** (run with `python -m pytest -q`). A live test was also done by starting the real server, logging in as both demo users, opening every page, exporting reports and completing a sale over HTTP.

| Area | Tests | Examples of what is proven |
|---|---|---|
| Database (Stage 1) | 13 | All tables exist; demo accounts exist with hashed passwords; seeding is repeatable and never resets a changed password; duplicate usernames, negative stock and orphan records are rejected; ledger equals stock. |
| Authentication and RBAC | 30 | Redirects by role; wrong password logged; lockout after repeated failures; inactive users blocked; CSRF enforced; inactivity logout; open-redirect blocked; cashier blocked from admin pages; last Admin protected; stock adjustments need a reason. |
| POS, FEFO, receipts | 10 | Earliest expiry sold first and split across batches; expired batches cannot be sold; prices come from the server; prescription and discount rules; failed sale changes nothing; refunds restock and block over-returns; cashiers only see their own sales; public receipt has QR, no customer data, 404 for fake tokens; PDFs generated. |
| Purchasing and suppliers | 5 | Receiving updates stock and ledger; payment status; invalid purchases are all-or-nothing; duplicate supplier names rejected; cheapest supplier ranked first. |
| Finance and operations | 9 | Shift cash difference exact; expense validation; sales, cost, gross and net profit are exact; returns adjust profit; Excel and PDF exports; financial reports hidden from pharmacists; expiry disposal; temperature alerts; customers need no phone; backup download Admin-only. |
| Expired-medicine protection | 7 | Hand-made requests naming an expired batch are blocked with the full warning and a suggested batch; blocked attempts are audited even though the sale rolls back; expiry is re-checked at completion (a batch that expires while the cart is open); expired stock is separate from sellable stock and never touched; dashboard alert. |
| Branch separation | 17 | Each branch has its own batches and quantities; a branch cannot sell another branch's stock (including naming another branch's batch directly); POS search shows this branch's stock; expiry, inventory and stock-movement pages show only the selected branch; unpaid supplier bills, supplier balances, expenses and cashier shifts are per branch; receiving stock goes to the selected branch and the same lot number is allowed in both branches; dashboards, reports, Excel exports and insights are different for each branch; staff are locked to their own branch while the Admin can switch; an old database is upgraded and Branch 2 gets its own data. |
| Loyalty points | 22 | Earning on the final amount; the exact example from the specification (150 to 118 points); receipts show the summary on screen, QR page and PDF; over-redeeming, negative, non-numeric, walk-in and too-large discounts are all rejected and change nothing; bill can reach zero but never go negative; Admin-configured rules are used; duplicate submissions award points once (including a simulated race); one earn row per sale enforced by the database; full and partial refunds; refund cannot push points below zero; manual adjustments need a reason and are Admin-only; search by phone, name and ID; earn at Branch 1 and redeem at Branch 2; points expiry (oldest first); every customer's history adds up to the balance; upgrading an old database keeps all data. |
| REST API | 10 | Token sign-in, bad password and lockout; no/garbage token rejected; roles enforced (cashier cannot create medicines); duplicate medicine and customer rejected; paging and search; a sale through the API takes stock, applies the prescription and expired-stock rules and is idempotent; token stops working after a password change; OpenAPI spec and docs page load. |
| Online payment and receipts | 3 | The Raast QR payload is exact (fields, amount, expiry, checksum) and the endpoint rejects a zero amount; an online sale cannot be completed without confirming payment; receipt links use the shop's network address, not `127.0.0.1`. |
| Customers at the till | 1 | A customer added from the POS is saved, a second add with the same phone returns the existing customer, an empty name is rejected. |
| Smart insights | 7 | Demo history ledger consistent; forecast and stock-out prediction; waste warning; dead stock buckets 30/60/90; unusual-activity flags; batch record checks; all pages render. |

**Sample manual test cases (for the live demonstration)**

| # | Steps | Expected result |
|---|---|---|
| 1 | Log in as `alizeh` / `alizeh` | Goes to Sales & Billing; no User Management in the sidebar |
| 2 | Type `/settings/users/` in the address bar as Alizeh | "403 - no permission" page |
| 3 | Sell 130 Panadol | Stock is taken from batch PAN-2509 (expires first), then PAN-2601 |
| 4 | Try to sell 40 Calcium-D | Rejected: only 30 sellable (the expired batch is excluded) |
| 5 | Log in 5 times with a wrong password | Account locked for 15 minutes |
| 6 | Scan/open the receipt link in a private window | Receipt shows with QR code, no customer details |
| 7 | Return 1 item from a sale | Refund recorded, stock +1, sale marked partially refunded |
| 8 | Admin: Reports, download sales as Excel and PDF | Files download |
| 9 | Cashier: add Calcium-D when only the expired batch is left | Red "EXPIRED MEDICINE - SALE BLOCKED" warning; item not added; Admin dashboard shows the blocked attempt |
| 10 | Choose customer Ayesha at the POS, redeem 5 points, complete the sale | Discount shown; receipt shows previous / used / earned / remaining points |
| 11 | Press "Complete sale" twice quickly | Only one sale is created; points awarded once |
| 12 | Refund that sale | Redeemed points come back, earned points are taken back |
| 13 | Create a Branch 2 cashier and redeem points earned at Branch 1 | Works; Admin sees both branches in the points history |

# 14. User manual

**Starting the system (Windows).** Double-click `start.bat`. A black window opens; keep it open. Your browser opens at http://127.0.0.1:5000.

**Demo accounts.** Admin: `mustafa` / `mustafa`. Cashier: `alizeh` / `alizeh`. Change these before any real use (profile menu, top right, then Change Password).

**Cashier: making a sale.**

1. Open **Sales & Billing**. Type a medicine name, or scan a barcode.
2. Click a result to add it to the bill; change the quantity if needed.
3. Optionally choose a customer and enter a discount. Choose the payment method.
4. To use loyalty points: choose the customer, look at the **Redeem Loyalty Points** box, and type the points to use (or press Use max). The discount and final bill update. Phone numbers are never required.
5. For prescription medicines, tick the box after the pharmacist has checked the prescription.
6. Click **Complete sale**. Print the receipt, open the PDF, or let the customer scan the QR code.

**Expired medicine.** If a medicine has expired, the screen shows a red warning with the medicine, batch number and expiry date and does not add it. The system suggests a valid batch if one exists. This cannot be bypassed.

**Cashier: returns.** Open **Sales History**, click the invoice, enter the quantity to return and a reason, then press Process refund.

**Cashier: shift.** Open **Cashier Shift**, enter the opening cash. At the end of the day enter the counted cash and close the shift to see the difference.

**Pharmacist/Admin: stock.**

- **Medicines:** add and edit medicines, then use **Add batch** to receive stock.
- **Inventory & Batches:** filter by expiry window; use **Adjust** for damaged, missing or counted differences.
- **Expiry Management:** see expired and near-expiry batches; record disposal of expired stock.

**Admin: purchasing and money.**

- **Suppliers / Purchases:** add suppliers; use *Receive stock / new purchase* to enter delivered goods with batch numbers and expiry dates; record later payments.
- **Expenses:** record rent, salaries and so on.
- **Reports:** choose a period and download Excel or PDF.
- **Smart Insights:** reorder suggestions, waste warnings, dead stock, unusual activity.
- **Loyalty Points (Admin/Pharmacist):** search customers by phone, name or ID; see balance, points earned and redeemed, and the full history. The Admin can correct points with a reason and filter by branch.
- **Branches (Admin):** use the **branch box at the top of every page** to switch between Branch 1 and Branch 2. Every page then shows that branch only: its stock and batches, expiry, supplier bills and unpaid amounts, expenses, shifts, sales, reports and insights. The Dashboard also has a **Branches at a glance** table comparing both branches (expired stock, stock expiring in 30 days, money owed to suppliers). Other staff always work in the branch they are assigned to (set in User Management).
- **Settings (Admin):** set Rs per point, the value of a point and the optional points-expiry period. New rules apply to new sales only.
- **User Management:** create users and assign roles and a **branch**; reset passwords; deactivate accounts.
- **Backup:** download the database regularly.

**Fresh demo data.** Stop the server, delete `instance/pharmacy.db`, and start again. Or run `python manage.py reset`. All medicines, prices, suppliers, customers and 90 days of sales are **demo data**.

# 15. Final presentation structure (about 10 to 12 minutes)

| Slide | Content | Time |
|---|---|---|
| 1 | Title, your name, project name | 0.5 min |
| 2 | The problem: stock-outs, expiry waste, no traceability, unclear profit | 1 min |
| 3 | Objectives and scope (and what is not included) | 1 min |
| 4 | Architecture and technology (use the architecture diagram) | 1 min |
| 5 | Database design: ER diagram, batches and stock movements | 1.5 min |
| 6 | Security and roles: hashing, lockout, RBAC, why backend checks matter | 1 min |
| 7 | **Live demo** (see below) | 4 min |
| 8 | Smart features: FEFO, forecast, dead stock, waste warnings, anomaly flags | 1 min |
| 9 | Testing: 131 automated tests + manual test table | 0.5 min |
| 10 | Limitations and future work (WhatsApp, sensors, branches, email reset, mobile app) | 0.5 min |
| 11 | Conclusion and questions | 0.5 min |

**Suggested live demo order:** (1) log in as Alizeh, make a sale with a QR receipt; (2) show that she cannot open User Management; (3) log in as Mustafa, show the Dashboard; (4) show Inventory with an expired batch and the blocked sale; (5) receive a purchase; (6) show Smart Insights (low stock prediction, waste warning, dead stock); (7) download a report as Excel.

# 16. Limitations and future work

- - A batch (lot) number must be unique inside a branch. In a database upgraded from an older version, the older rule (unique across the pharmacy) stays in force, so use a different lot suffix if the same lot is delivered to both branches.
- Sales made before the loyalty feature existed show no loyalty summary on their receipts. Customers' old balances are kept and shown as a single "Opening balance" entry in the history.
- Customer name and loyalty points appear on the QR receipt page, as required. The link cannot be guessed, and phone number and email are never shown.

- Add stock-transfer requests between branches (each branch already has its own stock).
- A combined all-branches report (today the Admin compares branches on the dashboard table or switches branch).
- WhatsApp receipts and owner notifications (needs an external service and permission).
- Live temperature sensors (needs hardware and a data logger).
- Email password reset (needs a mail server).
- Purchase orders with expected delivery dates, to score supplier reliability.
- Switch the database from SQLite to PostgreSQL for many simultaneous users.
- A payment gateway (merchant account) so online payments are confirmed automatically instead of by the cashier.
- Receipts reachable outside the shop's Wi-Fi need the live (public) address in `PUBLIC_BASE_URL`.
- Seasonal forecasting once 12 or more months of real sales exist.
- Pharmacist prescription register.

# 17. Project plan (summary)

The system was built in ten incremental stages, each finished only when its automated tests passed. The full plan (method, schedule and milestones, team roles, work breakdown, risk register, test strategy and definition of done) is in **`PROJECT_PLAN.md`**. The most important risks and how they were handled:

| Risk | Handling |
|---|---|
| Expired medicine is sold | Blocked in the cart, at checkout and in the API; every attempt is audited |
| Stock figures drift | One function changes stock and writes the ledger; tests check ledger = stock |
| Double submit creates two sales | Idempotency key plus a database unique constraint |
| Unconfirmed online payment | Cashier must confirm receipt; the server rejects unconfirmed online sales |
| Data loss / weak demo passwords on a live server | Persistent `DATA_DIR`, backups, passwords from environment variables, forced first-login change |

# 18. REST API

A JSON API under `/api/v1` with token authentication (`POST /api/v1/auth/token`, then `Authorization: Bearer <token>`). It covers medicines, stock alerts, expiring batches, customers and sales, and enforces the same permissions, branch rules, FEFO, prescription and expired-stock rules as the web pages. Interactive documentation is served at `/api/docs` (OpenAPI spec at `/api/v1/openapi.json`). The endpoint table, status codes, examples and sequence diagrams are in **`API.md`**.

Security: no cookies or CSRF token on the API; the same account lockout as the login page; sign-ins are logged; a token is invalidated when the password changes or the account is disabled; every call is checked against the user's role.

# 19. Deployment

The application runs in production with `gunicorn wsgi:app` (see `Procfile`). The production configuration reads the secret key, database folder and initial passwords from environment variables, refuses to start without a secret key, enables secure cookies and a forced first-login password change, trusts the host's HTTPS proxy headers and exposes `/health` for monitoring. Steps for a hosting platform, the environment variables, post-deployment checks and the GitHub instructions are in **`DEPLOYMENT.md`**. The production server was smoke-tested: health check, rejected demo password, accepted configured password and a working API token.

# 20. Features added after the first release

* **Quick-add customer at the till:** a *New* button next to the customer box adds a customer without leaving the bill; the same phone number never creates a duplicate.
* **Online payment by QR (Raast):** choosing *Online (scan QR)* shows a QR for the bill total. The customer scans it in JazzCash, Easypaisa or any bank app and the receiver and amount are already filled in. The QR pays the JazzCash wallet IBAN set in `config.py`, expires after 15 minutes and refreshes when the total changes. Payment is confirmed by the cashier (the system cannot see the money arrive without a merchant gateway).
* **Receipt QR that works on phones:** the receipt link uses the computer's network address instead of `127.0.0.1`, and the server accepts connections from other devices on the same Wi-Fi.
* **Keyboard flow:** Enter moves to the next section on the sales screen and in the add-customer window; scanning or typing an item and pressing Enter adds it.

\newpage

# Appendix A: Database tables (generated)



**branches**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| name | VARCHAR(80) | UNIQUE, NOT NULL |
| address | VARCHAR(255) |  |
| is_active | BOOLEAN | NOT NULL |

*Table rules:* UNIQUE(name)


**categories**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| name | VARCHAR(80) | UNIQUE, NOT NULL |
| description | VARCHAR(255) |  |

*Table rules:* UNIQUE(name)


**customers**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| name | VARCHAR(120) | NOT NULL |
| phone | VARCHAR(30) |  |
| email | VARCHAR(120) |  |
| loyalty_points | INTEGER | NOT NULL |
| created_at | DATETIME | NOT NULL |

*Table rules:* CHECK loyalty_points >= 0


**permissions**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| code | VARCHAR(80) | UNIQUE, NOT NULL |
| description | VARCHAR(255) |  |

*Table rules:* UNIQUE(code)


**roles**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| name | VARCHAR(50) | UNIQUE, NOT NULL |
| description | VARCHAR(255) |  |

*Table rules:* UNIQUE(name)


**settings**

| Column | Type | Key / rule |
|---|---|---|
| key | VARCHAR(60) | PRIMARY KEY |
| value | VARCHAR(120) | NOT NULL |

**suppliers**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| name | VARCHAR(120) | UNIQUE, NOT NULL |
| contact_person | VARCHAR(120) |  |
| phone | VARCHAR(30) |  |
| email | VARCHAR(120) |  |
| address | VARCHAR(255) |  |
| is_active | BOOLEAN | NOT NULL |
| created_at | DATETIME | NOT NULL |

*Table rules:* UNIQUE(name)


**medicines**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| name | VARCHAR(120) | NOT NULL |
| active_ingredient | VARCHAR(160) |  |
| category_id | INTEGER | FK -> categories.id, NOT NULL |
| manufacturer | VARCHAR(120) |  |
| barcode | VARCHAR(50) | UNIQUE |
| description | TEXT |  |
| dosage_form | VARCHAR(40) |  |
| strength | VARCHAR(40) |  |
| pack_size | VARCHAR(60) |  |
| purchase_price | NUMERIC(10, 2) | NOT NULL |
| selling_price | NUMERIC(10, 2) | NOT NULL |
| min_stock_level | INTEGER | NOT NULL |
| requires_prescription | BOOLEAN | NOT NULL |
| is_temperature_sensitive | BOOLEAN | NOT NULL |
| is_active | BOOLEAN | NOT NULL |
| created_at | DATETIME | NOT NULL |

*Table rules:* UNIQUE(name, strength, pack_size); UNIQUE(barcode); CHECK min_stock_level >= 0; CHECK purchase_price >= 0; CHECK selling_price >= 0


**role_permissions**

| Column | Type | Key / rule |
|---|---|---|
| role_id | INTEGER | PRIMARY KEY, FK -> roles.id |
| permission_id | INTEGER | PRIMARY KEY, FK -> permissions.id |

**users**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| full_name | VARCHAR(120) | NOT NULL |
| username | VARCHAR(50) | UNIQUE, NOT NULL |
| email | VARCHAR(120) |  |
| phone | VARCHAR(30) |  |
| password_hash | VARCHAR(255) | NOT NULL |
| role_id | INTEGER | FK -> roles.id, NOT NULL |
| branch_id | INTEGER | FK -> branches.id |
| is_active_account | BOOLEAN | NOT NULL |
| must_change_password | BOOLEAN | NOT NULL |
| failed_login_attempts | INTEGER | NOT NULL |
| locked_until | DATETIME |  |
| last_login_at | DATETIME |  |
| created_at | DATETIME | NOT NULL |

*Table rules:* UNIQUE(username); CHECK failed_login_attempts >= 0


**activity_logs**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| user_id | INTEGER | FK -> users.id |
| action | VARCHAR(80) | NOT NULL |
| details | VARCHAR(500) |  |
| ip_address | VARCHAR(64) |  |
| created_at | DATETIME | NOT NULL |

**batches**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| medicine_id | INTEGER | FK -> medicines.id, NOT NULL |
| supplier_id | INTEGER | FK -> suppliers.id |
| branch_id | INTEGER | FK -> branches.id |
| batch_number | VARCHAR(60) | NOT NULL |
| expiry_date | DATE | NOT NULL |
| purchase_price | NUMERIC(10, 2) | NOT NULL |
| quantity | INTEGER | NOT NULL |
| received_date | DATE | NOT NULL |

*Table rules:* UNIQUE(medicine_id, branch_id, batch_number); CHECK quantity >= 0; CHECK purchase_price >= 0


**cashier_shifts**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| user_id | INTEGER | FK -> users.id, NOT NULL |
| branch_id | INTEGER | FK -> branches.id |
| opened_at | DATETIME | NOT NULL |
| closed_at | DATETIME |  |
| opening_cash | NUMERIC(12, 2) | NOT NULL |
| expected_cash | NUMERIC(12, 2) |  |
| actual_cash | NUMERIC(12, 2) |  |
| difference | NUMERIC(12, 2) |  |
| notes | VARCHAR(255) |  |

*Table rules:* CHECK opening_cash >= 0


**expenses**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| category | VARCHAR(60) | NOT NULL |
| description | VARCHAR(255) |  |
| amount | NUMERIC(12, 2) | NOT NULL |
| expense_date | DATE | NOT NULL |
| payment_method | VARCHAR(10) | NOT NULL |
| branch_id | INTEGER | FK -> branches.id |
| created_by_id | INTEGER | FK -> users.id, NOT NULL |
| created_at | DATETIME | NOT NULL |

*Table rules:* CHECK payment_method IN ('cash','bank'); CHECK amount > 0


**login_logs**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| user_id | INTEGER | FK -> users.id |
| username | VARCHAR(50) | NOT NULL |
| success | BOOLEAN | NOT NULL |
| reason | VARCHAR(120) |  |
| ip_address | VARCHAR(64) |  |
| created_at | DATETIME | NOT NULL |

**purchases**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| purchase_number | VARCHAR(40) | UNIQUE, NOT NULL |
| supplier_id | INTEGER | FK -> suppliers.id, NOT NULL |
| branch_id | INTEGER | FK -> branches.id |
| created_by_id | INTEGER | FK -> users.id, NOT NULL |
| purchase_date | DATE | NOT NULL |
| total_amount | NUMERIC(12, 2) | NOT NULL |
| amount_paid | NUMERIC(12, 2) | NOT NULL |
| payment_status | VARCHAR(20) | NOT NULL |
| notes | VARCHAR(255) |  |

*Table rules:* UNIQUE(purchase_number); CHECK amount_paid >= 0; CHECK payment_status IN ('unpaid','partial','paid'); CHECK total_amount >= 0


**sales**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| invoice_number | VARCHAR(40) | UNIQUE, NOT NULL |
| receipt_token | VARCHAR(64) | UNIQUE, NOT NULL |
| customer_id | INTEGER | FK -> customers.id |
| branch_id | INTEGER | FK -> branches.id |
| request_id | VARCHAR(64) | UNIQUE |
| loyalty_points_before | INTEGER | NOT NULL |
| loyalty_points_used | INTEGER | NOT NULL |
| loyalty_discount | NUMERIC(12, 2) | NOT NULL |
| loyalty_points_earned | INTEGER | NOT NULL |
| loyalty_points_after | INTEGER | NOT NULL |
| cashier_id | INTEGER | FK -> users.id, NOT NULL |
| sale_date | DATETIME | NOT NULL |
| subtotal | NUMERIC(12, 2) | NOT NULL |
| discount | NUMERIC(12, 2) | NOT NULL |
| tax | NUMERIC(12, 2) | NOT NULL |
| total | NUMERIC(12, 2) | NOT NULL |
| payment_method | VARCHAR(20) | NOT NULL |
| status | VARCHAR(20) | NOT NULL |

*Table rules:* UNIQUE(invoice_number); UNIQUE(receipt_token); UNIQUE(request_id); CHECK status IN ('completed','partially_refunded','refunded'); CHECK subtotal >= 0 AND discount >= 0 AND tax >= 0 AND total >= 0; CHECK payment_method IN ('cash','card','online')


**temperature_records**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| location | VARCHAR(80) | NOT NULL |
| temperature_c | NUMERIC(5, 2) | NOT NULL |
| safe_min | NUMERIC(5, 2) | NOT NULL |
| safe_max | NUMERIC(5, 2) | NOT NULL |
| branch_id | INTEGER | FK -> branches.id |
| recorded_by_id | INTEGER | FK -> users.id, NOT NULL |
| recorded_at | DATETIME | NOT NULL |
| notes | VARCHAR(255) |  |

**loyalty_transactions**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| customer_id | INTEGER | FK -> customers.id, NOT NULL |
| sale_id | INTEGER | FK -> sales.id |
| branch_id | INTEGER | FK -> branches.id |
| type | VARCHAR(20) | NOT NULL |
| points | INTEGER | NOT NULL |
| balance_after | INTEGER | NOT NULL |
| reason | VARCHAR(255) |  |
| expires_at | DATETIME |  |
| user_id | INTEGER | FK -> users.id, NOT NULL |
| created_at | DATETIME | NOT NULL |

*Table rules:* CHECK points <> 0; CHECK balance_after >= 0; CHECK type IN ('earned','redeemed','refund_adjustment','manual_adjustment','expired')


**purchase_items**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| purchase_id | INTEGER | FK -> purchases.id, NOT NULL |
| medicine_id | INTEGER | FK -> medicines.id, NOT NULL |
| batch_id | INTEGER | FK -> batches.id |
| quantity | INTEGER | NOT NULL |
| unit_cost | NUMERIC(10, 2) | NOT NULL |
| line_total | NUMERIC(12, 2) | NOT NULL |

*Table rules:* CHECK quantity > 0; CHECK unit_cost >= 0


**sale_items**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| sale_id | INTEGER | FK -> sales.id, NOT NULL |
| medicine_id | INTEGER | FK -> medicines.id, NOT NULL |
| batch_id | INTEGER | FK -> batches.id, NOT NULL |
| quantity | INTEGER | NOT NULL |
| unit_price | NUMERIC(10, 2) | NOT NULL |
| line_total | NUMERIC(12, 2) | NOT NULL |

*Table rules:* CHECK unit_price >= 0; CHECK quantity > 0


**stock_movements**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| medicine_id | INTEGER | FK -> medicines.id, NOT NULL |
| batch_id | INTEGER | FK -> batches.id, NOT NULL |
| branch_id | INTEGER | FK -> branches.id |
| movement_type | VARCHAR(20) | NOT NULL |
| quantity_change | INTEGER | NOT NULL |
| quantity_after | INTEGER | NOT NULL |
| reason | VARCHAR(255) | NOT NULL |
| reference_type | VARCHAR(30) |  |
| reference_id | INTEGER |  |
| user_id | INTEGER | FK -> users.id, NOT NULL |
| created_at | DATETIME | NOT NULL |

*Table rules:* CHECK movement_type IN ('purchase','sale','return','adjustment','damaged','expired','missing','transfer'); CHECK quantity_change <> 0; CHECK quantity_after >= 0


**returns**

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| sale_id | INTEGER | FK -> sales.id, NOT NULL |
| sale_item_id | INTEGER | FK -> sale_items.id, NOT NULL |
| quantity | INTEGER | NOT NULL |
| refund_amount | NUMERIC(12, 2) | NOT NULL |
| reason | VARCHAR(255) | NOT NULL |
| restocked | BOOLEAN | NOT NULL |
| user_id | INTEGER | FK -> users.id, NOT NULL |
| created_at | DATETIME | NOT NULL |

*Table rules:* CHECK quantity > 0; CHECK refund_amount >= 0
