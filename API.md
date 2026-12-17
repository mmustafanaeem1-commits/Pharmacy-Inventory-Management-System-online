# PharmaCare REST API (v1)

JSON API for other programs (a mobile app, a barcode scanner, a reporting script). It follows the same rules as the web pages because both call the same service functions: role permissions, branch separation, FEFO batch choice, expired-stock blocking, prescription rule and loyalty.

* **Interactive documentation:** open `/api/docs` on the running server (Swagger UI; click *Authorize*, paste the token, try any call).
* **Machine-readable spec:** `/api/v1/openapi.json` (OpenAPI 3).
* **Base URL:** `/api/v1`  ·  **Format:** JSON in, JSON out  ·  **Errors:** `{"ok": false, "error": "..."}` with a proper HTTP status.

## Authentication
1. `POST /api/v1/auth/token` with `{"username": "...", "password": "..."}` returns a signed token valid for 8 hours (`API_TOKEN_HOURS`).
2. Send it on every other call: `Authorization: Bearer <token>`.

Security details: no cookies and no CSRF token are used on the API; failed sign-ins count towards the same lockout as the login page (423 after 5 failures); every sign-in is written to the login log; a token stops working immediately if the password changes or the account is deactivated.

```bash
TOKEN=$(curl -s -X POST $HOST/api/v1/auth/token -H 'Content-Type: application/json' \
        -d '{"username":"alizeh","password":"<password>"}' | python -c "import sys,json;print(json.load(sys.stdin)['token'])")
curl -s $HOST/api/v1/medicines?q=pana -H "Authorization: Bearer $TOKEN"
```

## Endpoints
| Method | Path | Permission | Purpose |
|---|---|---|---|
| POST | `/auth/token` | none | Sign in, get token |
| GET | `/me` | any user | Current user, role, permissions, active branch |
| GET | `/medicines?q=&page=&per_page=` | `medicine.view` | Search medicines with this branch's stock |
| GET | `/medicines/{id}` | `medicine.view` | One medicine with its batches |
| POST | `/medicines` | `medicine.manage` | Create a medicine (409 if the same name/strength/pack exists) |
| PATCH | `/medicines/{id}` | `medicine.manage` | Change prices, minimum stock, prescription flag, active flag |
| GET | `/inventory/low-stock` | `inventory.view` | Medicines below minimum stock |
| GET | `/inventory/expiring?days=60` | `expiry.view` | Batches expiring soon, and expired ones |
| GET | `/customers?q=` | `customer.manage` | Search customers |
| POST | `/customers` | `customer.manage` | Create a customer (409 for a duplicate phone) |
| GET | `/sales` | `sales.view` | Sales of the branch (cashiers see only their own) |
| GET | `/sales/{id}` | `sales.view` | One sale with line items |
| POST | `/sales` | `sales.create` | Create a sale |

Lists are paged: `{"ok": true, "page": 1, "per_page": 20, "total": 57, "items": [...]}` (`per_page` up to 100).

### Create a sale
```json
POST /api/v1/sales
{"items": [{"medicine_id": 3, "quantity": 2}],
 "payment_method": "cash",            // cash | card | online
 "customer_id": null, "discount": 0, "loyalty_points": 0,
 "rx_confirmed": false,               // must be true when a prescription medicine is sold
 "payment_confirmed": false,          // must be true for "online" once the money has arrived
 "request_id": "bill-2026-0001"}      // optional but recommended
```
The client never sends prices or batches: the server takes the price from the database and picks the batches (earliest expiry first). Sending the same `request_id` again returns the original sale with `"duplicate": true` instead of selling twice.

| Status | Meaning |
|---|---|
| 201 | Sale created |
| 400 | Invalid input, not enough stock, prescription not confirmed, online payment not confirmed |
| 401 | Missing, invalid or expired token |
| 403 | The role lacks the permission |
| 404 | Not found (or not in your branch) |
| 409 | Duplicate (medicine, customer) |
| 422 | Sale blocked because it touches an expired batch |
| 423 | Account locked after repeated failed sign-ins |

## Sequence diagrams

### Sign in and use a token
```mermaid
sequenceDiagram
    participant C as Client
    participant A as API (Flask)
    participant D as Database
    C->>A: POST /auth/token (username, password)
    A->>D: find user, check lockout, verify hash
    D-->>A: user
    A->>D: reset failed attempts, write login log
    A-->>C: 200 signed token (8 h)
    C->>A: GET /medicines (Authorization: Bearer token)
    A->>A: verify signature, expiry, password-change stamp
    A->>A: check role permission + branch
    A->>D: query medicines + batches
    A-->>C: 200 JSON page
```

### Selling (web POS and API share the same rules)
```mermaid
sequenceDiagram
    participant U as Cashier / API client
    participant V as Sales view
    participant S as services.create_sale
    participant D as Database
    U->>V: items, payment method, request_id
    V->>V: permission + (online: payment confirmed?)
    V->>S: lines, customer, discount
    S->>D: existing sale with this request_id?
    S->>S: price from DB, prescription rule, FEFO batches
    alt a batch is expired
        S-->>V: ExpiredSaleBlocked
        V->>D: rollback, write audit log
        V-->>U: blocked (422 in the API)
    else stock available
        S->>D: sale + items, stock ledger, loyalty points
        V->>D: commit
        V-->>U: sale (invoice, total, items)
    end
```

### Paying online by QR
```mermaid
sequenceDiagram
    participant K as Cashier
    participant P as POS page
    participant A as /api/payment-qr
    participant Cu as Customer phone
    K->>P: choose "Online (scan QR)"
    P->>A: amount = bill total
    A-->>P: Raast QR (IBAN + amount + 15 min expiry)
    Cu->>P: scans QR in JazzCash / bank app, confirms
    K->>K: sees the payment SMS / app message
    K->>P: ticks "payment received", completes sale
    P->>P: server rejects online sales without confirmation
```
