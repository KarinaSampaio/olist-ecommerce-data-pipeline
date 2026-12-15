from config import STATUS
from qualidade import preparar, separar, converter_data

def transformar_orders(original, clientes):
    x, descartes = preparar(original)
    x["order_status"] = x["order_status"].str.lower()
    regras = {
        "order_id vazio": x["order_id"].ne(""),
        "cliente ausente na Silver": x["customer_id"].isin(clientes["customer_id"]),
        "status inválido": x["order_status"].isin(STATUS),
    }
    datas = [
        "order_purchase_timestamp", "order_approved_at",
        "order_delivered_carrier_date", "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]
    obrigatorias = {"order_purchase_timestamp", "order_estimated_delivery_date"}
    for coluna in datas:
        preenchida = x[coluna].ne("")
        x[coluna] = converter_data(x[coluna])
        # Data opcional vazia é aceita; texto preenchido inválido é rejeitado.
        regras[f"data inválida em {coluna}"] = (
            ~preenchida | x[coluna].notna()
        )
        if coluna in obrigatorias:
            regras[f"data obrigatória ausente em {coluna}"] = x[coluna].notna()
    return separar(original, x, descartes, regras, ["order_id"])
