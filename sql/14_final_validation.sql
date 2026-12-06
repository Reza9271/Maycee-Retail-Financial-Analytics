
-- ============================================
-- FINANCIAL ANALYTICS PROJECT
-- FINAL SQL VALIDATION
-- ============================================

-- 1. Overall Financial Performance

SELECT
    SUM(line_total) AS total_revenue,
    SUM(quantity * cost_unit_price) AS total_cogs,
    SUM(gross_profit) AS total_gross_profit,
    SUM(quantity) AS total_units_sold,
    SUM(quantity * discount_amount) AS total_discounts
FROM financial_analytics.items;


-- 2. Gross Profit Margin

SELECT
    SUM(line_total) AS total_revenue,
    SUM(gross_profit) AS total_gross_profit,
    ROUND(
        SUM(gross_profit) / SUM(line_total) * 100, 2
    ) AS gross_profit_margin_pct
FROM financial_analytics.items;


-- 3. Transaction Performance

SELECT
    SUM(total_amount) AS total_revenue,
    COUNT(*) AS total_transactions,
    ROUND(AVG(total_amount), 2) AS average_order_value
FROM financial_analytics.transactions;


-- 4. Returns Performance

SELECT
    COUNT(*) AS total_returns,
    SUM(quantity_returned) AS total_returned_units,
    SUM(refund_amount) AS total_refunds,
    ROUND(AVG(refund_amount), 2) AS average_refund_amount
FROM financial_analytics.returns;


-- 5. Return Rate and Revenue After Refunds

SELECT
    ROUND(
        SUM(r.quantity_returned) /
        (SELECT SUM(quantity)
         FROM financial_analytics.items) * 100, 2
    ) AS unit_return_rate_pct,

    ROUND(
        SUM(r.refund_amount) /
        (SELECT SUM(total_amount)
         FROM financial_analytics.transactions) * 100, 2
    ) AS refund_rate_pct,

    (SELECT SUM(total_amount)
     FROM financial_analytics.transactions)
        - SUM(r.refund_amount) AS revenue_after_refunds

FROM financial_analytics.returns AS r;



SELECT
    SUM(line_total) AS total_revenue,
    SUM(gross_profit) AS total_gross_profit,
    ROUND(
        SUM(gross_profit) / SUM(line_total) * 100, 2
    ) AS gross_profit_margin_pct
FROM financial_analytics.items;


SELECT
    SUM(total_amount) AS total_revenue,
    COUNT(*) AS total_transactions,
    ROUND(AVG(total_amount), 2) AS average_order_value
FROM financial_analytics.transactions;


SELECT
    SUM(line_total) AS total_revenue,
    SUM(gross_profit) AS total_gross_profit,
    ROUND(
        SUM(gross_profit) / SUM(line_total) * 100, 2
    ) AS gross_profit_margin_pct
FROM financial_analytics.items;




SELECT
    COUNT(DISTINCT s.store_id) AS registered_stores,

    COUNT(DISTINCT t.store_id) AS stores_with_transactions,

    COUNT(DISTINCT s.store_id) -
    COUNT(DISTINCT t.store_id) AS stores_without_transactions

FROM financial_analytics.stores AS s

LEFT JOIN financial_analytics.transactions AS t
    ON s.store_id = t.store_id;


    SELECT 'brands' AS table_name, COUNT(*) AS row_count
FROM financial_analytics.brands
UNION ALL
SELECT 'categories', COUNT(*)
FROM financial_analytics.categories
UNION ALL
SELECT 'customers', COUNT(*)
FROM financial_analytics.customers
UNION ALL
SELECT 'date_dim', COUNT(*)
FROM financial_analytics.date_dim
UNION ALL
SELECT 'districts', COUNT(*)
FROM financial_analytics.districts
UNION ALL
SELECT 'items', COUNT(*)
FROM financial_analytics.items
UNION ALL
SELECT 'products', COUNT(*)
FROM financial_analytics.products
UNION ALL
SELECT 'promotions', COUNT(*)
FROM financial_analytics.promotions
UNION ALL
SELECT 'regions', COUNT(*)
FROM financial_analytics.regions
UNION ALL
SELECT 'returns', COUNT(*)
FROM financial_analytics.returns
UNION ALL
SELECT 'stores', COUNT(*)
FROM financial_analytics.stores
UNION ALL
SELECT 'suppliers', COUNT(*)
FROM financial_analytics.suppliers
UNION ALL
SELECT 'transactions', COUNT(*)
FROM financial_analytics.transactions;