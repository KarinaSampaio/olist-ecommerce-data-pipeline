CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS silver;
CREATE SCHEMA IF NOT EXISTS gold;

-- Raw mantém os campos da fonte como texto, sem constraints.
CREATE TABLE IF NOT EXISTS raw.customers (
    customer_id TEXT,
    customer_unique_id TEXT,
    customer_zip_code_prefix TEXT,
    customer_city TEXT,
    customer_state TEXT
);
CREATE TABLE IF NOT EXISTS raw.orders (
    order_id TEXT,
    customer_id TEXT,
    order_status TEXT,
    order_purchase_timestamp TEXT,
    order_approved_at TEXT,
    order_delivered_carrier_date TEXT,
    order_delivered_customer_date TEXT,
    order_estimated_delivery_date TEXT
);
CREATE TABLE IF NOT EXISTS raw.order_items (
    order_id TEXT,
    order_item_id TEXT,
    product_id TEXT,
    seller_id TEXT,
    shipping_limit_date TEXT,
    price TEXT,
    freight_value TEXT
);
CREATE TABLE IF NOT EXISTS raw.payments (
    order_id TEXT,
    payment_sequential TEXT,
    payment_type TEXT,
    payment_installments TEXT,
    payment_value TEXT
);

-- TEXT também comporta os identificadores longos da fonte oficial.
CREATE TABLE IF NOT EXISTS silver.customers (
    customer_id TEXT PRIMARY KEY CHECK (btrim(customer_id) <> ''),
    customer_unique_id TEXT NOT NULL
        CHECK (btrim(customer_unique_id) <> ''),
    customer_zip_code_prefix VARCHAR(5)
        CHECK (customer_zip_code_prefix ~ '^[0-9]{5}$'),
    customer_city TEXT NOT NULL CHECK (btrim(customer_city) <> ''),
    customer_state VARCHAR(2) NOT NULL CHECK (customer_state IN (
        'AC','AL','AP','AM','BA','CE','DF','ES','GO','MA','MT','MS',
        'MG','PA','PB','PR','PE','PI','RJ','RN','RS','RO','RR','SC',
        'SP','SE','TO'
    ))
);
CREATE TABLE IF NOT EXISTS silver.orders (
    order_id TEXT PRIMARY KEY CHECK (btrim(order_id) <> ''),
    customer_id TEXT NOT NULL REFERENCES silver.customers(customer_id),
    order_status TEXT NOT NULL CHECK (order_status IN (
        'created','approved','invoiced','processing','shipped',
        'delivered','unavailable','canceled'
    )),
    order_purchase_timestamp TIMESTAMP NOT NULL,
    order_approved_at TIMESTAMP,
    order_delivered_carrier_date TIMESTAMP,
    order_delivered_customer_date TIMESTAMP,
    order_estimated_delivery_date TIMESTAMP NOT NULL
);
CREATE TABLE IF NOT EXISTS silver.order_items (
    order_id TEXT NOT NULL REFERENCES silver.orders(order_id),
    order_item_id INTEGER NOT NULL CHECK (order_item_id > 0),
    product_id TEXT NOT NULL CHECK (btrim(product_id) <> ''),
    seller_id TEXT NOT NULL CHECK (btrim(seller_id) <> ''),
    shipping_limit_date TIMESTAMP,
    price NUMERIC(12,2) NOT NULL CHECK (price >= 0),
    freight_value NUMERIC(12,2) NOT NULL CHECK (freight_value >= 0),
    PRIMARY KEY (order_id, order_item_id)
);
CREATE TABLE IF NOT EXISTS silver.payments (
    order_id TEXT NOT NULL REFERENCES silver.orders(order_id),
    payment_sequential INTEGER NOT NULL CHECK (payment_sequential > 0),
    payment_type TEXT NOT NULL CHECK (btrim(payment_type) <> ''),
    payment_installments INTEGER NOT NULL
        CHECK (payment_installments >= 0),
    payment_value NUMERIC(12,2) NOT NULL CHECK (payment_value >= 0),
    PRIMARY KEY (order_id, payment_sequential)
);
