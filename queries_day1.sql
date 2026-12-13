-- Query 1: Display all sales records
SELECT * FROM sales;

-- Query 2: Find sales from North region
SELECT * FROM sales WHERE region = 'North';

-- Query 3: Find sales above 40000
SELECT * FROM sales WHERE amount > 40000;

-- Query 4: AND
SELECT * FROM sales
WHERE region = 'North' AND amount > 40000;

-- Query 5: OR
SELECT * FROM sales
WHERE region = 'North' OR region = 'South';

-- Query 6: NOT
SELECT * FROM sales WHERE NOT region = 'North';

-- Query 7: LIKE
SELECT * FROM sales WHERE product LIKE 'L%';

-- Query 8: IN
SELECT * FROM sales WHERE region IN ('North', 'East');

-- Query 9: BETWEEN
SELECT * FROM sales WHERE amount BETWEEN 30000 AND 85000;

-- Query 10: IS NULL
SELECT * FROM sales WHERE discount IS NULL;