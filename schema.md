# Database schema (generated from the code)


### branches

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| name | VARCHAR(80) | UNIQUE, NOT NULL |
| address | VARCHAR(255) |  |
| is_active | BOOLEAN | NOT NULL |

*Table rules:* UNIQUE(name)


### categories

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| name | VARCHAR(80) | UNIQUE, NOT NULL |
| description | VARCHAR(255) |  |

*Table rules:* UNIQUE(name)


### customers

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| name | VARCHAR(120) | NOT NULL |
| phone | VARCHAR(30) |  |
| email | VARCHAR(120) |  |
| loyalty_points | INTEGER | NOT NULL |
| created_at | DATETIME | NOT NULL |

*Table rules:* CHECK loyalty_points >= 0


### permissions

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| code | VARCHAR(80) | UNIQUE, NOT NULL |
| description | VARCHAR(255) |  |

*Table rules:* UNIQUE(code)


### roles

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| name | VARCHAR(50) | UNIQUE, NOT NULL |
| description | VARCHAR(255) |  |

*Table rules:* UNIQUE(name)


### settings

| Column | Type | Key / rule |
|---|---|---|
| key | VARCHAR(60) | PRIMARY KEY |
| value | VARCHAR(120) | NOT NULL |

### suppliers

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


### medicines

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


### role_permissions

| Column | Type | Key / rule |
|---|---|---|
| role_id | INTEGER | PRIMARY KEY, FK -> roles.id |
| permission_id | INTEGER | PRIMARY KEY, FK -> permissions.id |

### users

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


### activity_logs

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| user_id | INTEGER | FK -> users.id |
| action | VARCHAR(80) | NOT NULL |
| details | VARCHAR(500) |  |
| ip_address | VARCHAR(64) |  |
| created_at | DATETIME | NOT NULL |

### batches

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


### cashier_shifts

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


### expenses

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


### login_logs

| Column | Type | Key / rule |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| user_id | INTEGER | FK -> users.id |
| username | VARCHAR(50) | NOT NULL |
| success | BOOLEAN | NOT NULL |
| reason | VARCHAR(120) |  |
| ip_address | VARCHAR(64) |  |
| created_at | DATETIME | NOT NULL |

### purchases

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


### sales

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


### temperature_records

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

### loyalty_transactions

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


### purchase_items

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


### sale_items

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


### stock_movements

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


### returns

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
