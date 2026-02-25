import sqlite3
import sqlite3

def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute('DROP TABLE IF EXISTS products')
    conn.execute('''
        CREATE TABLE products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT,
            base_price REAL,
            stock INTEGER,
            demand INTEGER,
            img TEXT
        )
    ''')
    # Notice the 'static/images/' prefix—this is the secret to fixing the images!
    items = [
        ('iPhone 15 Pro', 'Electronics', 134900, 50, 85, 'static/images/iphone.jpg'),
        ('Samsung Galaxy S24', 'Electronics', 79999, 30, 70, 'static/images/samsung.jpg'),
        ('MacBook Air M3', 'Electronics', 114900, 15, 95, 'static/images/macbook.jpg'),
        ('RedBus Prime', 'Travel', 1200, 100, 40, 'static/images/redbus.jpg'),
        ('Premium Basmati', 'Grocery', 450, 200, 60, 'static/images/rice.jpg')
    ]
    conn.executemany('INSERT INTO products (name, category, base_price, stock, demand, img) VALUES (?,?,?,?,?,?)', items)
    conn.commit()
    conn.close()
    print("Database synced with correct image paths!")

init_db()
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('DROP TABLE IF EXISTS products')
    conn.execute('''
        CREATE TABLE products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT,
            base_price REAL,
            stock INTEGER,
            demand INTEGER,
            img TEXT
        )
    ''')
    # Professional Indian Product Data
    items = [
        ('iPhone 15', 'Electronics', 79900, 50, 80, 'iphone.jpg'),
        ('Samsung S24', 'Electronics', 74999, 30, 60, 'samsung.jpg'),
        ('MacBook Air', 'Electronics', 114900, 20, 90, 'macbook.jpg'),
        ('RedBus Ticket', 'Transport', 850, 100, 40, 'redbus.jpg')
    ]
    conn.executemany('INSERT INTO products (name, category, base_price, stock, demand, img) VALUES (?,?,?,?,?,?)', items)
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print("Database Initialized!")