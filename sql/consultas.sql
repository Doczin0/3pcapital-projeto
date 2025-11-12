-- Total investido
SELECT ROUND(SUM(valor_investido), 2) AS total_investido FROM carteira;

-- Lucro total e valor final
SELECT ROUND(SUM(valor_final), 2) AS valor_final_total,
       ROUND(SUM(valor_final) - SUM(valor_investido), 2) AS lucro_total
FROM carteira;

-- Rentabilidade média
SELECT ROUND(AVG("rentab_%"), 2) AS rentabilidade_media FROM carteira;

-- Ticket médio por aporte
SELECT ROUND(AVG(valor_investido), 2) AS ticket_medio FROM carteira;

-- Distribuição por categoria
SELECT categoria,
       ROUND(SUM(valor_investido), 2) AS total_investido,
       ROUND(100.0 * SUM(valor_investido) / SUM(SUM(valor_investido)) OVER (), 2) AS percentual
FROM carteira
GROUP BY categoria
ORDER BY total_investido DESC;

-- Top 5 ativos por lucro
SELECT ativo,
       ROUND(SUM(lucro), 2) AS lucro
FROM carteira
GROUP BY ativo
ORDER BY lucro DESC
LIMIT 5;

-- Evolução mensal
SELECT mes,
       ROUND(SUM(valor_investido), 2) AS investido_mes,
       ROUND(SUM(valor_final), 2) AS valor_final_mes,
       ROUND(SUM(valor_final) - SUM(valor_investido), 2) AS lucro_mes
FROM carteira
GROUP BY mes
ORDER BY mes;
