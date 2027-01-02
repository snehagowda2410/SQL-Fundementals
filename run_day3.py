import sqlite3

# Connect to database
conn = sqlite3.connect("day2_practice.db")

# Read SQL file
with open("queries_day3.sql", "r") as file:
    sql_code = file.read()

# Execute SQL commands
conn.executescript(sql_code)

# Display Query 1 result
cursor = conn.cursor()
cursor.execute("""
    SELECT COUNT(*) AS total_records
    FROM sales;
""")

print("Query 1: Total Sales Records")
print(cursor.fetchone())
cursor.execute("""
    SELECT SUM(amount) AS total_sales
    FROM sales;
""")

print("Query 2: Total Sales Amount")
print(cursor.fetchone())
cursor.execute("""
    SELECT AVG(amount) AS average_sales
    FROM sales;
""")

print("Query 3: Average Sales")
print(cursor.fetchone())
cursor.execute("""
    SELECT MAX(amount) AS highest_sales
    FROM sales;
""")

print("Query 4: Highest Sales")
print(cursor.fetchone())
cursor.execute("""
    SELECT MIN(amount) AS lowest_sales
    FROM sales;
""")

print("Query 5: Lowest Sales")
print(cursor.fetchone())
cursor.execute("""
    SELECT region, SUM(amount) AS total_sales
    FROM sales
    GROUP BY region;
""")

print("Query 6: Sales by Region")
for row in cursor.fetchall():
    print(row)
    cursor.execute("""
    SELECT category, SUM(amount) AS total_sales
    FROM sales
    GROUP BY category;
""")

print("Query 7: Sales by Category")
for row in cursor.fetchall():
    print(row)
    cursor.execute("""
    SELECT category, SUM(amount) AS total_sales
    FROM sales
    GROUP BY category
    HAVING SUM(amount) > 50000;
""")

print("Query 8: Categories with Sales Above 50000")
for row in cursor.fetchall():
    print(row)
    cursor.execute("""
    SELECT
        SUBSTR(sale_date, 1, 7) AS sales_month,
        SUM(amount) AS monthly_sales
    FROM sales
    GROUP BY SUBSTR(sale_date, 1, 7)
    ORDER BY sales_month;
""")

print("Monthly Sales Report")
for row in cursor.fetchall():
    print(row)
    cursor.execute("""
    SELECT
        sale_id,
        product,
        amount,
        SUM(amount) OVER (
            ORDER BY sale_id
        ) AS running_total
    FROM sales;
""")

print("Window Function: Running Sales Total")
for row in cursor.fetchall():
    print(row)
# Close connection
conn.close()