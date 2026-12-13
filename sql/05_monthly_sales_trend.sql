
-- ANALYSIS 05: MONTHLY SALES TREND

SELECT
    DATE_TRUNC(
        'month',
        order_date::date
    )::date AS sales_month,

    ROUND(SUM(sales)::numeric, 2) AS total_sales,

    ROUND(SUM(profit)::numeric, 2) AS total_profit,

    ROUND(
        SUM(profit)::numeric / SUM(sales)::numeric * 100,
        2
    ) AS profit_margin,

    COUNT(DISTINCT order_id) AS total_orders

FROM superstore

GROUP BY DATE_TRUNC('month', order_date::date)

ORDER BY sales_month;
