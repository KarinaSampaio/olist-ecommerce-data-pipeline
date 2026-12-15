from qualidade import preparar, separar, converter_inteiro, converter_dinheiro

def transformar_payments(original, pedidos):
    x, descartes = preparar(original)
    x["payment_type"] = x["payment_type"].str.lower()
    x["payment_sequential"] = x["payment_sequential"].map(
        lambda v: converter_inteiro(v, minimo=1)
    ).astype("Int64")
    x["payment_installments"] = x["payment_installments"].map(
        converter_inteiro
    ).astype("Int64")
    x["payment_value"] = x["payment_value"].map(converter_dinheiro)
    regras = {
        "pedido ausente na Silver": x["order_id"].isin(pedidos["order_id"]),
        "sequência de pagamento inválida": x["payment_sequential"].notna(),
        "tipo de pagamento vazio": x["payment_type"].ne(""),
        "parcelamento inválido": x["payment_installments"].notna(),
        "valor de pagamento inválido ou ausente": x["payment_value"].notna(),
    }
    return separar(original, x, descartes, regras,
                   ["order_id", "payment_sequential"])
