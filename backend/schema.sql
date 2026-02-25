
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
    