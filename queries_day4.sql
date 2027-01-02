-- WEEK 1 - DAY 4
-- SQL SUBQUERIES AND CTEs

-- Create sales table
DROP TABLE IF EXISTS sales_day4;

CREATE TABLE sales_day4 (
    sale_id INTEGER PRIMARY KEY,
    salesperson TEXT,
    region TEXT,
    sales_amount REAL
);

-- Insert sample data
INSERT INTO sales_day4 VALUES
(1, 'Ravi', 'South', 50000),
(2, 'Priya', 'North', 75000),
(3, 'Amit', 'South', 65000),
(4, 'Neha', 'North', 90000),
(5, 'Kiran', 'West', 40000),
(6, 'Rahul', 'West', 80000);

-- TASK 1: Non-correlated subquery
-- Find above-average sales

SELECT *
FROM sales_day4
WHERE sales_amount > (
    SELECT AVG(sales_amount)
    FROM sales_day4
);

-- TASK 2: Correlated subquery
-- Find top performer in each region

SELECT *
FROM sales_day4 s1
WHERE sales_amount = (
    SELECT MAX(s2.sales_amount)
    FROM sales_day4 s2
    WHERE s2.region = s1.region
);

-- TASK 3: Rewrite nested subquery using CTE

WITH AverageSales AS (
    SELECT AVG(sales_amount) AS avg_sales
    FROM sales_day4
)
SELECT *
FROM sales_day4
WHERE sales_amount > (
    SELECT avg_sales
    FROM AverageSales
);

-- TASK 4: Chain two CTEs

WITH RegionSales AS (
    SELECT region,
           SUM(sales_amount) AS total_sales
    FROM sales_day4
    GROUP BY region
),
HighSales AS (
    SELECT *
    FROM RegionSales
    WHERE total_sales > 100000
)
SELECT *
FROM HighSales
ORDER BY total_sales DESC;