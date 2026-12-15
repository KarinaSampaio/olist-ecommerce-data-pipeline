from qualidade import (
    preparar, separar, converter_data, converter_inteiro, converter_dinheiro
)

def transformar_items(original, pedidos):
    x, descartes = preparar(original)
    x["order_item_id"] = x["order_item_id"].map(
        lambda v: converter_inteiro(v, minimo=1)
    ).astype("Int64")
    preenchida = x["shipping_limit_date"].ne("")
    x["shipping_limit_date"] = converter_data(x["shipping_limit_date"])
    for coluna in ["price", "freight_value"]:
        x[coluna] = x[coluna].map(converter_dinheiro)
    regras = {
        "pedido ausente na Silver": x["order_id"].isin(pedidos["order_id"]),
        "sequência de item inválida": x["order_item_id"].notna(),
        "produto vazio": x["product_id"].ne(""),
        "vendedor vazio": x["seller_id"].ne(""),
        "prazo de envio inválido": ~preenchida | x["shipping_limit_date"].notna(),
        "preço inválido ou negativo": x["price"].notna(),
        "frete inválido ou negativo": x["freight_value"].notna(),
    }
    return separar(original, x, descartes, regras, ["order_id", "order_item_id"])
