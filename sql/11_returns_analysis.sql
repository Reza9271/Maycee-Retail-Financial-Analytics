-- 01. Annual Returns Performance

WITH annual_sales AS (
    SELECT
        YEAR(partition_date) AS sales_year,
        SUM(quantity) AS total_units_sold,
        SUM(line_total) AS total_revenue
    FROM financial_analytics.items
    GROUP BY YEAR(partition_date)
),

annual_returns AS (
    SELECT
        YEAR(return_date) AS return_year,
        COUNT(*) AS total_return_records,
        SUM(quantity_returned) AS total_units_returned,
        SUM(refund_amount) AS total_refunds
    FROM financial_analytics.returns
    GROUP BY YEAR(return_date)
),

reporting_years AS (
    SELECT sales_year AS report_year
    FROM annual_sales

    UNION

    SELECT return_year
    FROM annual_returns
)

SELECT
    y.report_year,

    s.total_units_sold,
    s.total_revenue,

    COALESCE(r.total_return_records, 0)
        AS total_return_records,

    COALESCE(r.total_units_returned, 0)
        AS total_units_returned,

    COALESCE(r.total_refunds, 0)
        AS total_refunds,

    ROUND(
        COALESCE(r.total_units_returned, 0) /
        NULLIF(s.total_units_sold, 0) * 100, 2
    ) AS period_return_rate_pct,

    ROUND(
        COALESCE(r.total_refunds, 0) /
        NULLIF(s.total_revenue, 0) * 100, 2
    ) AS period_refund_rate_pct,

    s.total_revenue - COALESCE(r.total_refunds, 0)
        AS revenue_after_refunds

FROM reporting_years AS y

LEFT JOIN annual_sales AS s
    ON y.report_year = s.sales_year

LEFT JOIN annual_returns AS r
    ON y.report_year = r.return_year

ORDER BY y.report_year;

-- 02. Category Return Performance

WITH returns_by_item AS (
    SELECT
        item_id,
        SUM(quantity_returned) AS returned_units,
        SUM(refund_amount) AS total_refunds
    FROM financial_analytics.returns
    GROUP BY item_id
)

SELECT
    c.category_id,
    c.name AS category_name,

    SUM(i.quantity) AS total_units_sold,

    SUM(COALESCE(r.returned_units, 0))
        AS total_units_returned,

    ROUND(
        SUM(COALESCE(r.returned_units, 0)) /
        NULLIF(SUM(i.quantity), 0) * 100, 2
    ) AS unit_return_rate_pct,

    SUM(i.line_total) AS total_revenue,

    SUM(COALESCE(r.total_refunds, 0))
        AS total_refunds,

    ROUND(
        SUM(COALESCE(r.total_refunds, 0)) /
        NULLIF(SUM(i.line_total), 0) * 100, 2
    ) AS refund_rate_pct,

    SUM(i.line_total) -
    SUM(COALESCE(r.total_refunds, 0))
        AS revenue_after_refunds

FROM financial_analytics.items AS i

JOIN financial_analytics.products AS p
    ON i.product_id = p.product_id

JOIN financial_analytics.categories AS c
    ON p.category_id = c.category_id

LEFT JOIN returns_by_item AS r
    ON i.item_id = r.item_id

GROUP BY c.category_id, c.name

ORDER BY refund_rate_pct DESC;

-- 03. Return Reason Analysis

SELECT
    reason_code,

    COUNT(*) AS total_return_records,

    COUNT(DISTINCT item_id)
        AS distinct_returned_items,

    SUM(quantity_returned)
        AS total_units_returned,

    SUM(refund_amount) AS total_refunds,

    ROUND(
        AVG(refund_amount), 2
    ) AS average_refund_amount,

    ROUND(
        COUNT(*) /
        SUM(COUNT(*)) OVER () * 100, 2
    ) AS return_record_share_pct,

    ROUND(
        SUM(refund_amount) /
        SUM(SUM(refund_amount)) OVER () * 100, 2
    ) AS refund_share_pct

FROM financial_analytics.returns

GROUP BY reason_code

ORDER BY total_refunds DESC;

-- 04. Channel Return Performance

WITH returns_by_item AS (
    SELECT
        item_id,
        SUM(quantity_returned) AS returned_units,
        SUM(refund_amount) AS total_refunds
    FROM financial_analytics.returns
    GROUP BY item_id
)

SELECT
    t.channel,

    SUM(i.quantity) AS total_units_sold,

    SUM(COALESCE(r.returned_units, 0))
        AS total_units_returned,

    ROUND(
        SUM(COALESCE(r.returned_units, 0)) /
        NULLIF(SUM(i.quantity), 0) * 100, 2
    ) AS unit_return_rate_pct,

    SUM(i.line_total) AS total_revenue,

    SUM(COALESCE(r.total_refunds, 0))
        AS total_refunds,

    ROUND(
        SUM(COALESCE(r.total_refunds, 0)) /
        NULLIF(SUM(i.line_total), 0) * 100, 2
    ) AS refund_rate_pct,

    SUM(i.line_total) -
    SUM(COALESCE(r.total_refunds, 0))
        AS revenue_after_refunds

FROM financial_analytics.items AS i

JOIN financial_analytics.transactions AS t
    ON i.transaction_id = t.transaction_id

LEFT JOIN returns_by_item AS r
    ON i.item_id = r.item_id

GROUP BY t.channel

ORDER BY refund_rate_pct DESC;