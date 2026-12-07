CREATE TABLE gold_resumo_fraude
WITH (
    format = 'PARQUET',
    external_location = 's3://neobank-datalake-alexandre/neobank-v2/gold/resumo_fraudes/'
)
AS
SELECT
    type,
    is_fraud,
    COUNT(*) AS contagem_vendas,
    SUM(amount) AS soma_total,
    AVG(amount) AS ticket_medio,
    MAX(amount) AS maior_transacao
FROM silver
GROUP BY type, is_fraud;