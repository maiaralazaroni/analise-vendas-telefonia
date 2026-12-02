-- Consultas da análise de vendas (SQLite)
-- Cada bloco responde a uma pergunta de negócio.

-- 1) Faturamento e número de vendas por mês
-- name: faturamento_mensal
SELECT strftime('%m', data)        AS mes,
       COUNT(*)                    AS vendas,
       ROUND(SUM(valor), 2)        AS faturamento
FROM vendas
GROUP BY mes
ORDER BY mes;

-- 2) Ticket médio e participação no faturamento por categoria
-- name: por_categoria
SELECT categoria,
       COUNT(*)                                                    AS vendas,
       ROUND(AVG(valor), 2)                                        AS ticket_medio,
       ROUND(SUM(valor), 2)                                        AS faturamento,
       ROUND(100.0 * SUM(valor) / (SELECT SUM(valor) FROM vendas), 1) AS pct_faturamento
FROM vendas
GROUP BY categoria
ORDER BY faturamento DESC;

-- 3) Ranking de vendedores e meses em que bateram a meta (R$ 30 mil/mês)
-- name: ranking_vendedores
WITH mensal AS (
    SELECT vendedor,
           strftime('%m', data) AS mes,
           SUM(valor)           AS total
    FROM vendas
    GROUP BY vendedor, mes
)
SELECT vendedor,
       ROUND(SUM(total), 2)                          AS faturamento_anual,
       SUM(CASE WHEN total >= 30000 THEN 1 ELSE 0 END) AS meses_meta_batida
FROM mensal
GROUP BY vendedor
ORDER BY faturamento_anual DESC;

-- 4) Canal de venda: volume e ticket médio
-- name: por_canal
SELECT canal,
       COUNT(*)             AS vendas,
       ROUND(AVG(valor), 2) AS ticket_medio
FROM vendas
GROUP BY canal
ORDER BY vendas DESC;

-- 5) Clientes novos x recorrentes
-- name: clientes
SELECT CASE WHEN cliente_novo = 'True' THEN 'Novo' ELSE 'Recorrente' END AS tipo_cliente,
       COUNT(*)                                                         AS vendas,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM vendas), 1)       AS pct
FROM vendas
GROUP BY tipo_cliente;
