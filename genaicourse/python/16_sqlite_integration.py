import sqlite3
import pandas as pd

# Connect to SQLite database (creates file if not exists)
# Using ':memory:' for a temporary in-memory database for this example
conn = sqlite3.connect(':memory:')

# Create a cursor object
cursor = conn.cursor()

# Create table
cursor.execute('''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price REAL
)
''')

# Insert data
products = [
    ('Laptop', 999.99),
    ('Mouse', 25.50),
    ('Monitor', 199.99)
]
cursor.executemany('INSERT INTO products (name, price) VALUES (?, ?)', products)
conn.commit()

# Query data using pandas
query = "SELECT * FROM products WHERE price > 100"
df = pd.read_sql_query(query, conn)

print("High value products:")
print(df)

# Close connection
conn.close()
