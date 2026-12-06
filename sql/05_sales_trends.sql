-- Annual Financial Performance

SELECT
    YEAR(partition_date) AS sales_year,
    SUM(line_total) AS total_revenue,
    SUM(quantity * cost_unit_price) AS total_cogs,
    SUM(gross_profit) AS total_gross_profit,

    ROUND(
        SUM(gross_profit) / SUM(line_total) * 100, 2
    ) AS gross_profit_margin_pct,

    SUM(quantity) AS total_units_sold,
    COUNT(DISTINCT transaction_id) AS total_transactions,
    SUM(quantity * discount_amount) AS total_discounts

FROM financial_analytics.items

GROUP BY YEAR(partition_date)

ORDER BY sales_year;


-- Annual Revenue Growth (YoY)

WITH annual_sales AS (
    SELECT
        YEAR(partition_date) AS sales_year,
        SUM(line_total) AS total_revenue
    FROM financial_analytics.items
    GROUP BY YEAR(partition_date)
)

SELECT
    sales_year,
    total_revenue,

    LAG(total_revenue) OVER (
        ORDER BY sales_year
    ) AS previous_year_revenue,

    ROUND(
        (
            total_revenue -
            LAG(total_revenue) OVER (
                ORDER BY sales_year
            )
        ) /
        LAG(total_revenue) OVER (
            ORDER BY sales_year
        ) * 100, 2
    ) AS revenue_growth_pct

FROM annual_sales
ORDER BY sales_year;


-- Monthly Sales Performance

SELECT
    YEAR(transaction_date) AS sales_year,
    MONTH(transaction_date) AS sales_month,

    SUM(total_amount) AS total_revenue,

    COUNT(*) AS total_transactions,

    ROUND(AVG(total_amount), 2)
        AS average_order_value

FROM financial_analytics.transactions

GROUP BY
    YEAR(transaction_date),
    MONTH(transaction_date)

ORDER BY
    sales_year,
    sales_month;



    SELECT
    COUNT(*) AS total_items,
    SUM(
        CASE
            WHEN i.partition_date <> DATE(t.transaction_date)
            THEN 1
            ELSE 0
        END
    ) AS date_mismatches
FROM financial_analytics.items AS i
JOIN financial_analytics.transactions AS t
    ON i.transaction_id = t.transaction_id;




    -- Monthly Revenue Growth (MoM)

WITH monthly_sales AS (
    SELECT
        YEAR(transaction_date) AS sales_year,
        MONTH(transaction_date) AS sales_month,
        SUM(total_amount) AS total_revenue
    FROM financial_analytics.transactions
    GROUP BY
        YEAR(transaction_date),
        MONTH(transaction_date)
),

monthly_comparison AS (
    SELECT
        sales_year,
        sales_month,
        total_revenue,
        LAG(total_revenue) OVER (
            ORDER BY sales_year, sales_month
        ) AS previous_month_revenue
    FROM monthly_sales
)

SELECT
    sales_year,
    sales_month,
    total_revenue,
    previous_month_revenue,
    ROUND(
        (total_revenue - previous_month_revenue)
        / NULLIF(previous_month_revenue, 0) * 100,
        2
    ) AS monthly_growth_pct
FROM monthly_comparison
ORDER BY sales_year, sales_month;



-- Seasonal Financial Performance

SELECT
    d.season,

    SUM(i.line_total) AS total_revenue,

    SUM(i.quantity * i.cost_unit_price)
        AS total_cogs,

    SUM(i.gross_profit) AS total_gross_profit,

    ROUND(
        SUM(i.gross_profit) /
        NULLIF(SUM(i.line_total), 0) * 100, 2
    ) AS gross_profit_margin_pct,

    SUM(i.quantity) AS total_units_sold,

    COUNT(DISTINCT i.transaction_id)
        AS total_transactions,

    SUM(i.quantity * i.discount_amount)
        AS total_discounts,

    ROUND(
        SUM(i.line_total) /
        SUM(SUM(i.line_total)) OVER () * 100, 2
    ) AS revenue_share_pct

FROM financial_analytics.items AS i

JOIN financial_analytics.transactions AS t
    ON i.transaction_id = t.transaction_id

JOIN financial_analytics.date_dim AS d
    ON t.date_id = d.date_id

GROUP BY d.season

ORDER BY total_revenue DESC;



-- Season Definition Validation

SELECT
    MONTH(`date`) AS month_number,
    MONTHNAME(`date`) AS month_name,
    season,
    COUNT(*) AS total_days

FROM financial_analytics.date_dim

GROUP BY
    MONTH(`date`),
    MONTHNAME(`date`),
    season

ORDER BY month_number;





-- Category Financial Performance

SELECT
    c.category_id,
    c.name AS category_name,

    SUM(i.line_total) AS total_revenue,

    SUM(i.quantity * i.cost_unit_price)
        AS total_cogs,

    SUM(i.gross_profit) AS total_gross_profit,

    ROUND(
        SUM(i.gross_profit) /
        NULLIF(SUM(i.line_total), 0) * 100, 2
    ) AS gross_profit_margin_pct,

    SUM(i.quantity) AS total_units_sold,

    SUM(i.quantity * i.discount_amount)
        AS total_discounts,

    ROUND(
        SUM(i.line_total) /
        SUM(SUM(i.line_total)) OVER () * 100, 2
    ) AS revenue_share_pct

