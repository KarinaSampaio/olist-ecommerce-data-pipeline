
CREATE OR REPLACE VIEW gold.vw_order_summary AS
WITH itens AS (
    SELECT order_id,
           COUNT(*) AS quantidade_itens,
           SUM(price) AS valor_itens,
           SUM(freight_value) AS valor_frete
    FROM silver.order_items
    GROUP BY order_id
), pagamentos AS (
    SELECT order_id,
           COUNT(*) AS registros_pagamento,
           SUM(payment_value) AS valor_pagamentos,
           CASE WHEN COUNT(DISTINCT payment_type) = 1
                THEN MIN(payment_type)
                ELSE 'misto' END AS grupo_pagamento
    FROM silver.payments
    GROUP BY order_id
), base AS (
    SELECT o.order_id,
           c.customer_unique_id,
           c.customer_state,
           o.order_status,
           o.order_purchase_timestamp::date AS data_compra,
           COALESCE(i.quantidade_itens, 0) AS quantidade_itens,
           i.valor_itens,
           i.valor_frete,
           i.valor_itens + i.valor_frete AS valor_pedido,
           COALESCE(p.registros_pagamento, 0) AS registros_pagamento,
           p.valor_pagamentos,
           COALESCE(p.grupo_pagamento, 'sem registro') AS grupo_pagamento,
           i.order_id IS NOT NULL AS tem_itens,
           p.order_id IS NOT NULL AS tem_pagamentos,
           CASE WHEN o.order_status = 'delivered'
                     AND o.order_delivered_customer_date IS NOT NULL
                THEN o.order_delivered_customer_date::date
                     - o.order_estimated_delivery_date::date
           END AS desvio_entrega_dias
    FROM silver.orders o
    JOIN silver.customers c ON c.customer_id = o.customer_id
    LEFT JOIN itens i ON i.order_id = o.order_id
    LEFT JOIN pagamentos p ON p.order_id = o.order_id
)
SELECT base.*,
       CASE WHEN desvio_entrega_dias IS NOT NULL
            THEN GREATEST(desvio_entrega_dias, 0)
       END AS dias_atraso
FROM base;

CREATE TABLE IF NOT EXISTS gold.resumo_mensal_uf (
    mes DATE NOT NULL,
    customer_state VARCHAR(2) NOT NULL,
    pedidos BIGINT NOT NULL,
    clientes_distintos BIGINT NOT NULL,
    valor_itens NUMERIC(16,2) NOT NULL,
    valor_frete NUMERIC(16,2) NOT NULL,
    valor_pedidos NUMERIC(16,2) NOT NULL,
    ticket_medio NUMERIC(16,2) NOT NULL,
    PRIMARY KEY (mes, customer_state)
);

TRUNCATE gold.resumo_mensal_uf;
INSERT INTO gold.resumo_mensal_uf
SELECT DATE_TRUNC('month', data_compra)::date AS mes,
       customer_state,
       COUNT(*) AS pedidos,
       COUNT(DISTINCT customer_unique_id) AS clientes_distintos,
       SUM(valor_itens),
       SUM(valor_frete),
       SUM(valor_pedido),
       ROUND(AVG(valor_pedido), 2) AS ticket_medio
FROM gold.vw_order_summary
WHERE order_status = 'delivered' AND tem_itens
GROUP BY DATE_TRUNC('month', data_compra)::date, customer_state;
