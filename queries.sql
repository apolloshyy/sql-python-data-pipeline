-- queries.sql
-- Simple questions we can ask the "sales" table.
-- Run them with a SQLite tool, for example:
--   sqlite3 sales.db < queries.sql

-- 1. Which products sold the most? (top 5 by number of items sold)
SELECT
    product,
    SUM(quantity) AS items_sold,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM sales
GROUP BY product
ORDER BY items_sold DESC
LIMIT 5;

-- 2. How much money did we earn each month?
SELECT
    strftime('%Y-%m', order_date) AS month,
    ROUND(SUM(revenue), 2) AS monthly_revenue
FROM sales
GROUP BY month
ORDER BY month;

-- 3. Sales by country
SELECT
    country,
    COUNT(*) AS number_of_orders,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM sales
GROUP BY country
ORDER BY total_revenue DESC;

-- 4. Sales by country and city
SELECT
    country,
    city,
    COUNT(*) AS number_of_orders,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM sales
GROUP BY country, city
ORDER BY total_revenue DESC;
