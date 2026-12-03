# WST-03 --- Working with Multiple Objects

## การทำงานร่วมกันของหลายวัตถุ: Smart Café v3.0

ระยะเวลา 60 นาที \| Python 3 / Tkinter / ttk \| ใบงานต่อเนื่องจาก WST-02

### 1. เป้าหมายการเรียนรู้

เมื่อจบใบงาน ผู้เรียนสามารถสร้างหลาย Object จาก Class เดียวกัน แยกข้อมูลสินค้าออกจากจำนวนที่สั่งซื้อ ใช้ List เก็บ Object อธิบาย Composition ผ่านโปรแกรมจริง และแสดงคำสั่งซื้อด้วย Treeview ได้

### 2. เตรียมเครื่องมือ

ใช้ VS Code และ Python บนเครื่องที่มี Desktop GUI ทดสอบด้วย `python -m tkinter` (Windows อาจใช้ `py` แทน `python`; macOS/Linux อาจใช้ `python3`) สร้างโฟลเดอร์ `worksheet03` เก็บงาน WST-02 ไว้โดยไม่เขียนทับ ทุกขั้นที่ระบุว่าเป็นไฟล์ใหม่ให้คัดลอกโค้ดทั้งบล็อกแล้วรันด้วย `python ชื่อไฟล์.py` ใน Terminal ปิดหน้าต่าง GUI ก่อนรันครั้งถัดไป ไม่ต้องติดตั้งไลบรารีผ่าน pip; Linux บางระบบต้องติดตั้งแพ็กเกจ Tkinter ของระบบก่อน

### 3. สถานการณ์

ร้านมีสินค้า 5 รายการ ต้องรองรับการกดเพิ่มสินค้าเดิมโดยรวมจำนวนในแถวเดียว แสดงชื่อ จำนวน ราคาต่อหน่วย ยอดต่อรายการ และยอดรวม สามารถล้างคำสั่งซื้อได้ ส่วนการลบแถวที่เลือกเป็นภารกิจท้ายใบงาน

## Step 1 --- ทำไมต้องแยก Product กับ OrderItem (5 นาที)

ผู้สอนเปิดโปรแกรม WST-02 ให้ดูว่า Product มี quantity ของตนเอง แล้วตั้งคำถามว่า หากลูกค้าสองคนสั่งกาแฟชนิดเดียวกันและใช้ Product ตัวเดียวกัน จะเกิดอะไรขึ้น? สร้าง `03_step1.py` เพื่อจำลองปัญหา

``` python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self._quantity = 0

    def add(self):
        self._quantity += 1

    @property
    def quantity(self):
        return self._quantity

coffee = Product("Americano", 45)
alice = coffee
bob = coffee
alice.add()
bob.add()
print(alice.quantity, bob.quantity)
print(alice is bob)
```

ผลที่คาดหวัง: `2 2` และ `True` ทั้งสองตัวแปรอ้างอิง Object เดียวกัน ไม่ได้สร้าง Object ใหม่ การสั่งของคนหนึ่งจึงเปลี่ยนสถานะที่อีกคนเห็นด้วย นี่ไม่ใช่ข้อผิดพลาดของ Python แต่เป็นข้อจำกัดของการออกแบบเมื่อใช้ Product ร่วมกันหลายคำสั่งซื้อ

**ทดลอง:** เพิ่ม `alice.add()` ก่อน print แล้วคาดการณ์ผล สรุปว่าข้อมูลใดควรเป็นของสินค้า และข้อมูลใดควรเป็นของคำสั่งซื้อ

## Step 2 --- สร้าง Product ที่มีหน้าที่ชัดเจน (5 นาที)

สร้าง `03_step2.py` โดย Product เก็บเฉพาะชื่อและราคา ไม่เก็บจำนวนที่สั่งซื้อ

