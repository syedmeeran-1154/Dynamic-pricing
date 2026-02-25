import sqlite3

# Connect to the database file (it will create it if it doesn't exist)
connection = sqlite3.connect('database.db')

with open('schema.sql', 'w') as f:
    f.write("""
    DROP TABLE IF EXISTS products;
    CREATE TABLE products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT,
        base_price REAL,
        stock INTEGER,
        demand INTEGER,
        img TEXT
    );
    INSERT INTO products (name, category, base_price, stock, demand, img)
    VALUES ('iPhone 15', 'Electronics', 79900, 50, 80, 'iphone.jpg');
    """)

# Run the commands we just wrote
with open('schema.sql') as f:
    connection.executescript(f.read())

connection.commit()
connection.close()
print("Success! Your database table 'products' is now created.")