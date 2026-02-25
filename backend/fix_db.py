import sqlite3

def repair_database():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # This fills empty price, stock, or demand with 0 so the AI doesn't crash
    cursor.execute("UPDATE products SET base_price = 0 WHERE base_price IS NULL OR base_price = ''")
    cursor.execute("UPDATE products SET stock = 0 WHERE stock IS NULL OR stock = ''")
    cursor.execute("UPDATE products SET demand = 0 WHERE demand IS NULL OR demand = ''")
    
    conn.commit()
    print("Database Repaired! All empty values fixed.")
    conn.close()

if __name__ == "__main__":
    repair_database()