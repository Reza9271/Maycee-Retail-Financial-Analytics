-- Business Question 01
-- Overall Financial Performance

SELECT
    SUM(line_total) AS total_revenue,
    SUM(quantity * cost_unit_price) AS total_cogs,
    SUM(gross_profit) AS total_gross_profit,
    SUM(quantity) AS total_units_sold,
    SUM(quantity * discount_amount) AS total_discounts
FROM financial_analytics.items;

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
    SUM(total_amount) AS total_revenue,
    COUNT(*) AS total_transactions,
    ROUND(SUM(total_amount) / COUNT(*), 2)
        AS average_order_value
FROM financial_analytics.transactions;

SELECT
    COUNT(*) AS total_returns,
    SUM(quantity_returned) AS total_returned_units,
    SUM(refund_amount) AS total_refunds,
    ROUND(AVG(refund_amount), 2) AS average_refund_amount
FROM financial_analytics.returns;

-- Return Rate and Revenue After Refunds

SELECT
    ROUND(
        SUM(quantity_returned) /
        (SELECT SUM(quantity)
         FROM financial_analytics.items) * 100, 2
    ) AS unit_return_rate_pct,

    ROUND(
        SUM(refund_amount) /
        (SELECT SUM(total_amount)
         FROM financial_analytics.transactions) * 100, 2
    ) AS refund_rate_pct,

    (SELECT SUM(total_amount)
     FROM financial_analytics.transactions)
        - SUM(refund_amount) AS revenue_after_refunds

FROM financial_analytics.returns;




SELECT
    SUM(line_total) AS total_revenue,
    SUM(quantity * cost_unit_price) AS total_cogs,
    SUM(gross_profit) AS total_gross_profit,
    SUM(quantity) AS total_units_sold,
    SUM(quantity * discount_amount) AS total_discounts
FROM financial_analytics.items;

SELECT
    SUM(line_total) AS total_revenue,
    SUM(gross_profit) AS total_gross_profit,
    ROUND(
        SUM(gross_profit) / SUM(line_total) * 100, 2
    ) AS gross_profit_margin_pct
FROM financial_analytics.items;