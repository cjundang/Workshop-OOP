# WST-05 — OOP Application with SQLite Database

**Smart Café v5.0 | 60 นาที | Python 3 + Tkinter + sqlite3**

## 1. เป้าหมายและการเตรียมตัว

เมื่อจบใบงาน ผู้เรียนสามารถแปลง Attribute เป็นข้อมูลตาราง อ่านแถวกลับเป็น Object ใช้ Repository แยก SQL จาก GUI และบันทึกคำสั่งซื้อแบบ Transaction ได้ โดยต่อยอด WST-04 ไม่ใช้ ORM ภายนอก

สร้างโฟลเดอร์ `worksheet05` เปิดด้วย VS Code และเปิด Terminal ในโฟลเดอร์นี้ ตรวจสอบ `python --version` และ `python -m tkinter` (บางระบบใช้ `python3` หรือ `py`) ปิดหน้าต่างทดสอบก่อนทำต่อ หาก Linux ไม่มี Tkinter ให้ติดตั้งแพ็กเกจ python3-tk ของระบบก่อนเรียน

ทุกบล็อกที่ระบุชื่อไฟล์ให้คัดลอกทั้งบล็อกลงไฟล์นั้น บันทึกก่อนรัน ผู้สอนสาธิตก่อนแล้วให้ผู้เรียนทำตาม ไม่ต้องพิมพ์โค้ดยาวทีละบรรทัด

## Step 1 — จาก Object สู่ฐานข้อมูล (5 นาที)

เมื่อปิด WST-04 รายการสั่งซื้อใน RAM หายไป SQLite เก็บข้อมูลในไฟล์ที่เปิดใหม่ได้ เราเก็บ Attribute ไม่ใช่ Method หรือ Class ทั้งตัว เมื่อต้องการใช้ Method ต้องสร้าง Object จากข้อมูลอีกครั้ง

| OOP | SQLite |
|---|---|
| Product | products |
| Order | orders |
| OrderItem | order_items |
| Attribute | column |
| Object identity | primary key |
| Relationship | foreign key |

สร้าง `models.py` โดยนำ Class จาก WST-04 มาใช้ เพิ่ม `id` ให้ Product เพื่อเชื่อมกับฐานข้อมูล โค้ดพร้อมคัดลอก:

```python
class Product:
    def __init__(self, name, price):
        self.id = None
        self.name = name
        self.price = price

    def unit_price(self):
        return self.price


class Beverage(Product):
    def __init__(self, name, price, size="Regular"):
        super().__init__(name, price)
        self.size = size

    def unit_price(self):
        extra = 10 if self.size == "Large" else 0
        return super().unit_price() + extra


class Food(Product):
    pass

class OrderItem:
    def __init__(self, product):
        self.product = product
        self._quantity = 1

    @property
    def quantity(self):
        return self._quantity

    def add(self):
        self._quantity += 1

    def total(self):
        return self.product.unit_price() * self.quantity

class Order:
    def __init__(self):
        self._items = []

    @property
    def items(self):
        return tuple(self._items)

    def add_product(self, product):
        for item in self._items:
            if item.product is product:
                item.add()
                return
        self._items.append(OrderItem(product))

    def remove_item(self, index):
        if 0 <= index < len(self._items):
            self._items.pop(index)

    def total(self):
        return sum(item.total() for item in self._items)

    def reset(self):
        self._items.clear()

from abc import ABC, abstractmethod


class Discount(ABC):
    @abstractmethod
    def calculate(self, amount):
        pass


class RegularDiscount(Discount):
    def calculate(self, amount):
        return 0


class MemberDiscount(Discount):
    def calculate(self, amount):
        return amount * 0.10
```

ทดลองอ่าน `Beverage.unit_price()` ว่าทำไม Large เพิ่ม 10 บาท และ `OrderItem` เก็บจำนวนแทน Product เพราะสินค้าเดียวกันอาจอยู่หลายคำสั่งซื้อ

