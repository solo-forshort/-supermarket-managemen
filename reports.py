import sqlite3

DB_NAME = 'supermarket.db'

def sales_report():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute('''
        SELECT s.id, s.sale_date, u.username, s.total
        FROM sales s
        JOIN users u ON s.user_id = u.id
        ORDER BY s.sale_date DESC
    ''')
    report = cur.fetchall()
    conn.close()
    return report

def inventory_report():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute('SELECT id, name, category, price, stock FROM products')
    report = cur.fetchall()
    conn.close()
    return report

if __name__ == '__main__':
    print('Sales Report:', sales_report())
    print('Inventory Report:', inventory_report())
