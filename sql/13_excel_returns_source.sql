-- Annual Returns for Excel Reporting

SELECT
    YEAR(return_date) AS return_year,
    COUNT(*) AS return_records,
    SUM(quantity_returned) AS units_returned,
    SUM(refund_amount) AS total_refunds

FROM financial_analytics.returns

GROUP BY YEAR(return_date)

ORDER BY return_year;