``` python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def unit_price(self):
        return self.price

products = [Product("Americano", 45), Product("Cappuccino", 60),
            Product("Matcha Latte", 65)]
for product in products:
    print(product.name, product.unit_price())
```

ผล: Americano 45, Cappuccino 60, Matcha Latte 65 คนละบรรทัด `products` เป็น List ที่เก็บการอ้างอิง Object ไม่ใช่เพียงข้อความหรือราคา `unit_price()` เป็น Method ที่ให้ราคาต่อหน่วย และจะเป็นจุดขยายพฤติกรรมใน WST-04

**หลักการ Single Responsibility:** Product รับผิดชอบข้อมูลสินค้า ไม่รับผิดชอบจำนวนของลูกค้า ทดลองเพิ่ม Chocolate Cake ราคา 75 ใน List โดยไม่แก้ Class

## Step 3 --- สร้าง OrderItem (10 นาที)

สร้าง `03_step3.py` คัดลอกทั้งบล็อก โปรแกรมนี้แสดงว่าลูกค้าสองคนใช้ Product เดียวกันแต่มีจำนวนแยกกัน

``` python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def unit_price(self):
        return self.price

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

coffee = Product("Americano", 45)
alice_item = OrderItem(coffee)
bob_item = OrderItem(coffee)
alice_item.add()
print(alice_item.quantity, alice_item.total())
print(bob_item.quantity, bob_item.total())
print(alice_item.product is bob_item.product)
```

ผล: `2 90`, `1 45`, `True` ตามลำดับ

`self.product = product` เก็บการอ้างอิง Product ที่รับเข้ามา ไม่ได้คัดลอกสินค้า `self._quantity = 1` หมายถึงรายการใหม่เริ่มจากหนึ่งชิ้น `@property` เปิดให้อ่าน quantity โดยไม่ต้องเรียกวงเล็บ เครื่องหมาย `_` เป็นข้อตกลงว่าเป็นข้อมูลภายใน ไม่ใช่การป้องกันการเข้าถึงแบบเด็ดขาด `total()` ขอราคาจาก Product แล้วคูณจำนวน

**ทดลอง:** เพิ่ม bob_item.add() สองครั้ง ผลของ Alice ต้องยังเป็น 90 ส่วน Bob เป็น 135 อธิบายว่าเหตุใดการใช้ Product ร่วมกันจึงไม่ทำให้จำนวนร่วมกันอีกต่อไป

## Step 4 --- สร้าง Order และ Composition (10 นาที)

สร้าง `03_step4.py` คัดลอกทั้งหมด

``` python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def unit_price(self):
        return self.price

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

coffee = Product("Americano", 45)
tea = Product("Matcha Latte", 65)
order = Order()
order.add_product(coffee)
order.add_product(coffee)
order.add_product(tea)
for item in order.items:
    print(item.product.name, item.quantity, item.total())
print("Total:", order.total())
order.remove_item(0)
print("After removal:", order.total())
order.reset()
print("After reset:", order.total())
```

ผลที่คาดหวัง:

``` text
Americano 2 90
Matcha Latte 1 65
Total: 155
After removal: 65
After reset: 0
```

Order สร้าง List ของตนเองใน `__init__` จึงไม่ใช้รายการร่วมกับ Order อื่น `add_product()` ค้นหาสินค้าจาก Object identity (`is`) หากพบให้เพิ่มจำนวน หากไม่พบให้สร้าง OrderItem ใหม่ `return` หยุด Method เพื่อไม่ให้เพิ่มแถวซ้ำ วิธีนี้ใช้ได้เมื่อเมนูเก็บ Product ตัวเดิมไว้ตลอด; ระบบจริงอาจใช้รหัสสินค้าแทน identity `items` คืน tuple เพื่อไม่ให้ GUI เพิ่มหรือลบสมาชิกของ List โดยตรง แต่ Object ภายในยังเปลี่ยนแปลงได้ `remove_item()` ตรวจขอบเขตก่อนลบ `sum()` รวมยอด และคืน 0 เมื่อไม่มีรายการ