## Step 2 — สร้างฐานข้อมูล (10 นาที)

สร้าง `database.py`:

```python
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
```

รัน `python database.py` จะเห็น Database ready และไฟล์ cafe.db เกิดขึ้นข้างไฟล์ Python

`CREATE TABLE IF NOT EXISTS` ทำให้เปิดโปรแกรมซ้ำได้โดยไม่ลบข้อมูล `INTEGER PRIMARY KEY` ให้ SQLite สร้าง ID; `REFERENCES` เชื่อมรายการกับคำสั่งซื้อและสินค้า ต้องเปิด foreign_keys ทุก connection. จำนวนเงินเก็บเป็นสตางค์ เช่น 45 บาท = 4500 เพื่อไม่ใช้ REAL ในฐานข้อมูล ส่วน Method เดิมยังรับบาทเพื่อให้ต่อยอดได้ง่าย `closing` ปิด connection และ `with conn` commit หรือ rollback เมื่อเกิดข้อผิดพลาด

ความสัมพันธ์: products (1) — (N) order_items (N) — (1) orders. ชื่อและราคาขณะขายถูกเก็บซ้ำใน order_items เพื่อรักษาประวัติแม้ราคาสินค้าเปลี่ยน

## Step 3 — สร้าง Repository และบันทึกสินค้า (10 นาที)

สร้าง `repositories.py` คัดลอกทั้งไฟล์ (รวม OrderRepository สำหรับ Step 5):

```python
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
```

ผู้สอนชี้ให้ดู save(): รับ Object, ตรวจประเภทด้วย isinstance เพื่อเก็บชนิด, แปลงราคาเป็นสตางค์ และ INSERT ด้วย placeholder `?` ซึ่งแยกข้อมูลจาก SQL. การใช้ชื่อ UNIQUE และ ON CONFLICT DO NOTHING ทำให้การเตรียมเมนูซ้ำไม่สร้างรายการซ้ำ; save ในตัวอย่างนี้เป็นการเพิ่มถ้ายังไม่มี ไม่ใช่การแก้ไขราคา

สร้าง `seed.py`:

```python
from database import Database
from models import Beverage, Food
from repositories import ProductRepository

def seed_products(repo):
    for product in [
        Beverage("Americano (Regular)", 45),
        Beverage("Americano (Large)", 45, "Large"),
        Beverage("Cappuccino (Regular)", 60),
        Beverage("Matcha Latte (Large)", 65, "Large"),
        Food("Chocolate Cake", 75),
        Food("Croissant", 55),
    ]:
        repo.save(product)

if __name__ == "__main__":
    db = Database()
    db.create_tables()
    repo = ProductRepository(db)
    seed_products(repo)
    for p in repo.find_all():
        print(p.id, type(p).__name__, p.name, p.unit_price())
```

รัน `python seed.py` สองครั้ง ควรมี 6 รายการเท่าเดิม (เมื่อใช้ฐานข้อมูลใหม่) Americano Large ราคา 55.0 บาท

## Step 4 — อ่านข้อมูลกลับเป็น Object (5 นาที)

สร้าง `04_read.py`:

```python
from database import Database
from repositories import ProductRepository

repo = ProductRepository(Database())
for p in repo.find_all():
    print(p.id, type(p).__name__, p.name, p.unit_price())
```

รัน `python 04_read.py` หลัง seed.py สังเกตว่าข้อมูลที่อ่านกลับเป็น Beverage หรือ Food ไม่ใช่ tuple แล้วเรียก unit_price() ได้ตามชนิดจริง นี่คือ Polymorphism และการ mapping ด้วยตนเอง

คำถาม: หากเก็บราคา Large เป็น 55 แทนราคาพื้นฐาน 45 แล้วสร้าง Beverage ใหม่ จะได้ราคาเท่าไร? ทดลองคิดก่อนตอบ (จะบวก 10 ซ้ำ)

