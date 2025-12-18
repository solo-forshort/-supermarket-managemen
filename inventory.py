import sqlite3

DB_NAME = 'supermarket.db'

def add_product(name, category, price, stock):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute('INSERT INTO products (name, category, price, stock) VALUES (?, ?, ?, ?)',
                (name, category, price, stock))
    conn.commit()
    conn.close()

def update_stock(product_id, new_stock):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute('UPDATE products SET stock = ? WHERE id = ?', (new_stock, product_id))
    conn.commit()
    conn.close()

def get_all_products():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute('SELECT * FROM products')
    products = cur.fetchall()
    conn.close()
    return products

if __name__ == '__main__':
    add_product('Milk', 'Dairy', 2.5, 100)
    add_product('Bread', 'Bakery', 1.2, 50)
    print(get_all_products())
