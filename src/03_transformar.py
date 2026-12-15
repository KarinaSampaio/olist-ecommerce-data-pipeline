import pandas as pd
from config import COLUNAS, REJEITADOS, RELATORIOS
from banco import conectar, inserir_lote
from tratar_clientes import transformar_customers
from tratar_pedidos import transformar_orders
from tratar_itens import transformar_items
from tratar_pagamentos import transformar_payments

def ler_raw(conexao):
    fontes = {}
    with conexao.cursor() as cursor:
        for tabela in COLUNAS:
            # Nomes vêm da lista fixa de configuração do projeto.
            cursor.execute(f"SELECT * FROM raw.{tabela};")
            nomes = [c.name for c in cursor.description]
            fontes[tabela] = pd.DataFrame(cursor.fetchall(), columns=nomes)
    return fontes

def transformar(fontes):
    validos, rejeitados = {}, {}
    validos["customers"], rejeitados["customers"] = transformar_customers(
        fontes["customers"]
    )
    validos["orders"], rejeitados["orders"] = transformar_orders(
        fontes["orders"], validos["customers"]
    )
    validos["order_items"], rejeitados["order_items"] = transformar_items(
        fontes["order_items"], validos["orders"]
    )
    validos["payments"], rejeitados["payments"] = transformar_payments(
        fontes["payments"], validos["orders"]
    )
    return validos, rejeitados

def executar():
    conexao = conectar()
    try:
        with conexao:
            fontes = ler_raw(conexao)
            validos, rejeitados = transformar(fontes)
            with conexao.cursor() as cursor:
                # Lista explícita: não usamos CASCADE para alcançar outras tabelas.
                cursor.execute("""
                    TRUNCATE silver.payments, silver.order_items,
                             silver.orders, silver.customers;
                """)
                for tabela in ["customers", "orders", "order_items", "payments"]:
                    inserir_lote(cursor, "silver", tabela, validos[tabela])
        REJEITADOS.mkdir(parents=True, exist_ok=True)
        RELATORIOS.mkdir(parents=True, exist_ok=True)
        resumo = []
        for tabela in COLUNAS:
            rejeitados[tabela].to_csv(
                REJEITADOS / f"{tabela}.csv", index=False
            )
            resumo.append({
                "tabela": tabela, "entrada": len(fontes[tabela]),
                "validos": len(validos[tabela]),
                "separados": len(rejeitados[tabela])
            })
        resumo = pd.DataFrame(resumo)
        resumo.to_csv(RELATORIOS / "qualidade_silver.csv", index=False)
        print(resumo.to_string(index=False))
        print("Silver confirmada. Recrie a tabela Gold após esta carga.")
    finally:
        conexao.close()

if __name__ == "__main__":
    executar()