## Step 5 — บันทึก Order และ OrderItem (10 นาที)

กลับไปอ่าน OrderRepository.save ใน repositories.py: INSERT orders ก่อน รับ lastrowid แล้ว INSERT order_items ทุกแถวภายใน transaction เดียว หากรายการใดผิดพลาด จะ rollback ทั้งคำสั่งซื้อ ไม่เหลือหัวรายการที่ไม่มีรายละเอียด

สร้าง `05_test_order.py`:

```python
from database import Database
from repositories import ProductRepository, OrderRepository
from models import Order, MemberDiscount

db = Database()
products = ProductRepository(db).find_all()
menu = {p.name: p for p in products}
order = Order()
order.add_product(menu["Americano (Large)"])
order.add_product(menu["Americano (Large)"])
order.add_product(menu["Chocolate Cake"])
repo = OrderRepository(db)
oid = repo.save(order, "Demo", "Member", MemberDiscount())
print("Saved order:", oid)
print(repo.history()[0])
```

รัน `python 05_test_order.py` ยอดก่อนลด 185 บาท ส่วนลด 18.50 ยอดสุทธิ 166.50 บาท (16650 สตางค์) ทุกครั้งที่รันจะสร้างคำสั่งซื้อใหม่โดยตั้งใจ

## Step 6 — ประกอบ GUI v5.0 (10 นาที)

สร้าง `main.py` คัดลอกโค้ดทั้งหมดต่อไปนี้ เป็น Starter Code ที่ต่อยอดหน้าจอ WST-04:

