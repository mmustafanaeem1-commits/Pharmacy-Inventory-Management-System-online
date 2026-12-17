# PharmaCare: Project Plan

*Fill in the names and the real calendar dates in sections 3 and 4 before submitting. Everything else describes how the project was actually organised and delivered.*

## 1. Goal and scope
Build a web system that lets a small pharmacy with two branches sell safely and keep its stock under control: it must stop expired medicine being sold, sell the oldest stock first (FEFO), keep each branch's stock separate, reward customers with loyalty points and warn the owner before stock runs out. Full scope, requirements and limits are in `PROJECT_DOCUMENTATION.md` (sections 2 to 6 and 16).

**Out of scope (decided at the start):** branch-to-branch transfers, WhatsApp/e-mail messaging, temperature sensors, automatic payment confirmation. These are listed as future work.

## 2. Method: incremental delivery
The work was delivered in ten incremental stages, summarised here as ten phases. Each phase added one working slice of the system on top of the previous one and was only finished when its automated tests passed. This kept the system working at every step and made problems easy to find.

| Phase | What was delivered | Quality gate |
|---|---|---|
| Foundation | Database design, models, seeding, demo data | Schema tests: constraints, hashed passwords, repeatable seeding |
| Security | Login, roles and permissions, lockout, CSRF, activity logs | Authentication/RBAC tests |
| Core pharmacy | Medicines, batches, inventory, expiry management, suppliers, purchases | Stock ledger always equals stock |
| Selling | POS with FEFO, invoices, PDF, QR receipts, returns, customers | POS/refund tests; failed sale changes nothing |
| Operations | Expenses, cashier shifts, temperature log, backup | Exact cash and profit figures |
| Insight | Dashboard, reports (Excel/PDF), demand forecast, reorder and waste warnings | Forecast and report tests |
| Safety | Strict expired-medicine blocking with audit trail | 7 dedicated tests |
| Growth | Loyalty points, two separate branches | 39 dedicated tests |
| Integration | REST API with token authentication, online payment by Raast QR, quick-add customer, keyboard flow | API tests (10), payment QR tests |
| Release | Production configuration, deployment, documentation, GitHub | Smoke test on the production server |

## 3. Schedule (adjust to your real dates)
| Week | Work package | Milestone |
|---|---|---|
| 1 | Requirements, problem statement, scope, risk list, database design | M1: design approved (ER diagram, schema) |
| 2 | Models, seeding, authentication, roles, user management | M2: secure login working |
| 3 | Medicines, batches, inventory, suppliers, purchases, expiry | M3: stock can be received and tracked |
| 4 | POS, FEFO, receipts, returns, customers | M4: first complete sale end to end |
| 5 | Shifts, expenses, dashboard, reports, insights | M5: owner reports and warnings |
| 6 | Expired-medicine blocking, loyalty, branches | M6: all business rules done |
| 7 | REST API, online payment QR, hardening, test suite complete | M7: feature freeze, all tests pass |
| 8 | Deployment, documentation, demo rehearsal | M8: live system + submission |

## 4. Team and responsibilities
| Role | Name | Responsibility |
|---|---|---|
| Project lead / backend | *(name)* | Architecture, services, security, API |
| Database | *(name)* | Schema, migrations, seeding, backups |
| Frontend | *(name)* | Pages, POS screen, charts |
| Testing and documentation | *(name)* | Test plan, test suite, documentation, deployment guide |

## 5. Work breakdown and deliverables
1. **Analysis:** problem statement, objectives, functional and non-functional requirements, use cases.
2. **Design:** architecture, data flow diagrams, ER diagram, database schema, API design.
3. **Implementation:** 9 feature modules (Flask blueprints), shared business-rule layer (`services.py`), REST API (`api.py`).
4. **Testing:** automated test suite (131 tests), manual test cases for the live demo, production smoke test.
5. **Deployment:** production config (`wsgi.py`, `Procfile`, environment variables), health check, deployment guide.
6. **Documentation:** project documentation (+ .docx), README, API reference, plan, deployment guide.
7. **Delivery:** GitHub repository with history, live server, demonstration.

## 6. Risk register
| # | Risk | Likelihood | Impact | What was done |
|---|---|---|---|---|
| R1 | Expired medicine is sold to a patient | Medium | Very high | Blocked in the cart, again at checkout and again in the API; every attempt is audited |
| R2 | Stock figures drift from reality | Medium | High | Every change goes through one function that writes a stock ledger; tests check ledger = stock |
| R3 | Double click or retry creates two sales / double loyalty points | High | Medium | Idempotency key (`request_id`) with a database unique constraint |
| R4 | Cashier confirms an online payment that never arrived | Medium | High | Payment must be ticked as received after checking the JazzCash SMS/app; the server rejects unconfirmed online sales. A real payment gateway needs a merchant account (future work) |
| R5 | Data loss on the live server (SQLite file on a temporary disk) | Medium | High | `DATA_DIR` on a persistent volume, backup download for the Admin, deployment guide warns about free tiers |
| R6 | Weak demo passwords on a public site | High | High | Production reads real passwords from environment variables, warns in the log, forces a first-login change |
| R7 | Many simultaneous users overload SQLite | Low | Medium | One worker with threads is enough for one pharmacy; PostgreSQL is listed as the upgrade path |
| R8 | Scope creep | High | Medium | Fixed scope list; extras go to the future-work list |

## 7. Testing strategy
* **Automated:** `python -m pytest -q`, 131 tests: database rules, authentication and permissions, selling, purchasing, finance, expired-stock protection, branch separation, loyalty, insights, REST API.
* **Manual:** 13 scripted cases for the live demonstration (documentation section 13).
* **Production check:** start the real server with gunicorn, confirm `/health`, log in, call the API.
* **Definition of done:** feature works, has a test, passes with the whole suite, is documented.

## 8. Deployment plan
Run `gunicorn wsgi:app` on a hosting platform with HTTPS, a persistent disk for the SQLite file, and the environment variables in `.env.example`. Steps and platform notes are in `DEPLOYMENT.md`. The live address is recorded in the README after deployment.
