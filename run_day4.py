import sqlite3

# Connect to existing database
conn = sqlite3.connect("day2_practice.db")
cursor = conn.cursor()

# Read SQL file
with open("queries_day4.sql", "r") as file:
    sql_code = file.read()

# Execute SQL statements one by one
statements = sql_code.split(";")

for statement in statements:
    if statement.strip():
        cursor.execute(statement)

        if cursor.description:
            columns = [col[0] for col in cursor.description]

            print("\nQuery Output:")
            print("-" * 50)
            print(" | ".join(columns))
            print("-" * 50)

            for row in cursor.fetchall():
                print(row)

conn.commit()
conn.close()

print("\nDay 4 SQL execution completed successfully!")