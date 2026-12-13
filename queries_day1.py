import sqlite3
import pandas as pd

# Create database
conn = sqlite3.connect(":memory:")

# Create sales table
conn.execute("""
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    region TEXT,
    amount REAL,
    sale_date TEXT,
    quantity INTEGER,
    discount REAL
)
""")

# Insert sales records
data = [
    (1, 'Laptop', 'North', 85000, '2026-01-15', 2, 0.05),
    (2, 'Phone', 'South', 45000, '2026-02-20', 5, 0.10),
    (3, 'Tablet', 'East', 32000, '2026-01-28', 3, 0.00),
    (4, 'Laptop', 'West', 85000, '2026-03-10', 1, 0.15),
    (5, 'Phone', 'North', 45000, '2026-02-05', 4, 0.05),
    (6, 'Headphones', 'South', 8000, '2026-03-15', 10, 0.00),
    (7, 'Tablet', 'North', 32000, '2026-04-01', 2, 0.08),
    (8, 'Laptop', 'East', 85000, '2026-01-20', 3, 0.10),
    (9, 'Phone', 'West', 45000, '2026-04-18', 6, 0.00),
    (10, 'Headphones', 'East', 8000, '2026-02-28', 8, 0.05),
    (11, 'Tablet', 'South', 32000, '2026-03-22', 1, 0.12),
    (12, 'Laptop', 'South', 85000, '2026-05-10', 2, None)
]

conn.executemany(
    "INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?, ?)",
    data
)

conn.commit()

print("Sales database created successfully!")

# Execute SQL queries
with open("queries_day1.sql", "r") as file:
    sql_queries = file.read()

queries = [
    q.strip() for q in sql_queries.split(";")
    if q.strip()
]

for i, query in enumerate(queries, start=1):
    print(f"\n--- Query {i} Results ---")
    df = pd.read_sql_query(query, conn)
    print(df)

# Export results to CSV
csv_df = pd.read_sql_query(
    "SELECT * FROM sales WHERE region = 'North'",
    conn
)

csv_df.to_csv("north_region_sales.csv", index=False)

print("\nCSV exported successfully!")

conn.close()