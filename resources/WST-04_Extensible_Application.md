# WST-04 — Extending Application

## การขยายโปรแกรม GUI ด้วย Inheritance, Polymorphism และ Abstraction

**ระยะเวลา:** 60 นาที \| **เครื่องมือ:** Python 3, Tkinter, VS Code \| **กรณีศึกษา:** Smart Café v4.0

## 1. ผลลัพธ์การเรียนรู้

เมื่อจบใบงาน ผู้เรียนสามารถสร้าง Subclass ใช้ `super()` เปลี่ยนพฤติกรรมด้วย Method Overriding เรียก Method เดียวกันบน Object ต่างชนิด และสร้างระบบส่วนลดผ่าน Abstract Class พร้อมเชื่อมกับ GUI ได้

## 2. การเตรียมตัว

เปิดโฟลเดอร์ใหม่ `worksheet04` เก็บไฟล์ WST-03 ไว้เป็นต้นฉบับ ไม่ต้องติดตั้งไลบรารีเพิ่ม ตรวจสอบด้วย `python -m tkinter` (บนบางเครื่องใช้ `python3` หรือ `py`) หากไม่มี Tkinter ให้ผู้สอนเตรียมก่อนเริ่มเรียน ใช้ Terminal บนเครื่องที่รองรับ Desktop GUI ไม่ใช่ Colab

แต่ละ Step ที่ระบุให้สร้างไฟล์ใหม่เป็นโปรแกรมที่รันได้เอง คัดลอกทั้งบล็อก บันทึก แล้วรันตามคำสั่ง ผู้สอนสาธิตก่อนให้ผู้เรียนทดลอง ไม่ต้องพิมพ์โค้ดทั้งหมดด้วยมือ

## 3. สถานการณ์

ร้านต้องการขายเครื่องดื่มขนาด Regular และ Large (เพิ่ม 10 บาท) อาหารราคาเดิม ลูกค้าทั่วไปไม่ลดราคา สมาชิกลด 10% ต้องแสดงยอดก่อนลด ส่วนลด และยอดสุทธิ โดยยังใช้ Order และ OrderItem จากใบงานที่ 3

## Step 1 — พบปัญหาก่อนเรียนทฤษฎี (5 นาที)

สร้าง `04_step1.py` แล้วคัดลอกโค้ดนี้

``` python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def unit_price(self):
        return self.price

coffee = Product("Americano", 45)
cake = Product("Chocolate Cake", 75)
print(coffee.unit_price())
print(cake.unit_price())
```

รัน `python 04_step1.py` ผลคือ 45 และ 75 คนละบรรทัด หากเพิ่มขนาดเครื่องดื่ม เราอาจใส่เงื่อนไขใน Product แต่จะทำให้สินค้าทุกชนิดต้องรู้เรื่องขนาดทั้งที่อาหารไม่ต้องใช้

**ถามก่อนทำ:** ถ้าเพิ่มเครื่องดื่มชนิดใหม่อีก 10 ชนิด เราต้องเขียนสูตรราคาใหม่ทุกครั้งหรือไม่?

## Step 2 — สร้าง Subclass (10 นาที)

สร้าง `04_step2.py` คัดลอกทั้งหมด

``` python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def unit_price(self):
        return self.price

class Beverage(Product):
    def __init__(self, name, price, size="Regular"):
        super().__init__(name, price)
        self.size = size

class Food(Product):
    pass

coffee = Beverage("Americano", 45, "Large")
cake = Food("Chocolate Cake", 75)
print(coffee.name, coffee.size, coffee.unit_price())
print(cake.name, cake.unit_price())
```

รัน `python 04_step2.py` ผลคือ `Americano Large 45` และ `Chocolate Cake 75`

### ทฤษฎีจากโค้ด

- `class Beverage(Product)` หมายถึง Beverage สืบทอดจาก Product (is-a relationship)
- `super().__init__(name, price)` เรียก initializer ของ Class แม่เพื่อกำหนดชื่อและราคาให้ Object เดิม ไม่ได้สร้าง Product อีกตัว
- `self.size` เป็นข้อมูลเพิ่มเติมเฉพาะเครื่องดื่ม
- `pass` คือคำสั่งที่ไม่ทำอะไร Food จึงใช้พฤติกรรมเดิมจาก Product

