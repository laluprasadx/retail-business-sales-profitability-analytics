
-- ANALYSIS 06A: TOP 10 PROFITABLE PRODUCTS

SELECT
    product_name,
    ROUND(SUM(sales)::numeric, 2) AS total_sales,
    ROUND(SUM(profit)::numeric, 2) AS total_profit,
    SUM(quantity) AS units_sold

FROM superstore

GROUP BY product_name

ORDER BY total_profit DESC

LIMIT 10;


-- ANALYSIS 06B: TOP 10 LOSS-MAKING PRODUCTS

SELECT
    product_name,
    ROUND(SUM(sales)::numeric, 2) AS total_sales,
    ROUND(SUM(profit)::numeric, 2) AS total_profit,
    SUM(quantity) AS units_sold

FROM superstore

GROUP BY product_name

HAVING SUM(profit) < 0

ORDER BY total_profit ASC

LIMIT 10;
