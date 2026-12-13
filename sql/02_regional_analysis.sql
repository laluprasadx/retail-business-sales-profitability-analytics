
-- Regional Sales & Profitability Analysis

SELECT
    region,
    ROUND(SUM(sales)::numeric, 2) AS total_sales,
    ROUND(SUM(profit)::numeric, 2) AS total_profit,
    ROUND(
        SUM(profit)::numeric / SUM(sales)::numeric * 100,
        2
    ) AS profit_margin,
    COUNT(DISTINCT order_id) AS total_orders

FROM superstore

GROUP BY region

ORDER BY total_sales DESC;
