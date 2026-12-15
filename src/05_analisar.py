from config import RAIZ
from banco import consultar_df
import pandas as pd

(RAIZ / "relatorios").mkdir(exist_ok=True)
sql_uf = "\nSELECT customer_state AS uf,\n       COUNT(*) AS pedidos,\n       ROUND(SUM(valor_itens), 2) AS valor_itens,\n       ROUND(AVG(valor_frete), 2) AS frete_medio_por_pedido,\n       ROUND(AVG(valor_pedido), 2) AS ticket_medio_com_frete\nFROM gold.vw_order_summary\nWHERE order_status = 'delivered' AND tem_itens\nGROUP BY customer_state\nORDER BY valor_itens DESC, uf;\n"
df_uf = consultar_df(sql_uf)
df_uf.to_csv(RAIZ / "relatorios/uf.csv", index=False, encoding="utf-8-sig")
sql_pagamentos = "\nSELECT grupo_pagamento,\n       COUNT(*) AS pedidos,\n       ROUND(AVG(valor_pagamentos), 2) AS valor_pago_medio_por_pedido\nFROM gold.vw_order_summary\nWHERE order_status = 'delivered' AND tem_pagamentos\nGROUP BY grupo_pagamento\nORDER BY valor_pago_medio_por_pedido DESC, grupo_pagamento;\n"
df_pagamentos = consultar_df(sql_pagamentos)
df_pagamentos.to_csv(RAIZ / "relatorios/pagamentos.csv", index=False, encoding="utf-8-sig")
sql_status = '\nSELECT order_status,\n       COUNT(*) AS pedidos,\n       ROUND(100.0 * COUNT(*) /\n              NULLIF((SELECT COUNT(*) FROM silver.orders), 0), 2) AS percentual\n  FROM silver.orders\n  GROUP BY order_status\n  ORDER BY pedidos DESC, order_status;\n  '
df_status = consultar_df(sql_status)
df_status.to_csv(RAIZ / "relatorios/status.csv", index=False, encoding="utf-8-sig")
sql_atrasos = "\nSELECT customer_state AS uf,\n       COUNT(*) AS entregas_com_datas,\n       COUNT(*) FILTER (WHERE desvio_entrega_dias > 0) AS entregas_atrasadas,\n       ROUND(100.0 * COUNT(*) FILTER (WHERE desvio_entrega_dias > 0)\n              / NULLIF(COUNT(*), 0), 2) AS percentual_atraso,\n        ROUND(AVG(desvio_entrega_dias), 2) AS atraso_medio_dias,\n        ROUND(AVG(dias_atraso), 2) AS atraso_medio_dias\nFROM gold.vw_order_summary\nWHERE order_status = 'delivered' AND desvio_entrega_dias IS NOT NULL\nGROUP BY customer_state\nORDER BY percentual_atraso DESC, uf;\n"
df_atrasos = consultar_df(sql_atrasos)
df_atrasos.to_csv(RAIZ / "relatorios/atrasos.csv", index=False, encoding="utf-8-sig")
sql_mensal = '\nSELECT mes,\n       SUM(pedidos)::bigint AS pedidos,\n       SUM(valor_itens) AS valor_itens,\n       SUM(valor_pedidos) AS valor_pedidos,\n       ROUND(SUM(valor_pedidos) / NULLIF(SUM(pedidos), 0), 2) AS ticket_medio\nFROM gold.resumo_mensal_uf\nGROUP BY mes\nORDER BY mes;\n'
df_mensal = consultar_df(sql_mensal)
df_mensal.to_csv(RAIZ / "relatorios/mensal.csv", index=False, encoding="utf-8-sig")
sql_conciliacao = '\nSELECT order_id, order_status, valor_pedido, valor_pagamentos,\n       valor_pagamentos - valor_pedido AS diferenca\nFROM gold.vw_order_summary\nWHERE tem_itens AND tem_pagamentos\n  AND ABS(valor_pagamentos - valor_pedido) > 0.01\nORDER BY ABS(valor_pagamentos - valor_pedido) DESC, order_id;\n'
df_conciliacao = consultar_df(sql_conciliacao)
df_conciliacao.to_csv(RAIZ / "relatorios/conciliacao.csv", index=False, encoding="utf-8-sig")

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

def moeda_br(valor, posicao):
    return f"{valor:,.0f}".replace(",", ".")

# Gráfico 1: comparação entre UFs.
grafico_uf = df_uf.copy()
grafico_uf["valor_itens"] = grafico_uf["valor_itens"].astype(float)
grafico_uf = grafico_uf.sort_values("valor_itens")
fig, ax = plt.subplots(figsize=(10, max(5, len(grafico_uf) * 0.28)))
ax.barh(grafico_uf["uf"], grafico_uf["valor_itens"], color="#24536B")
ax.set_title("Valor dos itens de pedidos entregues por UF")
ax.set_xlabel("Valor dos itens válidos em R$")
ax.set_ylabel("UF do cadastro do cliente")
ax.xaxis.set_major_formatter(FuncFormatter(moeda_br))
fig.tight_layout()
fig.savefig(RAIZ / "relatorios/valor_itens_uf.png", dpi=160)
plt.show()

# Gráfico 2: evolução no tempo, com meses em ordem.
grafico_mes = df_mensal.copy()
grafico_mes["mes"] = pd.to_datetime(grafico_mes["mes"])
grafico_mes["valor_itens"] = grafico_mes["valor_itens"].astype(float)
grafico_mes = grafico_mes.sort_values("mes")
fig, ax = plt.subplots(figsize=(14, 5))
ax.plot(grafico_mes["mes"].dt.strftime("%m/%Y"),
        grafico_mes["valor_itens"], marker="o", color="#24536B")
ax.set_title("Valor dos itens entregues por mês de compra")
ax.set_xlabel("Mês de compra")
ax.tick_params(axis="x", rotation=60)
ax.set_ylabel("Valor dos itens válidos em R$")
ax.yaxis.set_major_formatter(FuncFormatter(moeda_br))
fig.tight_layout()
fig.savefig(RAIZ / "relatorios/valor_itens_mensal.png", dpi=160)
plt.show()

# Gráfico 3: percentual com o tamanho da base visível no rótulo.
grafico_atraso = df_atrasos.copy()
grafico_atraso["percentual_atraso"] = grafico_atraso["percentual_atraso"].astype(float)
rotulos = [f"{r.uf} (n={r.entregas_com_datas})"
           for r in grafico_atraso.itertuples(index=False)]
fig, ax = plt.subplots(figsize=(max(12, len(rotulos) * 0.52), 6))
ax.bar(rotulos, grafico_atraso["percentual_atraso"], color="#8A5B28")
ax.set_title("Entregas atrasadas entre pedidos com datas disponíveis")
ax.set_xlabel("UF e quantidade de entregas elegíveis")
ax.set_ylabel("Percentual de atraso (%)")
ax.set_ylim(0, 100)
ax.tick_params(axis="x", rotation=60)
fig.tight_layout()
fig.savefig(RAIZ / "relatorios/percentual_atraso.png", dpi=160)
plt.show()
