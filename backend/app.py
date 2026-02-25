from flask import Flask, render_template, request, jsonify, session
import sqlite3

app = Flask(__name__)
app.secret_key = 'dynamic_store_mega_final_2026'

# Advanced System State
SYSTEM_STATE = {
    "is_raining": False,
    "festival": "None",
    "flash_sale": False, 
    "total_revenue": 0.0
}

def get_db_connection():
    conn = sqlite3.connect('database.db', check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    # Now serving the single-page application
    return render_template('index.html')

@app.route('/api/products', methods=['GET'])
def get_products():
    conn = get_db_connection()
    db_products = conn.execute('SELECT * FROM products').fetchall()
    conn.close()
    return jsonify([dict(p) for p in db_products])

@app.route('/api/system-state', methods=['GET'])
def get_state():
    return jsonify(SYSTEM_STATE)

@app.route('/api/toggle', methods=['POST'])
def toggle_feature():
    feature = request.json.get('feature')
    if feature in SYSTEM_STATE:
        SYSTEM_STATE[feature] = not SYSTEM_STATE[feature]
    return jsonify(SYSTEM_STATE)

@app.route('/api/record-sale', methods=['POST'])
def record_sale():
    data = request.json
    conn = get_db_connection()
    # Atomic stock decrement
    conn.execute('UPDATE products SET stock = stock - 1 WHERE id = ? AND stock > 0', (data['id'],))
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Neural Transaction Complete"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)