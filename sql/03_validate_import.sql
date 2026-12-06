SELECT
    COUNT(*) AS unknown_transactions,
    SUM(total_amount) AS unknown_revenue
FROM financial_analytics.transactions
WHERE customer_id = '00000000-0000-0000-0000-000000000000';