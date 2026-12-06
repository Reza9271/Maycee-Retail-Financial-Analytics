SELECT
    YEAR(r.return_date) AS return_year,
    t.channel,
    rg.name AS region_name,
    COUNT(r.return_id) AS return_records,
    SUM(r.quantity_returned) AS units_returned,
    ROUND(SUM(r.refund_amount), 2) AS total_refunds
FROM financial_analytics.returns AS r

JOIN financial_analytics.transactions AS t
    ON r.transaction_id = t.transaction_id

JOIN financial_analytics.stores AS s
    ON t.store_id = s.store_id

JOIN financial_analytics.districts AS d
    ON s.district_id = d.district_id

JOIN financial_analytics.regions AS rg
    ON d.region_id = rg.region_id

GROUP BY
    YEAR(r.return_date),
    t.channel,
    rg.name

ORDER BY
    return_year,
    t.channel,
    region_name;



    SELECT
    COUNT(r.return_id) AS return_records,
    SUM(r.quantity_returned) AS units_returned,
    ROUND(SUM(r.refund_amount), 2) AS total_refunds
FROM financial_analytics.returns AS r

JOIN financial_analytics.transactions AS t
    ON r.transaction_id = t.transaction_id

JOIN financial_analytics.stores AS s
    ON t.store_id = s.store_id

JOIN financial_analytics.districts AS d
    ON s.district_id = d.district_id

JOIN financial_analytics.regions AS rg
    ON d.region_id = rg.region_id;