``` text
CafeApp --> Order
             | contains (0..many)
             v
          OrderItem --> Product
```

**Composition (has-a):** Order ประกอบด้วย OrderItem ที่สร้างและจัดการภายใน Order ส่วน OrderItem อ้างอิง Product ซึ่งมีอยู่ได้โดยอิสระ ความสัมพันธ์หลังนี้ไม่จำเป็นต้องเป็น Composition ทั้งหมด ไม่มีการสืบทอด Class ในขั้นนี้

**ทดลอง:** สร้าง `other = Order()` แล้วเพิ่ม coffee หนึ่งครั้ง ตรวจว่า other.total() เป็น 45 โดยไม่กระทบ order

## Step 5 --- สร้างตาราง GUI ด้วย Treeview (10 นาที)

สร้าง `03_step5.py` เพื่อทดลอง Widget ใหม่ก่อนนำไปเชื่อมกับ Model

``` python
import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Treeview Demo")
table = ttk.Treeview(root, columns=("name", "qty", "amount"), show="headings")
for key, title in [("name", "Item"), ("qty", "Qty"), ("amount", "Amount")]:
    table.heading(key, text=title)
    table.column(key, width=110)
table.pack(padx=10, pady=10)
table.insert("", "end", values=("Americano", 2, 90))
table.insert("", "end", values=("Matcha Latte", 1, 65))

def clear():
    for row in table.get_children():
        table.delete(row)

ttk.Button(root, text="Clear", command=clear).pack(pady=5)
root.mainloop()
```

ผล: หน้าต่างแสดงตาราง 3 คอลัมน์ 2 แถว กด Clear แล้วแถวหายไป `columns` กำหนดรหัสคอลัมน์ `show="headings"` ซ่อนคอลัมน์ต้นไม้ `heading()` ตั้งชื่อหัวตาราง `insert()` เพิ่มแถวระดับบนสุด `get_children()` คืนรหัสแถว `delete()` ลบแถวออกจาก Widget เท่านั้น ไม่ได้ลบข้อมูลจาก Model

**ทดลอง:** เพิ่มแถว Cake จำนวน 1 ยอด 75 ก่อน mainloop แล้วรันใหม่

## Step 6 --- ประกอบ Smart Café v3.0 (10 นาที)

สร้าง `03_cafe_composition.py` คัดลอกโค้ดทั้งหมดด้านล่าง ไฟล์นี้รันได้โดยไม่ต้อง import ไฟล์ขั้นก่อนหน้า เป็นการนำ Class ที่เรียนมาประกอบกัน ผู้สอนควรเตรียมบล็อกนี้ให้พร้อมคัดลอกเพื่อลดเวลา

``` python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def unit_price(self):
        return self.price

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

import tkinter as tk
from tkinter import ttk

class CafeApp:
    def __init__(self, root):
        self.root = root
        root.title("Smart Café v3.0")
        root.geometry("760x440")
        self.products = [Product("Americano", 45),
                         Product("Cappuccino", 60),
                         Product("Matcha Latte", 65),
                         Product("Chocolate Cake", 75),
                         Product("Croissant", 55)]
        self.order = Order()
        ttk.Label(root, text="SMART CAFÉ", font=("Arial", 24, "bold")).pack(pady=10)
        customer = ttk.Frame(root, padding=8)
        customer.pack(fill="x")
        ttk.Label(customer, text="Customer:").pack(side="left")
        self.customer_entry = ttk.Entry(customer)
        self.customer_entry.pack(side="left", padx=8)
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
        self.total_label = ttk.Label(panel, text="Total: 0 Baht", font=("Arial", 16, "bold"))
        self.total_label.pack(pady=8)
        ttk.Button(panel, text="Reset Order", command=self.reset_order).pack(side="right")
        self.status = ttk.Label(root, text="Ready to order", padding=8)
        self.status.pack(fill="x")

    def add_product(self, product):
        self.order.add_product(product)
        customer = self.customer_entry.get().strip() or "Guest"
        self.status.config(text=f"{customer}: added {product.name}")
        self.refresh()

    def refresh(self):
        for row in self.table.get_children():
            self.table.delete(row)
        for index, item in enumerate(self.order.items):
            self.table.insert("", "end", iid=str(index), values=(
                item.product.name, item.quantity,
                item.product.unit_price(), item.total()))
        self.total_label.config(text=f"Total: {self.order.total()} Baht")

    def reset_order(self):
        self.order.reset()
        self.refresh()
        self.status.config(text="Order reset")

if __name__ == "__main__":
    root = tk.Tk()
    app = CafeApp(root)
    root.mainloop()
```

