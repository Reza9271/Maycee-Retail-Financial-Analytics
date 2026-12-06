SELECT
    t.transaction_id,
    DATE(t.transaction_date) AS sales_date,
    YEAR(t.transaction_date) AS sales_year,
    MONTH(t.transaction_date) AS sales_month,
    d.season,
    t.customer_id,
    t.channel,
    t.payment_method,
    s.name AS store_name,
    s.store_type,
    s.city,
    r.name AS region_name,

    SUM(i.quantity) AS units_sold,

    SUM(i.line_total) AS revenue,

    SUM(i.quantity * i.cost_unit_price)
        AS cogs,

    SUM(i.gross_profit) AS gross_profit,

    SUM(i.quantity * i.discount_amount)
        AS discounts

FROM financial_analytics.transactions AS t

JOIN financial_analytics.items AS i
    ON t.transaction_id = i.transaction_id

JOIN financial_analytics.date_dim AS d
    ON t.date_id = d.date_id

JOIN financial_analytics.stores AS s
    ON t.store_id = s.store_id

JOIN financial_analytics.districts AS di
    ON s.district_id = di.district_id

JOIN financial_analytics.regions AS r
    ON di.region_id = r.region_id

GROUP BY
    t.transaction_id,
    DATE(t.transaction_date),
    YEAR(t.transaction_date),
    MONTH(t.transaction_date),
    d.season,
    t.customer_id,
    t.channel,
    t.payment_method,
    s.name,
    s.store_type,
    s.city,
    r.name;