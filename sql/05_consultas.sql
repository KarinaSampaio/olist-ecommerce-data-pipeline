-- uf

SELECT customer_state AS uf,
       COUNT(*) AS pedidos,
       ROUND(SUM(valor_itens), 2) AS valor_itens,
       ROUND(AVG(valor_frete), 2) AS frete_medio_por_pedido,
       ROUND(AVG(valor_pedido), 2) AS ticket_medio_com_frete
FROM gold.vw_order_summary
WHERE order_status = 'delivered' AND tem_itens
GROUP BY customer_state
ORDER BY valor_itens DESC, uf;


-- pagamentos

SELECT grupo_pagamento,
       COUNT(*) AS pedidos,
       ROUND(AVG(valor_pagamentos), 2) AS valor_pago_medio_por_pedido
FROM gold.vw_order_summary
WHERE order_status = 'delivered' AND tem_pagamentos
GROUP BY grupo_pagamento
ORDER BY valor_pago_medio_por_pedido DESC, grupo_pagamento;


-- status

SELECT order_status,
       COUNT(*) AS pedidos,
       ROUND(100.0 * COUNT(*) /
              NULLIF((SELECT COUNT(*) FROM silver.orders), 0), 2) AS percentual
  FROM silver.orders
  GROUP BY order_status
  ORDER BY pedidos DESC, order_status;
  

-- atrasos

SELECT customer_state AS uf,
       COUNT(*) AS entregas_com_datas,
       COUNT(*) FILTER (WHERE desvio_entrega_dias > 0) AS entregas_atrasadas,
       ROUND(100.0 * COUNT(*) FILTER (WHERE desvio_entrega_dias > 0)
              / NULLIF(COUNT(*), 0), 2) AS percentual_atraso,
        ROUND(AVG(desvio_entrega_dias), 2) AS atraso_medio_dias,
        ROUND(AVG(dias_atraso), 2) AS atraso_medio_dias
FROM gold.vw_order_summary
WHERE order_status = 'delivered' AND desvio_entrega_dias IS NOT NULL
GROUP BY customer_state
ORDER BY percentual_atraso DESC, uf;


-- mensal

SELECT mes,
       SUM(pedidos)::bigint AS pedidos,
       SUM(valor_itens) AS valor_itens,
       SUM(valor_pedidos) AS valor_pedidos,
       ROUND(SUM(valor_pedidos) / NULLIF(SUM(pedidos), 0), 2) AS ticket_medio
FROM gold.resumo_mensal_uf
GROUP BY mes
ORDER BY mes;


-- conciliacao

SELECT order_id, order_status, valor_pedido, valor_pagamentos,
       valor_pagamentos - valor_pedido AS diferenca
FROM gold.vw_order_summary
WHERE tem_itens AND tem_pagamentos
  AND ABS(valor_pagamentos - valor_pedido) > 0.01
ORDER BY ABS(valor_pagamentos - valor_pedido) DESC, order_id;
