import sqlite3
from pathlib import Path
from contextlib import closing

class Database:
    def __init__(self, filename=None):
        self.filename = filename or Path(__file__).with_name("cafe.db")

    def connect(self):
        conn = sqlite3.connect(self.filename)
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def create_tables(self):
        with closing(self.connect()) as conn, conn:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL UNIQUE,
                    price INTEGER NOT NULL CHECK(price >= 0),
                    kind TEXT NOT NULL CHECK(kind IN ('beverage','food','product')),
                    size TEXT
                );
                CREATE TABLE IF NOT EXISTS orders (
                    id INTEGER PRIMARY KEY,
                    customer TEXT NOT NULL,
                    customer_type TEXT NOT NULL,
                    subtotal INTEGER NOT NULL CHECK(subtotal >= 0),
                    discount INTEGER NOT NULL CHECK(discount BETWEEN 0 AND subtotal),
                    total INTEGER NOT NULL CHECK(total = subtotal - discount),
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                );
                CREATE TABLE IF NOT EXISTS order_items (
                    id INTEGER PRIMARY KEY,
                    order_id INTEGER NOT NULL REFERENCES orders(id),
                    product_id INTEGER NOT NULL REFERENCES products(id),
                    product_name TEXT NOT NULL,
                    quantity INTEGER NOT NULL CHECK(quantity > 0),
                    unit_price INTEGER NOT NULL CHECK(unit_price >= 0)
                );
            """)

if __name__ == "__main__":
    Database().create_tables()
    print("Database ready")