ทดลองเพิ่ม `print(isinstance(coffee, Product))` ผลคือ `True` แต่ราคาขนาด Large ยังไม่เพิ่ม เพราะยังใช้ Method ของ Class แม่

## Step 3 — Method Overriding (5 นาที)

สร้าง `04_step3.py` ด้วยโค้ดฉบับเต็มต่อไปนี้

``` python
class Product:
    def __init__(self, name, price):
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

regular = Beverage("Americano", 45)
large = Beverage("Americano", 45, "Large")
cake = Food("Chocolate Cake", 75)
print(regular.unit_price())
print(large.unit_price())
print(cake.unit_price())
```

รัน `python 04_step3.py` ผลคือ 45, 55, 75 คนละบรรทัด

Method Overriding คือการกำหนด Method ชื่อเดิมใน Subclass เพื่อเปลี่ยนพฤติกรรม `super().unit_price()` คืนราคาพื้นฐาน แล้ว Beverage เพิ่มค่าขนาดตามเงื่อนไข Food ไม่ต้อง override เพราะใช้ราคาเดิมได้

**ทดลอง:** เปลี่ยนค่าขนาด Large จาก 10 เป็น 15 แล้วคาดการณ์ผลก่อนรัน (45, 60, 75) จากนั้นคืนค่า 10

## Step 4 — Polymorphism (5 นาที)

สร้าง `04_step4.py` คัดลอกโปรแกรมต่อไปนี้

``` python
class Product:
    def __init__(self, name, price):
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

products = [Beverage("Americano", 45, "Large"),
            Food("Chocolate Cake", 75)]
for product in products:
    print(product.name, product.unit_price())
print("Total:", sum(p.unit_price() for p in products))
```

รัน `python 04_step4.py` ผลคือ Americano 55, Chocolate Cake 75 และ Total: 130

Polymorphism หมายถึงการใช้คำสั่งเดียวกันกับ Object ที่มีพฤติกรรมต่างกัน ในที่นี้ Python เลือก Method ตามชนิดจริงของ Object ขณะรัน ไม่ต้องใช้ `if isinstance(...)` เพื่อคำนวณราคาใน OrderItem

จาก WST-03 คำสั่ง `self.product.unit_price() * self.quantity` จึงรองรับ Beverage และ Food ได้โดยไม่แก้สูตรเดิม นี่คือประโยชน์ของการออกแบบ Method ให้มีสัญญาการใช้งานร่วมกัน

## Step 5 — Abstraction และระบบส่วนลด (10 นาที)

สร้าง `04_step5.py` คัดลอกทั้งหมด

``` python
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

amount = 200
for policy in [RegularDiscount(), MemberDiscount()]:
    discount = policy.calculate(amount)
    print(type(policy).__name__, discount, amount - discount)
```

รัน `python 04_step5.py` ผลคือ `RegularDiscount 0 200` และ `MemberDiscount 20.0 180.0`

`ABC` คือ Abstract Base Class ส่วน `@abstractmethod` ระบุ Method ที่ Subclass แบบรูปธรรมต้อง implement ก่อนสร้าง Object ได้ `Discount` กำหนดว่าทุกนโยบายต้องมี `calculate(amount)` แต่ไม่กำหนดสูตรร่วมกัน ในตัวอย่างนี้ Method คืน **จำนวนเงินส่วนลด** ไม่ใช่ยอดสุทธิ

ทดลองเพิ่ม `policy = Discount()` แล้วรัน จะเกิด TypeError เพราะยังเป็น Abstract Class ให้ลบบรรทัดทดลองก่อนดำเนินการต่อ

**คำถาม:** หากเพิ่ม VIPDiscount เราต้องแก้ MemberDiscount หรือไม่? เพราะอะไร?

## Step 6 — Combobox และ Event (10 นาที)

สร้าง `04_step6.py` เพื่อทดลอง GUI ขนาดเล็กก่อนรวมระบบ

