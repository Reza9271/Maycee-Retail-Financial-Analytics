-- 01. Discounted vs Non-Discounted Sales

SELECT
    CASE
        WHEN discount_amount > 0 THEN 'Discounted'
        ELSE 'Non-Discounted'
    END AS discount_status,

    COUNT(*) AS total_sales_lines,

    COUNT(DISTINCT transaction_id)
        AS total_transactions,

    SUM(quantity) AS total_units_sold,

    SUM(line_total) AS total_revenue,

    SUM(gross_profit) AS total_gross_profit,

    SUM(quantity * discount_amount)
        AS total_discounts,

    ROUND(
        SUM(gross_profit) /
        NULLIF(SUM(line_total), 0) * 100, 2
    ) AS gross_profit_margin_pct

FROM financial_analytics.items

GROUP BY discount_status

ORDER BY total_revenue DESC;

-- 02. Annual Discount Rate Analysis

SELECT
    YEAR(partition_date) AS sales_year,

    SUM(line_total + quantity * discount_amount)
        AS revenue_before_discount,

    SUM(quantity * discount_amount)
        AS total_discounts,

    SUM(line_total) AS total_revenue,

    ROUND(
        SUM(quantity * discount_amount) /
        NULLIF(
            SUM(line_total + quantity * discount_amount), 0
        ) * 100, 2
    ) AS discount_rate_pct,

    SUM(gross_profit) AS total_gross_profit,

    ROUND(
        SUM(gross_profit) /
        NULLIF(SUM(line_total), 0) * 100, 2
    ) AS gross_profit_margin_pct

FROM financial_analytics.items

GROUP BY YEAR(partition_date)

ORDER BY sales_year;

-- 03. Profitability by Discount Range

WITH discount_data AS (

    SELECT
        quantity,
        line_total,
        gross_profit,
        discount_amount,

        discount_amount /
        NULLIF(unit_price, 0) * 100
            AS discount_pct

    FROM financial_analytics.items
)

SELECT
    CASE
        WHEN discount_pct IS NULL THEN 'Undefined'
        WHEN discount_pct = 0 THEN 'No Discount'
        WHEN discount_pct <= 10 THEN 'Low Discount'
        WHEN discount_pct <= 20 THEN 'Medium Discount'
        WHEN discount_pct <= 30 THEN 'High Discount'
        ELSE 'Very High Discount'
    END AS discount_group,

    COUNT(*) AS total_sales_lines,

    SUM(quantity) AS total_units_sold,

    SUM(line_total) AS total_revenue,

    SUM(gross_profit) AS total_gross_profit,

    SUM(quantity * discount_amount)
        AS total_discounts,

    ROUND(
        SUM(gross_profit) /
        NULLIF(SUM(line_total), 0) * 100, 2
    ) AS gross_profit_margin_pct

FROM discount_data

GROUP BY discount_group

ORDER BY total_discounts ASC;


-- 04. Promotion Performance Analysis

SELECT
    p.type AS promotion_type,

    COUNT(DISTINCT p.promotion_id)
        AS total_promotions,

    COUNT(*) AS total_sales_lines,

    SUM(i.quantity) AS total_units_sold,

    SUM(i.line_total) AS total_revenue,

    SUM(i.quantity * i.discount_amount)
        AS total_discounts,

    SUM(i.gross_profit) AS total_gross_profit,

    ROUND(
        SUM(i.gross_profit) /
        NULLIF(SUM(i.line_total), 0) * 100, 2
    ) AS gross_profit_margin_pct

FROM financial_analytics.items AS i

JOIN financial_analytics.promotions AS p
    ON i.promotion_id = p.promotion_id

GROUP BY p.type

ORDER BY total_revenue DESC;

