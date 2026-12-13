
-- Retail Business Overview

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,

    ROUND(SUM(sales)::numeric, 2) AS total_sales,

    ROUND(SUM(profit)::numeric, 2) AS total_profit,

    ROUND(
        (SUM(profit)::numeric / SUM(sales)::numeric) * 100,
        2
    ) AS overall_profit_margin

FROM superstore;
