from contextlib import closing
from models import Product, Beverage, Food
from decimal import Decimal, ROUND_HALF_UP

# แปลงบาทเป็นสตางค์ก่อนบันทึก
def cents(amount):
    return int((Decimal(str(amount)) * 100).quantize(
        Decimal("1"), rounding=ROUND_HALF_UP))

class ProductRepository:
    def __init__(self, db):
        self.db = db

    def save(self, product):
        if isinstance(product, Beverage):
            kind, size = "beverage", product.size
        elif isinstance(product, Food):
            kind, size = "food", None
        else:
            kind, size = "product", None
        with closing(self.db.connect()) as conn, conn:
            conn.execute("""INSERT INTO products(name, price, kind, size)
                VALUES (?, ?, ?, ?) ON CONFLICT(name) DO NOTHING""",
                (product.name, cents(product.price), kind, size))
            pid = conn.execute("SELECT id FROM products WHERE name = ?",
                               (product.name,)).fetchone()[0]
        product.id = pid
        return pid

    def find_all(self):
        with closing(self.db.connect()) as conn:
            rows = conn.execute("SELECT id,name,price,kind,size FROM products ORDER BY id").fetchall()
        result = []
        for pid, name, price, kind, size in rows:
            if kind == "beverage":
                p = Beverage(name, price / 100, size)
            elif kind == "food":
                p = Food(name, price / 100)
            else:
                p = Product(name, price / 100)
            p.id = pid
            result.append(p)
        return result

class OrderRepository:
    def __init__(self, db):
        self.db = db

    def save(self, order, customer, customer_type, policy):
        if not order.items:
            raise ValueError("Empty order")
        subtotal = sum(cents(i.product.unit_price()) * i.quantity
                       for i in order.items)
        discount = cents(policy.calculate(subtotal / 100))
        with closing(self.db.connect()) as conn, conn:
            cursor = conn.execute("""INSERT INTO orders
                (customer, customer_type, subtotal, discount, total)
                VALUES (?, ?, ?, ?, ?)""",
                (customer, customer_type, subtotal, discount, subtotal-discount))
            oid = cursor.lastrowid
            for item in order.items:
                conn.execute("""INSERT INTO order_items
                    (order_id, product_id, product_name, quantity, unit_price)
                    VALUES (?, ?, ?, ?, ?)""",
                    (oid, item.product.id, item.product.name, item.quantity,
                     cents(item.product.unit_price())))
        return oid

    def history(self):
        with closing(self.db.connect()) as conn:
            return conn.execute("""SELECT id, customer, customer_type, total, created_at
                FROM orders ORDER BY id DESC""").fetchall()
