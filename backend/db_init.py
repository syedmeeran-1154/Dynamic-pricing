import sqlite3

def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute('DROP TABLE IF EXISTS products')
    conn.execute('''CREATE TABLE products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, category TEXT, base_price REAL, stock INTEGER, demand INTEGER, img TEXT
    )''')

    # Using YOUR local images correctly
    items = [
        ('Vivo y400 pro', 'Electronics', 28000, 15, 80, 'static/images/vivo.jpg'), # Using high-quality placeholder
        ('iPhone 15 Pro', 'Electronics', 130000, 10, 95, 'static/images/iphone.jpg'),
        ('MacBook Air M2', 'Gadgets', 95000, 5, 85, 'static/images/macbook.jpg'),
        ('Daawat Basmati Rice', 'Grocery', 800, 100, 50, 'static/images/rice.jpg'),
        ('RedBus Sleeper', 'Transport', 1200, 30, 90, 'static/images/redbus.jpg'),
        ('Shatabdi Express', 'Transport', 2500, 20, 70, 'static/images/train.jpg'),
        ('Samsung S24 Ultra', 'Electronics', 124000, 12, 88, 'static/images/samsung.jpg'),
        ('Oppo Reno 11', 'Electronics', 35000, 25, 60, 'static/images/oppo.jpg')
    ]
    
    conn.executemany('INSERT INTO products (name, category, base_price, stock, demand, img) VALUES (?,?,?,?,?,?)', items)
    conn.commit()
    conn.close()
    print("Database Reset with Correct Images!")

init_db()