import sqlite3
import hashlib

DB_NAME = 'supermarket.db'

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password, role='cashier'):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    try:
        cur.execute('INSERT INTO users (username, password, role) VALUES (?, ?, ?)',
                    (username, hash_password(password), role))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def authenticate_user(username, password):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute('SELECT password, role FROM users WHERE username = ?', (username,))
    row = cur.fetchone()
    conn.close()
    if row and row[0] == hash_password(password):
        return row[1]  # Return role
    return None

if __name__ == '__main__':
    # Example usage
    print('Registering admin:', register_user('admin', 'admin123', 'admin'))
    print('Authenticating admin:', authenticate_user('admin', 'admin123'))