``` python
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

import tkinter as tk
from tkinter import ttk

class DiscountDemo:
    def __init__(self, root):
        self.amount = 200
        self.policies = {"Regular": RegularDiscount(),
                         "Member": MemberDiscount()}
        ttk.Label(root, text="Subtotal: 200 Baht").pack(pady=10)
        self.combo = ttk.Combobox(root, values=list(self.policies),
                                  state="readonly")
        self.combo.set("Regular")
        self.combo.pack(pady=5)
        self.result = ttk.Label(root)
        self.result.pack(pady=10)
        self.combo.bind("<<ComboboxSelected>>", self.refresh)
        self.refresh()

    def refresh(self, event=None):
        policy = self.policies[self.combo.get()]
        discount = policy.calculate(self.amount)
        self.result.config(text=f"Discount: {discount:.2f} | Total: {self.amount-discount:.2f}")

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Discount Demo")
    root.geometry("420x180")
    app = DiscountDemo(root)
    root.mainloop()
```

รัน `python 04_step6.py` เลือก Regular จะเห็นยอด 200.00 เลือก Member จะเห็นยอด 180.00

`values` กำหนดตัวเลือก `readonly` ป้องกันการพิมพ์ค่าที่ไม่มีใน Dictionary `bind()` เชื่อมเหตุการณ์กับ Method ซึ่งรับ event ได้ ส่วน `event=None` ทำให้เรียก refresh โดยตรงได้ด้วย การใช้ Dictionary เก็บ Object ส่วนลดทำให้ GUI ไม่ต้องรู้สูตรของแต่ละประเภท

## Step 7 — ประกอบ Smart Café v4.0 (5 นาที)

สร้าง `04_cafe_extensible.py` คัดลอกบล็อกต่อไปนี้ทั้งหมด ผู้สอนควรเตรียมให้พร้อมคัดลอก เพราะขั้นนี้เน้นอ่านและเชื่อมโยง ไม่ใช่พิมพ์ใหม่ทุกบรรทัด

``` python
class Product:
    def __init__(self, name, price):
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

import tkinter as tk
from tkinter import ttk

class CafeApp:
    def __init__(self, root):
        self.root = root
        root.title("Smart Café v4.0")
        root.geometry("900x540")
        self.products = [
            Beverage("Americano (Regular)", 45),
            Beverage("Americano (Large)", 45, "Large"),
            Beverage("Cappuccino (Regular)", 60),
            Beverage("Matcha Latte (Large)", 65, "Large"),
            Food("Chocolate Cake", 75),
            Food("Croissant", 55),
        ]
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
        discount = policy.calculate(subtotal)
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

if __name__ == "__main__":
    root = tk.Tk()
    app = CafeApp(root)
    root.mainloop()
```

รัน `python 04_cafe_extensible.py`

### อ่านโปรแกรมเป็นส่วน ๆ

| Class                            | หน้าที่                           |
|----------------------------------|--------------------------------|
| Product                          | เก็บชื่อและราคาพื้นฐาน              |
| Beverage                         | เพิ่มขนาดและ override ราคาต่อหน่วย |
| Food                             | ใช้ราคาพื้นฐานจาก Product         |
| OrderItem                        | เก็บ Product และจำนวนของรายการ  |
| Order                            | รวมรายการและยอดก่อนส่วนลด        |
| Discount                         | กำหนดสัญญาการคำนวณส่วนลด         |
| RegularDiscount / MemberDiscount | กำหนดสูตรส่วนลด                  |
| CafeApp                          | รับ Event และแสดงข้อมูล           |

เมื่อกดสินค้า GUI ส่ง Object ให้ Order จากนั้น OrderItem เรียก unit_price() ตามชนิดจริงของสินค้า เมื่อเลือกประเภทลูกค้า refresh() เรียก calculate() ของนโยบายที่เลือก แล้วแสดงยอดสุทธิ

รายการ Regular และ Large ถูกสร้างเป็น Product Object คนละตัวตั้งแต่ต้น จึงแยกแถวใน Order ได้และไม่เปลี่ยนขนาดของรายการเดิมโดยไม่ตั้งใจ ในใบงานนี้ใช้ปุ่มแยกตามขนาดแทนการเพิ่ม Combobox ขนาดเพื่อลดความซับซ้อน

## Step 8 — ทดสอบและประยุกต์ (10 นาที)

