import sqlite3
from datetime import datetime

DB_NAME = 'supermarket.db'

def create_sale(user_id, items):
    """
    items: list of dicts [{product_id, quantity, price}]
    """
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    total = sum(item['quantity'] * item['price'] for item in items)
    sale_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    cur.execute('INSERT INTO sales (user_id, sale_date, total) VALUES (?, ?, ?)',
                (user_id, sale_date, total))
    sale_id = cur.lastrowid
    for item in items:
        cur.execute('INSERT INTO sale_items (sale_id, product_id, quantity, price) VALUES (?, ?, ?, ?)',
                    (sale_id, item['product_id'], item['quantity'], item['price']))
        # Update stock
        cur.execute('UPDATE products SET stock = stock - ? WHERE id = ?',
                    (item['quantity'], item['product_id']))
    conn.commit()
    conn.close()
    return sale_id

def get_sales():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute('SELECT * FROM sales')
    sales = cur.fetchall()
    conn.close()
    return sales

if __name__ == '__main__':
    # Example usage
    print(create_sale(1, [{'product_id': 1, 'quantity': 2, 'price': 2.5}]))
    print(get_sales())
