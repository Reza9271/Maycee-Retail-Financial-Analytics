-- 01. Sales Channel Financial Performance

SELECT
    t.channel,

    COUNT(DISTINCT t.transaction_id)
        AS total_transactions,

    SUM(i.quantity) AS total_units_sold,

    SUM(i.line_total) AS total_revenue,

    SUM(i.quantity * i.cost_unit_price)
        AS total_cogs,

    SUM(i.gross_profit) AS total_gross_profit,

    ROUND(
        SUM(i.gross_profit) /
        NULLIF(SUM(i.line_total), 0) * 100, 2
    ) AS gross_profit_margin_pct,

    ROUND(
        SUM(i.line_total) /
        NULLIF(COUNT(DISTINCT t.transaction_id), 0), 2
    ) AS average_order_value,

    SUM(i.quantity * i.discount_amount)
        AS total_discounts,

    ROUND(
        SUM(i.line_total) /
        SUM(SUM(i.line_total)) OVER () * 100, 2
    ) AS revenue_share_pct

FROM financial_analytics.items AS i

JOIN financial_analytics.transactions AS t
    ON i.transaction_id = t.transaction_id

GROUP BY t.channel

ORDER BY total_revenue DESC;

-- 02. Annual Channel Performance

SELECT
    YEAR(t.transaction_date) AS sales_year,
    t.channel,

    COUNT(DISTINCT t.transaction_id)
        AS total_transactions,

    SUM(i.line_total) AS total_revenue,

    SUM(i.gross_profit) AS total_gross_profit,

    ROUND(
        SUM(i.gross_profit) /
        NULLIF(SUM(i.line_total), 0) * 100, 2
    ) AS gross_profit_margin_pct,

    ROUND(
        SUM(i.line_total) /
        SUM(SUM(i.line_total)) OVER (
            PARTITION BY YEAR(t.transaction_date)
        ) * 100, 2
    ) AS annual_revenue_share_pct

FROM financial_analytics.items AS i

JOIN financial_analytics.transactions AS t
    ON i.transaction_id = t.transaction_id

GROUP BY
    YEAR(t.transaction_date),
    t.channel

ORDER BY sales_year, total_revenue DESC;

-- 03. Channel Discount Analysis

SELECT
    t.channel,

    SUM(i.line_total + i.quantity * i.discount_amount)
        AS revenue_before_discount,

    SUM(i.quantity * i.discount_amount)
        AS total_discounts,

    SUM(i.line_total) AS total_revenue,

    ROUND(
        SUM(i.quantity * i.discount_amount) /
        NULLIF(
            SUM(i.line_total + i.quantity * i.discount_amount),
            0
        ) * 100, 2
    ) AS discount_rate_pct,

    SUM(i.gross_profit) AS total_gross_profit,

    ROUND(
        SUM(i.gross_profit) /
        NULLIF(SUM(i.line_total), 0) * 100, 2
    ) AS gross_profit_margin_pct

FROM financial_analytics.items AS i

JOIN financial_analytics.transactions AS t
    ON i.transaction_id = t.transaction_id

GROUP BY t.channel

ORDER BY discount_rate_pct DESC;

SELECT
    COUNT(DISTINCT s.store_id) AS registered_stores,
    COUNT(DISTINCT t.store_id) AS stores_with_transactions
FROM financial_analytics.stores AS s
LEFT JOIN financial_analytics.transactions AS t
    ON s.store_id = t.store_id;