รัน `python 03_cafe_composition.py` ผลที่คาดหวัง: ด้านซ้ายเป็นปุ่มสินค้า ด้านขวาเป็นตารางคำสั่งซื้อและยอดรวม มีช่องชื่อลูกค้าและปุ่ม Reset Order

### อ่านโค้ดตามลำดับการทำงาน

  ส่วน                หน้าที่
  ------------------ ----------------------------------
  Product            เก็บข้อมูลสินค้าและให้ราคาต่อหน่วย
  OrderItem          เก็บสินค้าและจำนวน คำนวณยอดต่อรายการ
  Order              จัดการรายการทั้งหมดและยอดรวม
  CafeApp            สร้าง Widget รับ Event และแสดงผล
  lambda p=product   จับ Product ของปุ่มแต่ละปุ่มไว้
  refresh()          สร้างแถวใหม่จากข้อมูล Order ปัจจุบัน
  iid=str(index)     กำหนดรหัสแถวให้ตรงกับตำแหน่งใน Order

เมื่อกด Americano: Button → CafeApp.add_product() → Order.add_product() → OrderItem.add() หรือสร้าง OrderItem ใหม่ → refresh() → Treeview และ Total เปลี่ยนแปลง GUI ไม่ต้องคำนวณยอดเอง จึงเรียกว่า Separation of Concerns สามารถทดสอบ Model ได้แม้ไม่เปิด GUI

## Step 7 --- ทดสอบและประยุกต์ (10 นาที)

### ภารกิจ A: เพิ่มปุ่มลบรายการที่เลือก

ใน `__init__` ของ CafeApp เพิ่มบรรทัดต่อไปนี้หลังปุ่ม Reset Order (รักษาการเยื้อง 8 ช่อง)

``` python
ttk.Button(panel, text="Remove Selected", command=self.remove_selected).pack(side="left")
```

เพิ่ม Method ต่อไปนี้ภายใน CafeApp ก่อน `reset_order()` โดยเยื้อง 4 ช่อง

``` python
def remove_selected(self):
        selected = self.table.selection()
        if not selected:
            self.status.config(text="Please select an item")
            return
        index = int(selected[0])
        self.order.remove_item(index)
        self.refresh()
        self.status.config(text="Item removed")
```

การลบต้องแก้ Order ก่อนแล้ว refresh ตาราง ไม่ใช่ลบแถวบน GUI อย่างเดียว รหัสแถวถูกสร้างใหม่ทุกครั้งที่ refresh จึงตรงกับตำแหน่งปัจจุบันของรายการ

### ภารกิจ B: เขียนด้วยตนเอง

เพิ่มสินค้าอีก 3 รายการใน self.products เช่น Mocha 70, Brownie 65, Lemon Tea 50 โดยไม่สร้างปุ่มด้วยตนเองทีละปุ่ม ทดลองว่าลูปสร้างปุ่มใหม่ได้อัตโนมัติ หากทำเสร็จเร็ว ให้จำกัดจำนวนต่อรายการไม่เกิน 20 โดยแก้ OrderItem.add() ไม่ใช่ GUI (เงื่อนไขจาก WST-02 ยังไม่ได้รวมในโค้ดหลักของใบงานนี้)

