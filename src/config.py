from pathlib import Path
from dotenv import dotenv_values

RAIZ = Path(__file__).resolve().parents[1]
DADOS = RAIZ / "data" / "raw"
REJEITADOS = RAIZ / "data" / "rejeitados"
RELATORIOS = RAIZ / "relatorios"

# O arquivo local guarda as credenciais desta instalação.
ENV = dotenv_values(RAIZ / ".env")
ARQUIVOS = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
}
COLUNAS = {
    "customers": [
        "customer_id", "customer_unique_id",
        "customer_zip_code_prefix", "customer_city", "customer_state"
    ],
    "orders": [
        "order_id", "customer_id", "order_status",
        "order_purchase_timestamp", "order_approved_at",
        "order_delivered_carrier_date", "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],
    "order_items": [
        "order_id", "order_item_id", "product_id", "seller_id",
        "shipping_limit_date", "price", "freight_value"
    ],
    "payments": [
        "order_id", "payment_sequential", "payment_type",
        "payment_installments", "payment_value"
    ],
}
CHAVES = {
    "customers": ["customer_id"],
    "orders": ["order_id"],
    "order_items": ["order_id", "order_item_id"],
    "payments": ["order_id", "payment_sequential"],
}
UFS = set("AC AL AP AM BA CE DF ES GO MA MT MS MG PA PB PR PE PI RJ RN RS RO RR SC SP SE TO".split())
STATUS = set("created approved invoiced processing shipped delivered unavailable canceled".split())