| กรณีทดสอบ                  | ผลที่คาดหวัง                     |
|---------------------------|-------------------------------|
| เปิดโปรแกรม                | ยอดทุกช่อง 0.00                 |
| Americano Regular 1 แก้ว   | 45.00                         |
| เพิ่ม Americano Large 2 แก้ว | แยกแถว ยอดรวม 155.00          |
| เพิ่ม Cake 1 ชิ้น             | ยอดรวม 230.00                 |
| เลือก Member               | ส่วนลด 23.00 ยอดสุทธิ 207.00     |
| ลบ Cake                   | ยอดก่อนลด 155.00 ยอดสุทธิ 139.50 |
| Reset Order               | ทุกยอดเป็น 0.00                 |

### ภารกิจ A — เติมโค้ด VIPDiscount

เพิ่ม Class ต่อไปนี้ก่อน CafeApp เติมช่องว่างด้วยตนเอง

``` python
class VIPDiscount(Discount):
    def calculate(self, amount):
        return __________
```

VIP ลด 20% จากนั้นเพิ่มคู่ key/value `"VIP": VIPDiscount(),` ใน `self.discounts` ภายใน initializer ของ CafeApp แล้วรันใหม่ ทดสอบยอด 230 บาท ต้องเหลือ 184 บาท โดยไม่แก้ refresh()

### ภารกิจ B — ขยายประเภทสินค้า (โจทย์เสริม)

สร้าง Bakery สืบทอด Product ให้มีค่าบรรจุภัณฑ์ 5 บาทต่อชิ้น เพิ่ม Object ใน self.products ทดสอบสินค้าราคาพื้นฐาน 50 บาท จำนวน 2 ชิ้น ต้องได้ 110 บาทก่อนลด ไม่แก้ OrderItem หรือ Order

### คำถามสรุป

1.  เพราะเหตุใด Food จึงไม่ต้องเขียน initializer ใหม่?
2.  `super()` ช่วยลดการเขียนโค้ดซ้ำอย่างไร?
3.  Method ใดแสดง Polymorphism ใน OrderItem?
4.  เหตุใดจึงเพิ่ม VIP ได้โดยไม่เปลี่ยนสูตรใน GUI?

## 4. การส่งงานและประเมินผล

ส่ง `04_cafe_extensible.py` ที่เพิ่ม VIP แล้ว พร้อมภาพหน้าจอแสดงยอดสุทธิและคำตอบคำถามสรุป

| เกณฑ์                                                  | คะแนน |
|-------------------------------------------------------|------:|
| โปรแกรมทำงานตามขั้นตอน                                  |     5 |
| Inheritance, Overriding, Polymorphism และ Abstraction |     5 |
| ทดลองและอธิบายผล                                       |     3 |
| เติมโค้ดและเชื่อม VIP                                     |     3 |
| ทดสอบและอธิบายการขยายระบบด้วยตนเอง                      |     4 |
| รวม                                                   |    20 |

## 5. ข้อผิดพลาดที่พบบ่อย

- TypeError เมื่อสร้าง Discount โดยตรง: ต้องสร้าง Subclass ที่ implement calculate
- AttributeError เมื่อใช้ self.price: ตรวจการเรียก super().\_\_init\_\_
- TypeError ใน callback: Method ที่ bind ต้องรับ event
- KeyError เมื่อเลือกประเภทลูกค้า: ตรวจชื่อใน Dictionary และค่า Combobox
- IndentationError: ใช้การเยื้อง 4 ช่องต่อระดับ

## 6. สรุปและเตรียมใบงานถัดไป

Inheritance ช่วยนำโครงสร้างเดิมมาใช้ Polymorphism ช่วยให้เรียก Method เดียวกันบน Object หลายชนิด Abstraction ช่วยกำหนดสัญญาการใช้งานโดยแยกรายละเอียดการทำงาน เก็บไฟล์ฉบับสุดท้ายไว้สำหรับ WST-05 ซึ่งจะเพิ่ม Checkout การบันทึก JSON และแยกไฟล์ตามความรับผิดชอบ โปรแกรมนี้เป็นระบบจำลองการเรียนรู้ ไม่ใช่ระบบชำระเงินจริง และใช้ float สำหรับตัวอย่างส่วนลด; ระบบการเงินจริงควรใช้ Decimal และกำหนดกฎการปัดเศษ
