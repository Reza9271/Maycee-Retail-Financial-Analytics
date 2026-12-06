-- 01. Regional Financial Performance

SELECT
    r.region_id,
    r.name AS region_name,
    r.country,

    COUNT(DISTINCT s.store_id)
        AS total_stores,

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

    SUM(i.quantity * i.discount_amount)
        AS total_discounts,

    ROUND(
        SUM(i.line_total) /
        SUM(SUM(i.line_total)) OVER () * 100, 2
    ) AS revenue_share_pct

FROM financial_analytics.items AS i

JOIN financial_analytics.transactions AS t
    ON i.transaction_id = t.transaction_id

JOIN financial_analytics.stores AS s
    ON t.store_id = s.store_id

JOIN financial_analytics.districts AS d
    ON s.district_id = d.district_id

JOIN financial_analytics.regions AS r
    ON d.region_id = r.region_id

GROUP BY r.region_id, r.name, r.country

ORDER BY total_revenue DESC;

-- 02. Store Financial Performance

SELECT
    s.store_id,
    s.name AS store_name,
    s.city,
    s.store_type,

    COUNT(DISTINCT t.transaction_id)
        AS total_transactions,

    SUM(i.quantity) AS total_units_sold,

    SUM(i.line_total) AS total_revenue,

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
        AS total_discounts

FROM financial_analytics.items AS i

JOIN financial_analytics.transactions AS t
    ON i.transaction_id = t.transaction_id

JOIN financial_analytics.stores AS s
    ON t.store_id = s.store_id

GROUP BY
    s.store_id,
    s.name,
    s.city,
    s.store_type

ORDER BY total_revenue DESC;

-- 03. Store Type Performance

SELECT
    s.store_type,

    COUNT(DISTINCT s.store_id)
        AS total_stores,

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
        NULLIF(COUNT(DISTINCT s.store_id), 0), 2
    ) AS revenue_per_store,

    ROUND(
        SUM(i.line_total) /
        NULLIF(COUNT(DISTINCT t.transaction_id), 0), 2
    ) AS average_order_value

FROM financial_analytics.items AS i

JOIN financial_analytics.transactions AS t
    ON i.transaction_id = t.transaction_id

JOIN financial_analytics.stores AS s
    ON t.store_id = s.store_id

GROUP BY s.store_type

ORDER BY total_revenue DESC;