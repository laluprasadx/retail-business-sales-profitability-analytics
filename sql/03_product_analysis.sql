
-- Product Category & Subcategory Analysis

SELECT
    category,
    "sub-category",
    ROUND(SUM(sales)::numeric, 2) AS total_sales,
    ROUND(SUM(profit)::numeric, 2) AS total_profit,
    ROUND(
        SUM(profit)::numeric / NULLIF(SUM(sales)::numeric, 0) * 100,
        2
    ) AS profit_margin,
    SUM(quantity) AS units_sold

FROM superstore

GROUP BY category, "sub-category"

ORDER BY total_profit ASC;