```python
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from models import Order, RegularDiscount, MemberDiscount
from database import Database
from repositories import ProductRepository, OrderRepository, cents
from seed import seed_products

class CafeApp:
    def __init__(self, root, products, order_repo):
        self.root = root
        root.title("Smart Café v5.0")
        root.geometry("1000x600")
        self.products = products
        self.order_repo = order_repo
        self.discounts = {
            "Regular": RegularDiscount(),
            "Member": MemberDiscount(),
        }
        self.order = Order()
        ttk.Label(root, text="SMART CAFÉ", font=("Arial", 24, "bold")).pack(pady=10)
        customer = ttk.Frame(root, padding=8)
        customer.pack(fill="x")
        ttk.Label(customer, text="Customer:").pack(side="left")
        self.customer_entry = ttk.Entry(customer)
        self.customer_entry.pack(side="left", padx=8)
        ttk.Label(customer, text="Customer type:").pack(side="left")
        self.customer_type = ttk.Combobox(
            customer, values=list(self.discounts), state="readonly", width=12)
        self.customer_type.set("Regular")
        self.customer_type.pack(side="left", padx=8)
        self.customer_type.bind("<<ComboboxSelected>>", self.refresh)
        body = ttk.Frame(root, padding=10)
        body.pack(fill="both", expand=True)
        menu = ttk.LabelFrame(body, text="Menu", padding=10)
        menu.pack(side="left", fill="y", padx=(0, 10))
        for product in self.products:
            ttk.Button(menu, text=f"{product.name} - {product.unit_price()} Baht",
                       command=lambda p=product: self.add_product(p)).pack(fill="x", pady=4)
        panel = ttk.LabelFrame(body, text="Current Order", padding=10)
        panel.pack(side="left", fill="both", expand=True)
        self.table = ttk.Treeview(panel, columns=("name", "qty", "price", "amount"),
                                  show="headings", selectmode="browse", height=7)
        for key, title, width in [("name", "Item", 145), ("qty", "Qty", 45),
                                  ("price", "Price", 65), ("amount", "Amount", 75)]:
            self.table.heading(key, text=title)
            self.table.column(key, width=width, anchor="center")
        self.table.pack(fill="both", expand=True)
        self.subtotal_label = ttk.Label(panel, text="Subtotal: 0.00 Baht")
        self.subtotal_label.pack()
        self.discount_label = ttk.Label(panel, text="Discount: 0.00 Baht")
        self.discount_label.pack()
        self.total_label = ttk.Label(panel, text="Total: 0.00 Baht", font=("Arial", 16, "bold"))
        self.total_label.pack(pady=8)
        ttk.Button(panel, text="Reset Order", command=self.reset_order).pack(side="right")
        ttk.Button(panel, text="Remove Selected",
                   command=self.remove_selected).pack(side="left")
        ttk.Button(panel, text="Checkout", command=self.checkout).pack(side="right")
        ttk.Button(panel, text="History", command=self.show_history).pack(side="left")
        self.status = ttk.Label(root, text="Ready to order", padding=8)
        self.status.pack(fill="x")

    def add_product(self, product):
        self.order.add_product(product)
        customer = self.customer_entry.get().strip() or "Guest"
        self.status.config(text=f"{customer}: added {product.name}")
        self.refresh()

    def refresh(self, event=None):
        for row in self.table.get_children():
            self.table.delete(row)
        for index, item in enumerate(self.order.items):
            self.table.insert("", "end", iid=str(index), values=(
                item.product.name, item.quantity,
                item.product.unit_price(), item.total()))
        subtotal = self.order.total()
        policy = self.discounts[self.customer_type.get()]
        discount = cents(policy.calculate(subtotal)) / 100
        self.subtotal_label.config(text=f"Subtotal: {subtotal:.2f} Baht")
        self.discount_label.config(text=f"Discount: {discount:.2f} Baht")
        self.total_label.config(text=f"Total: {subtotal - discount:.2f} Baht")

    def remove_selected(self):
        selected = self.table.selection()
        if not selected:
            self.status.config(text="Please select an item")
            return
        self.order.remove_item(int(selected[0]))
        self.refresh()
        self.status.config(text="Item removed")

    def reset_order(self):
        self.order.reset()
        self.refresh()
        self.status.config(text="Order reset")

    def checkout(self):
        if not self.order.items:
            messagebox.showwarning("Checkout", "Order is empty")
            return
        customer = self.customer_entry.get().strip() or "Guest"
        kind = self.customer_type.get()
        try:
            oid = self.order_repo.save(self.order, customer, kind,
                                       self.discounts[kind])
        except (sqlite3.Error, ValueError) as error:
            messagebox.showerror("Save failed", str(error))
            return
        self.reset_order()
        self.status.config(text=f"Order #{oid} saved")
        messagebox.showinfo("Checkout", f"Order #{oid} saved")

    def show_history(self):
        try:
            rows = self.order_repo.history()
        except sqlite3.Error as error:
            messagebox.showerror("Database error", str(error))
            return
        win = tk.Toplevel(self.root)
        win.title("Order History (UTC)")
        table = ttk.Treeview(win, columns=("id", "customer", "type", "total", "date"),
                             show="headings")
        for col in ("id", "customer", "type", "total", "date"):
            table.heading(col, text=col.title())
            table.column(col, width=135)
        for oid, customer, kind, total, date in rows:
            table.insert("", "end", values=(oid, customer, kind, f"{total/100:.2f}", date))
        table.pack(fill="both", expand=True)

if __name__ == "__main__":
    db = Database()
    db.create_tables()
    repo = ProductRepository(db)
    seed_products(repo)
    root = tk.Tk()
    app = CafeApp(root, repo.find_all(), OrderRepository(db))
    root.mainloop()
```

รัน `python main.py` เลือกสินค้า เลือก Member กด Checkout แล้วกด History ปิดโปรแกรมและเปิดใหม่ ประวัติยังอยู่

GUI รับ Repository ผ่าน constructor (Dependency Injection) ไม่เขียน SQL ใน callback. เมื่อ Checkout สำเร็จจึง reset; หากบันทึกไม่สำเร็จจะเก็บรายการไว้ให้ลองใหม่ History แสดงเวลาจาก SQLite เป็น UTC และยอดบาท โปรแกรมนี้จำลองการขาย ไม่ได้ตัดเงินจริง

