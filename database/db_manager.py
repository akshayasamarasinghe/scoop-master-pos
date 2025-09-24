import sqlite3
import os
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_path="scoop_master.db"):
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            with open(os.path.join("database", "schema.sql"), 'r') as f:
                cursor.executescript(f.read())
            conn.commit()

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def get_products(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM products")
            return cursor.fetchall()

    def get_toppings(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM toppings")
            return cursor.fetchall()

    def get_mixins(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM mixins")
            return cursor.fetchall()

    def get_cashiers(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM cashiers")
            return cursor.fetchall()

    def authenticate_cashier(self, name, pin):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM cashiers WHERE name = ? AND pin = ?", (name, pin))
            result = cursor.fetchone()
            return result[0] if result else None

    def create_order(self, cashier_id, total_amount):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO orders (cashier_id, total_amount) VALUES (?, ?)",
                         (cashier_id, total_amount))
            order_id = cursor.lastrowid
            conn.commit()
            return order_id

    def add_order_item(self, order_id, item_type, item_name, quantity, price):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO order_items (order_id, item_type, item_name, quantity, price) VALUES (?, ?, ?, ?, ?)",
                         (order_id, item_type, item_name, quantity, price))
            conn.commit()

    def get_orders_by_date(self, date=None):
        if date is None:
            date = datetime.now().strftime('%Y-%m-%d')

        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""SELECT o.*, c.name as cashier_name
                            FROM orders o
                            JOIN cashiers c ON o.cashier_id = c.id
                            WHERE date(o.order_date) = ?""", (date,))
            return cursor.fetchall()

    def get_sales_by_product(self, date=None):
        if date is None:
            date = datetime.now().strftime('%Y-%m-%d')

        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""SELECT oi.item_name, SUM(oi.quantity) as total_quantity,
                                   SUM(oi.price * oi.quantity) as total_sales
                            FROM order_items oi
                            JOIN orders o ON oi.order_id = o.id
                            WHERE date(o.order_date) = ?
                            GROUP BY oi.item_name
                            ORDER BY total_sales DESC""", (date,))
            return cursor.fetchall()

    def get_sales_by_cashier(self, date=None):
        if date is None:
            date = datetime.now().strftime('%Y-%m-%d')

        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""SELECT c.name, COUNT(o.id) as order_count,
                                   SUM(o.total_amount) as total_sales
                            FROM orders o
                            JOIN cashiers c ON o.cashier_id = c.id
                            WHERE date(o.order_date) = ?
                            GROUP BY c.name
                            ORDER BY total_sales DESC""", (date,))
            return cursor.fetchall()

    def get_daily_summary(self, date=None):
        if date is None:
            date = datetime.now().strftime('%Y-%m-%d')

        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""SELECT COUNT(id) as order_count, SUM(total_amount) as total_sales
                            FROM orders
                            WHERE date(order_date) = ?""", (date,))
            return cursor.fetchone()

    def insert_sample_data(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute("SELECT COUNT(*) FROM products")
            if cursor.fetchone()[0] > 0:
                return

            products = [
                ('Vanilla', 350.00, 'flavor', 'Classic vanilla ice cream'),
                ('Chocolate', 350.00, 'flavor', 'Rich chocolate ice cream'),
                ('Strawberry', 375.00, 'flavor', 'Fresh strawberry ice cream'),
                ('Mango', 400.00, 'flavor', 'Tropical mango ice cream')
            ]

            toppings = [
                ('Choco Chips', 75.00, 'topping'),
                ('Sprinkles', 50.00, 'topping'),
                ('Nuts', 100.00, 'topping'),
                ('Fruits', 125.00, 'topping')
            ]

            mixins = [
                ('Cookies', 150.00, 'mixin'),
                ('Brownies', 175.00, 'mixin'),
                ('Fudge', 125.00, 'mixin')
            ]

            cashiers = [
                ('Kasun Perera', '1234'),
                ('Sanduni Silva', '1234'),
                ('Nimal Fernando', '1234'),
                ('Priya Jayasinghe', '1234'),
                ('Manager', '0000')
            ]

            cursor.executemany("INSERT INTO products (name, base_price, category, description) VALUES (?, ?, ?, ?)", products)
            cursor.executemany("INSERT INTO toppings (name, price, type) VALUES (?, ?, ?)", toppings)
            cursor.executemany("INSERT INTO mixins (name, price, type) VALUES (?, ?, ?)", mixins)
            cursor.executemany("INSERT INTO cashiers (name, pin) VALUES (?, ?)", cashiers)

            conn.commit()