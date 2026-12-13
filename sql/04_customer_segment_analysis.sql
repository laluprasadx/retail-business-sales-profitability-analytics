
-- =====================================================
-- ANALYSIS 04: CUSTOMER SEGMENT ANALYSIS
-- PURPOSE: Compare sales and profitability by segment
-- =====================================================

SELECT
    segment,
    COUNT(DISTINCT customer_id) AS customers,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(sales)::numeric, 2) AS total_sales,
    ROUND(SUM(profit)::numeric, 2) AS total_profit,
    ROUND(
        SUM(profit)::numeric / SUM(sales)::numeric * 100,
        2
    ) AS profit_margin

FROM superstore

GROUP BY segment

ORDER BY total_sales DESC;