### ตารางทดสอบ

  การทดสอบตามลำดับ                      ผลที่คาดหวัง               ผลจริง
  ------------------------------------ ----------------------- -------
  เปิดโปรแกรม                           ตารางว่าง ยอด 0          
  กด Americano สองครั้ง                  1 แถว จำนวน 2 ยอด 90    
  กด Matcha Latte                      2 แถว ยอด 155           
  เลือก Americano แล้ว Remove Selected   เหลือ Matcha ยอด 65      
  กด Remove Selected โดยไม่เลือก         ข้อความเตือน ไม่เปลี่ยนยอด   
  Reset Order                          ตารางว่าง ยอด 0          
  กด Croissant                         1 แถว ยอด 55            

### คำถามสรุป

1.  เหตุใด quantity จึงอยู่ใน OrderItem ไม่ใช่ Product?
2.  หากแก้ราคาของ Product ที่ใช้ร่วมกัน จะส่งผลต่อยอดของ OrderItem ที่อ้างอิงอยู่หรือไม่ เพราะอะไร? (ระบบจริงควรเก็บราคาขณะสั่งซื้อเพื่อรักษาประวัติ)
3.  หากต้องการเปลี่ยนสูตรรวมยอด ควรแก้ Class ใด?
4.  ถ้าลบเฉพาะแถว Treeview โดยไม่แก้ Order จะเกิดอะไรเมื่อ refresh?

## 4. การส่งงานและประเมินผล

ส่ง `03_cafe_composition.py` ที่เพิ่มปุ่มลบและสินค้าแล้ว ภาพหน้าจอที่มีอย่างน้อยสองรายการ ตารางทดสอบ และคำตอบคำถามสรุป

  เกณฑ์                                                คะแนน
  ------------------------------------------------- -------
  GUI และตารางทำงาน                                       5
  Product, OrderItem, Order และ Composition ถูกต้อง         5
  ทดสอบและอธิบายผล                                         3
  เพิ่มปุ่มลบรายการ                                           3
  เพิ่มสินค้าใหม่และทดสอบ                                      4
  รวม                                                    20

## 5. ปัญหาที่พบบ่อย

  อาการ                       วิธีตรวจสอบ
  --------------------------- --------------------------------------
  IndentationError            Method ต้องอยู่ใน Class และเยื้องให้ถูกต้อง
  ทุกปุ่มเพิ่มสินค้าตัวสุดท้าย          ใช้ lambda p=product
  ตารางซ้ำ                     ล้างแถวเก่าก่อน insert ใน refresh
  ยอดไม่เปลี่ยนหลังลบ             ลบใน Order ก่อน refresh
  TclError: no display name   ใช้เครื่องที่มี Desktop GUI ไม่ใช่ Colab ปกติ

## 6. สรุปและเตรียม WST-04

เราเปลี่ยนจาก Product ที่เก็บจำนวนเองเป็น Product ที่เก็บข้อมูลสินค้า, OrderItem ที่เก็บจำนวน และ Order ที่ประกอบด้วยหลาย OrderItem โดย GUI มีหน้าที่รับเหตุการณ์และแสดงผลเท่านั้น ใน WST-04 จะเพิ่ม Beverage และ Food ที่มีวิธีคำนวณ unit_price() แตกต่างกัน รวมถึง Discount ผ่าน Inheritance และ Polymorphism โดยไม่ต้องเปลี่ยนสูตร OrderItem.total() ทั้งหมด

ข้อจำกัดของต้นแบบ: ใช้ราคาปัจจุบันจาก Product ไม่เก็บราคาประวัติ ไม่บันทึกข้อมูลลงไฟล์ และยังไม่ใช่ระบบ POS สำหรับใช้งานจริง
