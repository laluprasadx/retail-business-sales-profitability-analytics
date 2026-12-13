
-- =====================================================
-- ANALYSIS 07: DISCOUNT IMPACT ANALYSIS
-- PURPOSE: Evaluate discounts and profitability
-- =====================================================

SELECT
    discount,
    COUNT(*) AS transactions,
    ROUND(SUM(sales)::numeric, 2) AS total_sales,
    ROUND(SUM(profit)::numeric, 2) AS total_profit,
    ROUND(
        SUM(profit)::numeric / SUM(sales)::numeric * 100,
        2
    ) AS profit_margin,
    SUM(quantity) AS units_sold

FROM superstore

GROUP BY discount

ORDER BY discount;