## Step 7 — ทดสอบและประยุกต์ (10 นาที)

| ทดสอบ | ผลที่คาดหวัง |
|---|---|
| เปิดโปรแกรมใหม่ | เมนู 6 รายการ |
| Large 2 + Cake 1 | 185.00 |
| เลือก Member | 166.50 |
| Checkout | ได้ ID และรายการถูกล้าง |
| Checkout เมื่อว่าง | แจ้งเตือน ไม่เพิ่ม order |
| ปิดแล้วเปิดใหม่ | History ยังมีข้อมูล |
| รัน seed ซ้ำ | ไม่เพิ่มเมนูซ้ำ |

### ภารกิจเติมโค้ด
เพิ่ม VIPDiscount ใน models.py ให้ลด 20% แล้ว import และเพิ่มใน self.discounts ของ main.py ด้วยตนเอง ทดสอบยอด 185 บาท ต้องเหลือ 148 บาท และตรวจ History หลังเปิดใหม่

```python
class VIPDiscount(Discount):
    def calculate(self, amount):
        return __________
```

### โจทย์เสริม
เพิ่ม Food ชื่อ Brownie ราคา 50 บาทใน seed.py แล้วรันใหม่ ตรวจว่าเมนูแสดงสินค้าใหม่โดยไม่ต้องแก้ GUI หรือ OrderRepository

### คำถามสรุป
1. เหตุใดไม่เก็บ Method ลง SQLite?
2. Product.id เชื่อมกับคอลัมน์ใด?
3. หาก INSERT รายละเอียดล้มเหลว Transaction ช่วยอย่างไร?
4. เหตุใด GUI จึงไม่ต้องรู้คำสั่ง SQL?

## การส่งงานและเกณฑ์ประเมิน
ส่ง models.py, database.py, repositories.py, seed.py, main.py, cafe.db และภาพหน้าจอ History ที่มีรายการ VIP (ใช้ข้อมูลสมมติเท่านั้น)

| เกณฑ์ | คะแนน |
|---|---:|
| GUI และ Checkout ทำงาน | 5 |
| Mapping Object และ Repository | 5 |
| ทดลองและอธิบายผล | 3 |
| เพิ่ม VIP | 3 |
| ทดสอบ persistence และอธิบาย transaction | 4 |
| รวม | 20 |

## การแก้ปัญหาและข้อจำกัด
- ModuleNotFoundError: ตรวจชื่อไฟล์และโฟลเดอร์ ไม่ตั้งชื่อไฟล์ sqlite3.py หรือ tkinter.py
- no such table: รัน database.py ก่อนทดลอง หรือใช้ main.py ซึ่งเตรียมตารางเอง
- UNIQUE: seed ไม่แก้ราคาเดิมโดยตั้งใจ; หากต้องการเปลี่ยนราคาให้พัฒนา UPDATE เพิ่ม
- ฐานข้อมูลเก่าจากตัวอย่างอื่นอาจมี schema ไม่ตรงกัน ให้ใช้โฟลเดอร์ใหม่ อย่าลบฐานข้อมูลที่มีงานจริง
- ตัวอย่างใช้ราคาพื้นฐานจำนวนเต็มบาทและส่วนลดง่าย ๆ; ระบบจริงควรใช้ Decimal ตลอดกระบวนการและกำหนดนโยบายปัดเศษชัดเจน
- เวลานี้สมมติว่าเครื่องมือพร้อมแล้ว ผู้สอนให้คัดลอก Starter Code ในขั้น 3 และ 6; การเขียนใหม่ทั้งหมดอาจเกินเวลา

**สรุป:** Class เก็บข้อมูลและพฤติกรรม Repository แปลงข้อมูลระหว่าง Object กับ SQLite ส่วน GUI รับ Event และแสดงผล ทั้งสามส่วนทำงานร่วมกันโดยมีหน้าที่ชัดเจน
