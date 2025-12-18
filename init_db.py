import sqlite3
import os

DB_NAME = 'supermarket.db'
SCHEMA_FILE = 'supermarket_schema.sql'

def initialize_database():
    if not os.path.exists(DB_NAME):
        with sqlite3.connect(DB_NAME) as conn:
            with open(SCHEMA_FILE, 'r') as f:
                conn.executescript(f.read())
        print('Database initialized.')
    else:
        print('Database already exists.')

if __name__ == '__main__':
    initialize_database()
