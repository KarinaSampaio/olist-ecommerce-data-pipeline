from config import UFS
from qualidade import preparar, separar

def transformar_customers(original):
    x, descartes = preparar(original)
    x["customer_city"] = x["customer_city"].str.lower()
    x["customer_state"] = x["customer_state"].str.upper()
    cep = x["customer_zip_code_prefix"]
    cep_valido = cep.eq("") | cep.str.fullmatch(r"[0-9]{1,5}")
    # Prefixo de CEP é um código: mantemos os zeros à esquerda.
    x["customer_zip_code_prefix"] = cep.str.zfill(5).where(cep.ne(""), None)
    regras = {
        "customer_id vazio": x["customer_id"].ne(""),
        "customer_unique_id vazio": x["customer_unique_id"].ne(""),
        "cidade vazia": x["customer_city"].ne(""),
        "UF inválida": x["customer_state"].isin(UFS),
        "prefixo de CEP inválido": cep_valido,
    }
    return separar(original, x, descartes, regras, ["customer_id"])