FROM financial_analytics.items AS i

JOIN financial_analytics.products AS p
    ON i.product_id = p.product_id

JOIN financial_analytics.categories AS c
    ON p.category_id = c.category_id

GROUP BY c.category_id, c.name

ORDER BY total_revenue DESC;


-- Top 10 Products by Revenue

SELECT
    p.product_id,
    p.name AS product_name,
    c.name AS category_name,

    SUM(i.line_total) AS total_revenue,

    SUM(i.gross_profit) AS total_gross_profit,

    ROUND(
        SUM(i.gross_profit) /
        NULLIF(SUM(i.line_total), 0) * 100, 2
    ) AS gross_profit_margin_pct,

    SUM(i.quantity) AS total_units_sold,

    SUM(i.quantity * i.discount_amount)
        AS total_discounts

FROM financial_analytics.items AS i

JOIN financial_analytics.products AS p
    ON i.product_id = p.product_id

JOIN financial_analytics.categories AS c
    ON p.category_id = c.category_id

GROUP BY
    p.product_id,
    p.name,
    c.name

ORDER BY total_revenue DESC, p.product_id

LIMIT 10;




-- Top 10 Products by Gross Profit

SELECT
    p.product_id,
    p.name AS product_name,
    c.name AS category_name,

    SUM(i.line_total) AS total_revenue,

    SUM(i.gross_profit) AS total_gross_profit,

    ROUND(
        SUM(i.gross_profit) /
        NULLIF(SUM(i.line_total), 0) * 100, 2
    ) AS gross_profit_margin_pct,

    SUM(i.quantity) AS total_units_sold,

    SUM(i.quantity * i.discount_amount)
        AS total_discounts

FROM financial_analytics.items AS i

JOIN financial_analytics.products AS p
    ON i.product_id = p.product_id

JOIN financial_analytics.categories AS c
    ON p.category_id = c.category_id

GROUP BY
    p.product_id,
    p.name,
    c.name

ORDER BY total_gross_profit DESC, p.product_id

LIMIT 10;


-- High-Revenue, Low-Margin Products

SELECT
    p.product_id,
    p.name AS product_name,
    c.name AS category_name,

    SUM(i.line_total) AS total_revenue,

    SUM(i.gross_profit) AS total_gross_profit,

    ROUND(
        SUM(i.gross_profit) /
        NULLIF(SUM(i.line_total), 0) * 100, 2
    ) AS gross_profit_margin_pct,

    SUM(i.quantity * i.discount_amount)
        AS total_discounts

FROM financial_analytics.items AS i

JOIN financial_analytics.products AS p
    ON i.product_id = p.product_id

JOIN financial_analytics.categories AS c
    ON p.category_id = c.category_id

GROUP BY
    p.product_id,
    p.name,
    c.name

HAVING total_revenue >= 1000000
    AND gross_profit_margin_pct < 57.87

ORDER BY total_revenue DESC;




-- Brand Financial Performance

SELECT
    b.brand_id,
    b.name AS brand_name,

    COUNT(DISTINCT p.product_id) AS total_products,

    SUM(i.line_total) AS total_revenue,

    SUM(i.quantity * i.cost_unit_price)
        AS total_cogs,

    SUM(i.gross_profit) AS total_gross_profit,

    ROUND(
        SUM(i.gross_profit) /
        NULLIF(SUM(i.line_total), 0) * 100, 2
    ) AS gross_profit_margin_pct,

    SUM(i.quantity) AS total_units_sold,

    SUM(i.quantity * i.discount_amount)
        AS total_discounts,

    ROUND(
        SUM(i.line_total) /
        SUM(SUM(i.line_total)) OVER () * 100, 2
    ) AS revenue_share_pct

FROM financial_analytics.items AS i

JOIN financial_analytics.products AS p
    ON i.product_id = p.product_id

JOIN financial_analytics.brands AS b
    ON p.brand_id = b.brand_id

GROUP BY b.brand_id, b.name

ORDER BY total_revenue DESC;


-- Product Pareto Analysis

WITH product_sales AS (
    SELECT
        product_id,
        SUM(line_total) AS total_revenue
    FROM financial_analytics.items
    GROUP BY product_id
),

ranked_products AS (
    SELECT
        product_id,
        total_revenue,

        ROW_NUMBER() OVER (
            ORDER BY total_revenue DESC, product_id
        ) AS product_rank,

        COUNT(*) OVER () AS total_products,

        SUM(total_revenue) OVER ()
            AS company_revenue,

        SUM(total_revenue) OVER (
            ORDER BY total_revenue DESC, product_id
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
        ) AS cumulative_revenue

    FROM product_sales
)

SELECT
    MAX(total_products) AS total_products,

    CEIL(MAX(total_products) * 0.20)
        AS top_20_pct_products,

    SUM(
        CASE
            WHEN product_rank <= CEIL(total_products * 0.20)
            THEN total_revenue
            ELSE 0
        END
    ) AS top_20_pct_revenue,

    ROUND(
        SUM(
            CASE
                WHEN product_rank <= CEIL(total_products * 0.20)
                THEN total_revenue
                ELSE 0
            END
        ) / MAX(company_revenue) * 100, 2
    ) AS revenue_share_pct,

    MIN(
        CASE
            WHEN cumulative_revenue >= company_revenue * 0.80
            THEN product_rank
        END
    ) AS products_for_80_pct_revenue

FROM ranked_products;