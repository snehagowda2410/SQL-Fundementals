-- Day 3: SQL Aggregations
CREATE TABLE IF NOT EXISTS sales (
    sale_id INTEGER,
    product TEXT,
    region TEXT,
    category TEXT,
    sale_date TEXT,
    amount REAL
);

DELETE FROM sales;

INSERT INTO sales VALUES
(1, 'Laptop', 'South', 'Electronics', '2026-01-05', 50000),
(2, 'Mobile', 'North', 'Electronics', '2026-01-10', 20000),
(3, 'Chair', 'South', 'Furniture', '2026-02-05', 5000),
(4, 'Table', 'West', 'Furniture', '2026-02-10', 10000),
(5, 'Mobile', 'South', 'Electronics', '2026-03-05', 15000),
(6, 'Laptop', 'North', 'Electronics', '2026-03-10', 45000),
(7, 'Chair', 'West', 'Furniture', '2026-03-15', 7000),
(8, 'Table', 'South', 'Furniture', '2026-03-20', 12000);
-- Query 1: Count total sales records

SELECT COUNT(*) AS total_records
FROM sales;
-- Query 2: Calculate total sales amount

SELECT SUM(amount) AS total_sales
FROM sales;
-- Query 3: Calculate average sales amount

SELECT AVG(amount) AS average_sales
FROM sales;
-- Query 4: Find highest sales amount

SELECT MAX(amount) AS highest_sales
FROM sales;
-- Query 5: Find lowest sales amount

SELECT MIN(amount) AS lowest_sales
FROM sales;
-- Query 6: Calculate total sales by region

SELECT region, SUM(amount) AS total_sales
FROM sales
GROUP BY region;
-- Query 7: Calculate sales by category

SELECT category, SUM(amount) AS total_sales
FROM sales
GROUP BY category;
-- Query 8: Categories with sales above 50000

SELECT category, SUM(amount) AS total_sales
FROM sales
GROUP BY category
HAVING SUM(amount) > 50000;
-- Monthly sales report

SELECT
    SUBSTR(sale_date, 1, 7) AS sales_month,
    SUM(amount) AS monthly_sales
FROM sales
GROUP BY SUBSTR(sale_date, 1, 7)
ORDER BY sales_month;
-- Window function: Running total of sales

SELECT
    sale_id,
    product,
    amount,
    SUM(amount) OVER (
        ORDER BY sale_id
    ) AS running_total
FROM sales;