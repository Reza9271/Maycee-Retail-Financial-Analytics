-- 01. Known vs Guest Customers

SELECT
    CASE
        WHEN t.customer_id IS NULL
          OR t.customer_id =
            '00000000-0000-0000-0000-000000000000'
        THEN 'Guest Customer'
        ELSE 'Known Customer'
    END AS customer_type,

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

    ROUND(
        SUM(i.line_total) /
        SUM(SUM(i.line_total)) OVER () * 100, 2
    ) AS revenue_share_pct

FROM financial_analytics.transactions AS t

JOIN financial_analytics.items AS i
    ON t.transaction_id = i.transaction_id

GROUP BY customer_type

ORDER BY total_revenue DESC;

-- 02. Customer Purchase Frequency

WITH customer_summary AS (

    SELECT
        customer_id,

        COUNT(*) AS total_transactions,

        SUM(total_amount) AS total_revenue

    FROM financial_analytics.transactions

    WHERE customer_id IS NOT NULL
      AND customer_id <>
        '00000000-0000-0000-0000-000000000000'

    GROUP BY customer_id
)

SELECT
    CASE
        WHEN total_transactions = 1
            THEN 'One-Time Customer'
        WHEN total_transactions <= 5
            THEN 'Occasional Customer'
        WHEN total_transactions <= 20
            THEN 'Repeat Customer'
        ELSE 'Frequent Customer'
    END AS customer_segment,

    COUNT(*) AS total_customers,

    SUM(total_transactions)
        AS total_transactions,

    SUM(total_revenue) AS total_revenue,

    ROUND(
        AVG(total_revenue), 2
    ) AS average_revenue_per_customer,

    ROUND(
        COUNT(*) /
        SUM(COUNT(*)) OVER () * 100, 2
    ) AS customer_share_pct,

    ROUND(
        SUM(total_revenue) /
        SUM(SUM(total_revenue)) OVER () * 100, 2
    ) AS revenue_share_pct

FROM customer_summary

GROUP BY customer_segment

ORDER BY total_revenue DESC;

-- 03. Annual Customer Retention

WITH annual_customers AS (

    SELECT DISTINCT
        customer_id,
        YEAR(transaction_date) AS sales_year

    FROM financial_analytics.transactions

    WHERE customer_id IS NOT NULL
      AND customer_id <>
        '00000000-0000-0000-0000-000000000000'
)

SELECT
    p.sales_year AS previous_year,

    p.sales_year + 1 AS current_year,

    COUNT(p.customer_id)
        AS previous_year_customers,

    COUNT(c.customer_id)
        AS retained_customers,

    COUNT(p.customer_id) - COUNT(c.customer_id)
        AS non_returning_customers,

    ROUND(
        COUNT(c.customer_id) /
        NULLIF(COUNT(p.customer_id), 0) * 100, 2
    ) AS retention_rate_pct

FROM annual_customers AS p

LEFT JOIN annual_customers AS c
    ON p.customer_id = c.customer_id
    AND c.sales_year = p.sales_year + 1

WHERE p.sales_year < (
    SELECT MAX(sales_year)
    FROM annual_customers
)

GROUP BY p.sales_year

ORDER BY p.sales_year;

-- 04. Customer RFM Analysis

WITH reference_date AS (

    SELECT
        DATE_ADD(
            DATE(MAX(transaction_date)),
            INTERVAL 1 DAY
        ) AS analysis_date

    FROM financial_analytics.transactions
)

SELECT
    t.customer_id,

    MIN(t.transaction_date)
        AS first_purchase_date,

    MAX(t.transaction_date)
        AS last_purchase_date,

    DATEDIFF(
        r.analysis_date,
        MAX(t.transaction_date)
    ) AS recency_days,

    COUNT(*) AS frequency,

    SUM(t.total_amount) AS monetary_value,

    ROUND(
        AVG(t.total_amount), 2
    ) AS average_order_value

FROM financial_analytics.transactions AS t

CROSS JOIN reference_date AS r

WHERE t.customer_id IS NOT NULL
  AND t.customer_id <>
    '00000000-0000-0000-0000-000000000000'

GROUP BY
    t.customer_id,
    r.analysis_date

ORDER BY monetary_value DESC

LIMIT 10;