# Object-Oriented Programming with Python

## หลักการเขียนโปรแกรมเชิงวัตถุ การพัฒนา GUI และการจัดเก็บข้อมูล

เอกสารทฤษฎีประกอบหลักสูตร Python OOP through GUI Development \| กรณีศึกษา Smart Café v1.0–v5.0

เอกสารนี้สังเคราะห์จากใบงาน WST-01 ถึง WST-05 สำหรับผู้เรียนที่มีพื้นฐานตัวแปร ฟังก์ชัน เงื่อนไข และลูปแล้ว เน้นความสัมพันธ์ระหว่างแนวคิดกับโปรแกรมจริง ไม่ใช่คู่มือปฏิบัติทีละขั้น ตัวอย่างโค้ดบางส่วนเป็นส่วนย่อยของโปรแกรมเพื่ออธิบายแนวคิด โดยใช้ชื่อ Class และ Method ตามใบงาน

## 1. แนวคิดการเขียนโปรแกรมเชิงวัตถุ (OOP)

Object-Oriented Programming เป็นแนวทางจัดโครงสร้างโปรแกรมโดยให้วัตถุเป็นหน่วยที่รวมข้อมูลและพฤติกรรมที่เกี่ยวข้องกัน ในระบบร้านกาแฟ สินค้ามีชื่อและราคา รายการสั่งซื้อมีจำนวน และคำสั่งซื้อประกอบด้วยหลายรายการ การแบ่งหน้าที่เช่นนี้ทำให้ไม่จำเป็นต้องรวมข้อมูลและการประมวลผลทั้งหมดไว้ในส่วน GUI

Class เป็นโครงสร้างที่กำหนดข้อมูลและพฤติกรรมร่วม ส่วน Object หรือ Instance เป็นวัตถุที่สร้างจาก Class แต่ละ Instance สามารถมีสถานะของตนเอง การสร้าง Instance เรียกว่า Instantiation

``` python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def description(self):
        return f"{self.name}: {self.price} Baht"

coffee = Product("Americano", 45)
tea = Product("Matcha Latte", 65)
coffee.price = 50
print(coffee.description())  # Americano: 50 Baht
print(tea.description())     # Matcha Latte: 65 Baht
```

- `Product` คือ Class; `coffee` และ `tea` อ้างอิงคนละ Object
- `name` และ `price` คือ Instance Attribute
- `description()` คือ Instance Method
- `__init__()` กำหนดค่าเริ่มต้นหลังสร้าง Object ในบทเรียนเบื้องต้นมักเรียกว่า constructor
- `self` อ้างอิง Instance ที่กำลังทำงาน ไม่ใช่คำสงวนของ Python แต่เป็นชื่อที่ใช้ตามธรรมเนียม

เมื่อเรียก `coffee.description()` Python ส่ง coffee เป็น self โดยอัตโนมัติ การเปลี่ยนราคาของ coffee จึงไม่เปลี่ยนราคาของ tea ในตัวอย่างนี้

## 2. Attribute, Method และ Object State

State คือค่าข้อมูลของ Object ณ ขณะหนึ่ง Method อาจอ่านสถานะ คำนวณผล หรือเปลี่ยนสถานะ เช่น add() เพิ่มจำนวน remove() ลดจำนวน และ total() คำนวณยอดโดยไม่เปลี่ยนจำนวน การเก็บข้อมูลใน Instance Attribute ทำให้ข้อมูลยังอยู่ระหว่างการเรียก Method หลายครั้ง

ใน WST-02 Product เก็บจำนวนเพื่อสาธิต State สำหรับคำสั่งซื้อเดียว ต่อมา WST-03 ย้ายจำนวนไปอยู่ใน OrderItem เพื่อรองรับการใช้สินค้าเดียวกันในหลายคำสั่งซื้อ จึงเป็นการปรับแบบจำลองตามความต้องการ ไม่ใช่การเปลี่ยนความหมายของ OOP

## 3. Encapsulation — การห่อหุ้มข้อมูลและควบคุมสถานะ

Encapsulation รวมข้อมูลและพฤติกรรมที่เกี่ยวข้อง พร้อมกำหนดช่องทางเปลี่ยนข้อมูลที่รักษากฎของระบบ เช่น จำนวนต้องไม่ติดลบและไม่เกิน 20 ชิ้นตามภารกิจท้าย WST-02

``` python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self._quantity = 0

    @property
    def quantity(self):
        return self._quantity

    def add(self):
        if self._quantity < 20:
            self._quantity += 1

    def remove(self):
        if self._quantity > 0:
            self._quantity -= 1

    def reset(self):
        self._quantity = 0

    def total(self):
        return self.price * self.quantity
```

เครื่องหมาย `_` สื่อว่า Attribute ใช้ภายใน Class ตามธรรมเนียม Python ไม่ได้ป้องกันการเข้าถึงอย่างเด็ดขาด ส่วน `@property` เปิดให้อ่าน quantity โดยไม่ต้องเรียกวงเล็บ และเมื่อไม่มี setter จะกำหนด `product.quantity = -5` ไม่ได้ (เกิด AttributeError) ผู้ใช้ Class ควรเรียก Method ที่กำหนดไว้แทนการแก้ `_quantity` โดยตรง

การตรวจเงื่อนไขใน Model แทน Button Callback ทำให้กฎเดียวกันใช้ได้แม้เรียกจากโปรแกรมส่วนอื่น GUI จึงไม่ต้องรับผิดชอบกฎธุรกิจทั้งหมด

## 4. Object Reference และการทำงานร่วมกันของหลาย Object

การกำหนด `bob = alice` ไม่ได้สร้าง Object ใหม่ แต่ทำให้ตัวแปรทั้งสองอ้างอิง Object เดียวกัน การตรวจ `alice is bob` จึงได้ True หากแก้สถานะผ่านตัวแปรหนึ่ง อีกตัวแปรจะเห็นสถานะเดียวกัน

ปัญหาใน WST-02 คือหากลูกค้าสองคนใช้ Product เดียวกัน จำนวนที่เก็บใน Product จะเป็นจำนวนร่วมกัน WST-03 จึงแยก Product ซึ่งเก็บข้อมูลสินค้า ออกจาก OrderItem ซึ่งเก็บจำนวนของแต่ละรายการ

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
print(alice_item.total(), bob_item.total())  # 90 45
print(alice_item.product is bob_item.product)  # True
```

ทั้งสอง OrderItem อ้างอิง Product เดียวกัน แต่จำนวนแยกกัน หากแก้ราคาของ Product ยอดของทั้งสองรายการจะเปลี่ยนตามราคาปัจจุบัน ข้อจำกัดนี้ได้รับการแก้ในส่วนการเก็บประวัติการขายของ WST-05 ด้วยการบันทึกราคาขณะขาย

## 5. Composition — ความสัมพันธ์แบบ has-a

Order ประกอบด้วย OrderItem หลายตัว โดยสร้างและจัดการรายการภายใน Order ส่วน OrderItem อ้างอิง Product ซึ่งมีอยู่ได้โดยอิสระ จึงไม่ควรเรียกทุกความสัมพันธ์ว่า Composition

``` python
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
```

List ถูกสร้างใน initializer ของแต่ละ Order จึงไม่ใช้รายการร่วมกัน การคืน tuple ป้องกันการเพิ่มหรือลบสมาชิกของ List โดยตรงผ่าน property แต่ Object ภายในยังเปลี่ยนแปลงได้ การใช้ `is` รวมรายการสินค้าเดิมเหมาะกับเมนูที่เก็บ Product Object เดิมไว้ตลอด ระบบจริงอาจใช้รหัสสินค้าแทน

``` text
CafeApp --> Order
             | composition (0..many)
             v
          OrderItem --> Product
```

ยอดต่อรายการ = ราคาต่อหน่วย × จำนวน และยอดก่อนส่วนลด = ผลรวมยอดทุกรายการ ตัวอย่าง Americano 45 บาท จำนวน 2 และ Matcha Latte 65 บาท จำนวน 1 ได้ยอดรวม 155 บาท เมื่อลบ Americano จะเหลือ 65 บาท

## 6. Inheritance — การสืบทอด

Inheritance เป็นความสัมพันธ์แบบ is-a โดย Subclass ใช้ข้อมูลและพฤติกรรมจาก Class แม่ Beverage และ Food เป็น Product จึงใช้ชื่อและราคาพื้นฐานร่วมกันได้ Beverage เพิ่มข้อมูล size ส่วน Food ใช้พฤติกรรมเดิม

``` python
class Beverage(Product):
    def __init__(self, name, price, size="Regular"):
        super().__init__(name, price)
        self.size = size

    def unit_price(self):
        extra = 10 if self.size == "Large" else 0
        return super().unit_price() + extra

class Food(Product):
    pass
```

ตัวอย่างนี้ต่อจาก Product ในหัวข้อ 4 `super().__init__()` เรียก initializer ของ Class แม่บน Object เดิม ไม่ได้สร้าง Product อีกตัว Food ไม่จำเป็นต้องเขียน initializer ใหม่ เพราะใช้ของ Class แม่ได้ `pass` เป็นคำสั่งที่ไม่ทำอะไร

## 7. Method Overriding และ Polymorphism

Method Overriding คือการกำหนด Method ชื่อเดิมใน Subclass เพื่อเปลี่ยนพฤติกรรม Beverage override unit_price() เพื่อเพิ่มราคา 10 บาทสำหรับ Large ส่วน Food ใช้ราคาเดิมจาก Product

Polymorphism คือการเรียก Method ผ่านรูปแบบเดียวกันกับ Object ต่างชนิด โดย Python เลือกพฤติกรรมตามชนิดจริงขณะรัน

``` python
products = [Beverage("Americano", 45, "Large"),
            Food("Chocolate Cake", 75)]
for product in products:
    print(product.name, product.unit_price())
print(sum(p.unit_price() for p in products))  # 130
```

OrderItem.total() ยังคงใช้ `self.product.unit_price() * self.quantity` โดยไม่ต้องตรวจชนิดด้วย isinstance เพื่อคำนวณราคา หากเพิ่ม Bakery ที่ override unit_price() ให้บวกค่าบรรจุภัณฑ์ 5 บาท ก็ไม่ต้องแก้ OrderItem หรือ Order ตามโจทย์เสริม WST-04

## 8. Abstraction — การกำหนดสัญญาการใช้งาน

Abstraction ใน WST-04 ใช้ Abstract Base Class กำหนดว่าทุกนโยบายส่วนลดต้องมี calculate(amount) แต่ไม่กำหนดสูตรร่วมกัน Method นี้คืนจำนวนเงินส่วนลด ไม่ใช่ยอดสุทธิ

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

class VIPDiscount(Discount):
    def calculate(self, amount):
        return amount * 0.20

policies = {"Regular": RegularDiscount(),
            "Member": MemberDiscount(),
            "VIP": VIPDiscount()}
subtotal = 230
policy = policies["VIP"]
discount = policy.calculate(subtotal)
print(subtotal - discount)  # 184.0
```

ไม่สามารถสร้าง Discount() โดยตรงได้ เพราะยังมี abstract method ที่ไม่ได้ implement การเพิ่ม VIP ทำได้โดยเพิ่ม Subclass และ Object ใน Dictionary โดยไม่แก้สูตรใน GUI นี่เป็นการใช้ Abstraction, Inheritance และ Polymorphism ร่วมกัน

## 9. การแบ่งความรับผิดชอบในการออกแบบโปรแกรม

Single Responsibility ในกรณีศึกษานี้หมายถึงการให้ Class มีหน้าที่ชัดเจน ส่วน Separation of Concerns แยกการจัดการข้อมูล การคำนวณ การแสดงผล และการจัดเก็บข้อมูลออกจากกัน

| Class                     | ความรับผิดชอบ                       |
|---------------------------|-----------------------------------|
| Product / Beverage / Food | ข้อมูลสินค้าและราคาต่อหน่วย             |
| OrderItem                 | จำนวนและยอดต่อรายการ               |
| Order                     | จัดการรายการและยอดก่อนลด            |
| Discount และ Subclass     | นโยบายส่วนลด                       |
| CafeApp                   | รับ Event และแสดงผล                |
| Database                  | เปิด connection และสร้างตาราง       |
| ProductRepository         | บันทึกและสร้าง Product กลับจากแถวข้อมูล |
| OrderRepository           | บันทึกคำสั่งซื้อและอ่านประวัติ             |

การแบ่งหน้าที่ช่วยให้ทดสอบ Model ได้โดยไม่เปิด GUI และไม่ต้องเขียนสูตรซ้ำในหลาย Callback ไม่ได้หมายความว่าทุก Class ต้องมี Method เพียงตัวเดียว

## 10. GUI และ Event-driven Programming

Tkinter ใช้ Object แทนหน้าต่างและ Widget `tk.Tk()` สร้างหน้าต่างหลัก `mainloop()` รอเหตุการณ์จากผู้ใช้ Label แสดงข้อความ Entry รับข้อความ Button รับการคลิก Frame จัดกลุ่ม Widget และ Treeview แสดงตารางข้อมูล ส่วน ttk.Combobox ใช้เลือกประเภทลูกค้า

| คำสั่ง                        | ความหมาย                   |
|-----------------------------|----------------------------|
| title(), geometry()         | กำหนดชื่อและขนาดหน้าต่าง       |
| pack()                      | จัดวาง Widget ตามพื้นที่        |
| grid(row=…, column=…)       | จัดวางตามแถวและคอลัมน์        |
| config() / cget()           | เปลี่ยน / อ่านค่าตัวเลือก Widget |
| Entry.get(), delete()       | อ่านและล้างข้อความ            |
| Treeview.insert(), delete() | เพิ่มและลบแถวแสดงผล          |
| bind()                      | เชื่อมเหตุการณ์กับ Method       |

ไม่ควรใช้ pack และ grid กับ Widget ที่มี parent เดียวกัน แต่สามารถใช้ pack จัด Frame ใน root และ grid จัด Widget ภายใน Frame ได้ Widget ที่ใช้ข้าม Method ควรเก็บเป็น Instance Attribute เช่น self.customer_entry ส่วน Widget ที่ใช้เฉพาะตอนสร้างอาจเป็นตัวแปรท้องถิ่น

Callback คือฟังก์ชันหรือ Method ที่ถูกเรียกเมื่อเกิดเหตุการณ์ `command=self.reset_order` ส่ง Method ให้ปุ่มเรียกภายหลัง ต่างจาก `command=self.reset_order()` ที่เรียกทันที การสร้างปุ่มในลูปใช้ `lambda p=product: self.add_product(p)` เพื่อจับ Object ของแถวนั้นไว้

``` text
Button click -> CafeApp.add_product() -> Order.add_product()
             -> OrderItem.add() หรือสร้าง OrderItem ใหม่
             -> CafeApp.refresh() -> Treeview และ Total
```

GUI ควรอ่านสถานะจาก Model แล้วแสดงผลใหม่ผ่าน refresh() หากลบเฉพาะแถว Treeview โดยไม่ลบ OrderItem ข้อมูลจะกลับมาเมื่อ refresh() การเลือกประเภทลูกค้าผ่าน Combobox ใช้ `bind("<<ComboboxSelected>>", self.refresh)` โดย refresh(self, event=None) รองรับทั้งการเรียกโดย Event และการเรียกโดยตรง

## 11. Object Persistence และ SQLite

Object ใน RAM หายไปเมื่อปิดโปรแกรม SQLite เก็บข้อมูลในไฟล์ที่เปิดใหม่ได้ การจัดเก็บในใบงานเป็นการแปลง Attribute เป็นข้อมูลเชิงสัมพันธ์ ไม่ใช่การบันทึก Method หรือ Class ทั้งตัว เมื่ออ่านข้อมูลกลับต้องสร้าง Instance ที่เหมาะสมอีกครั้ง

| OOP             | SQLite                             |
|-----------------|------------------------------------|
| Product         | products                           |
| Order           | orders                             |
| OrderItem       | order_items                        |
| Attribute       | column                             |
| Object identity | primary key (รหัสสำหรับเชื่อมข้อมูลถาวร) |
| Relationship    | foreign key                        |

Product.id เชื่อมกับ products.id และถูกอ้างอิงจาก order_items.product_id รหัสฐานข้อมูลไม่ใช่ Python object identity แบบ `is` แต่เป็นตัวระบุข้อมูลที่ใช้ข้ามการเปิดโปรแกรม

``` text
products (1) ----- (N) order_items (N) ----- (1) orders
```

| ตาราง       | คอลัมน์หลัก                                                           |
|-------------|--------------------------------------------------------------------|
| products    | id, name, price, kind, size                                        |
| orders      | id, customer, customer_type, subtotal, discount, total, created_at |
| order_items | id, order_id, product_id, product_name, quantity, unit_price       |

Primary Key ระบุแถว Foreign Key เชื่อมตาราง ต้องเปิด `PRAGMA foreign_keys = ON` ทุก connection ชื่อสินค้า UNIQUE ช่วยป้องกันข้อมูลเมนูซ้ำ CHECK ช่วยกำหนดข้อจำกัด เช่น จำนวนมากกว่าศูนย์และราคาไม่ติดลบ ราคาที่เก็บเป็นจำนวนเต็มหน่วยสตางค์ เช่น 45 บาท = 4500 เพื่อหลีกเลี่ยงการใช้ REAL ในฐานข้อมูล

## 12. Repository Pattern และ Object Mapping

Repository แยก SQL ออกจาก GUI โดย ProductRepository.save() รับ Object ตรวจชนิด เก็บราคาพื้นฐานและชนิดสินค้า ส่วน find_all() อ่านแถวและสร้าง Beverage, Food หรือ Product กลับมา นี่คือการ mapping ด้วยตนเองโดยไม่ใช้ ORM ภายนอก

ตัวอย่างส่วนหนึ่งของการสร้าง Object กลับจากแถวข้อมูล (ใช้ Class จาก WST-05 ที่เพิ่ม id):

``` python
if kind == "beverage":
    p = Beverage(name, price / 100, size)
elif kind == "food":
    p = Food(name, price / 100)
else:
    p = Product(name, price / 100)
p.id = pid
```

ต้องเก็บราคาพื้นฐานของ Americano Large เป็น 45 บาท ไม่ใช่ 55 บาท เพราะ unit_price() จะบวก 10 บาทอีกครั้ง ส่วน order_items เก็บราคาขณะขายและชื่อสินค้าเพื่อรักษาประวัติ

SQL ใช้ placeholder `?` แยกข้อมูลจากคำสั่ง เช่น `conn.execute("SELECT id FROM products WHERE name = ?", (product.name,))` การใช้ ON CONFLICT(name) DO NOTHING ใน seed ทำให้เพิ่มเฉพาะสินค้าที่ยังไม่มี ไม่ใช่การแก้ไขราคาเดิม

Dependency Injection ในใบงานคือ CafeApp รับ OrderRepository ผ่าน constructor แทนการสร้าง SQL ใน Callback โดยตรง ทำให้ GUI เรียก save() และ history() ผ่านช่องทางที่กำหนด

## 13. Transaction และการจัดการข้อผิดพลาด

คำสั่งซื้อหนึ่งชุดประกอบด้วยแถว orders และหลายแถว order_items จึงต้องบันทึกภายใน Transaction เดียวกัน เพื่อไม่ให้เหลือหัวคำสั่งซื้อที่ไม่มีรายละเอียดเมื่อ INSERT รายการล้มเหลว

ลำดับการบันทึกตาม WST-05:

1.  ตรวจว่า Order ไม่ว่าง
2.  คำนวณยอดก่อนลดและส่วนลดในหน่วยสตางค์
3.  INSERT orders และรับ cursor.lastrowid
4.  INSERT order_items ทุกแถวโดยใช้ order_id เดียวกัน
5.  Commit เมื่อสำเร็จ หรือ Rollback เมื่อเกิดข้อผิดพลาด
6.  GUI ล้าง Order หลังบันทึกสำเร็จเท่านั้น หากผิดพลาดให้แจ้งเตือนและคงรายการไว้

`with closing(self.db.connect()) as conn, conn:` ใช้ closing ปิด connection และ context manager ของ connection จัดการ commit/rollback สำหรับการบันทึกตามตัวอย่าง GUI จับ sqlite3.Error และ ValueError เพื่อแจ้งข้อผิดพลาด ไม่แสดงข้อความสำเร็จหากบันทึกไม่ได้

ตัวอย่าง Large 2 แก้ว (55 บาทต่อแก้ว) และ Cake 75 บาท ได้ยอดก่อนลด 185 บาท Member ลด 18.50 เหลือ 166.50 บาท ส่วน VIP ลด 37 เหลือ 148 บาท History อ่านข้อมูลจาก SQLite จึงยังคงอยู่เมื่อเปิดโปรแกรมใหม่ โดยเวลาในใบงานเป็น UTC

## 14. การทดสอบและพัฒนาระบบแบบต่อเนื่อง

| ใบงาน  | แนวคิดหลัก                                           | ผลลัพธ์                      |
|--------|----------------------------------------------------|----------------------------|
| WST-01 | Class, Object, self, Widget                        | แสดงและเลือกสินค้า            |
| WST-02 | State, Encapsulation, Property, Callback           | เพิ่มลดจำนวนและรวมยอด        |
| WST-03 | Reference, Composition, Separation of Concerns     | แยก OrderItem และแสดงตาราง |
| WST-04 | Inheritance, Overriding, Polymorphism, Abstraction | ขนาดเครื่องดื่มและส่วนลด        |
| WST-05 | Persistence, Repository, Transaction               | Checkout และประวัติ SQLite   |

การทดสอบควรแยก Model ออกจาก GUI เช่น ตรวจจำนวนไม่ติดลบ ตรวจยอดรวม ตรวจว่า Order สองชุดไม่ใช้จำนวนร่วมกัน ตรวจส่วนลด และตรวจว่าการบันทึกผิดพลาดไม่เหลือข้อมูลบางส่วน จากนั้นจึงทดสอบการคลิกและการแสดงผลจริง

ข้อจำกัดตามใบงาน: โปรแกรมเป็นต้นแบบเพื่อการเรียนรู้ ไม่ใช่ระบบชำระเงินจริง WST-04 ใช้ float สำหรับส่วนลด ส่วน WST-05 เก็บเงินเป็นสตางค์และแปลงด้วย Decimal เมื่อบันทึก แต่ระบบจริงควรใช้ Decimal ตลอดกระบวนการและกำหนดนโยบายปัดเศษชัดเจน การเพิ่ม Bakery ใน WST-04 เป็นโจทย์เสริม ไม่ได้รวมการ mapping Bakery ใน schema ของ WST-05 และการบันทึกสินค้าใน WST-05 ยังไม่ใช่ CRUD เต็มรูปแบบ

## 15. สรุปแนวคิดสำคัญ

OOP ไม่ใช่เพียงการนำโค้ดมาครอบด้วย class แต่เป็นการกำหนดหน้าที่และความสัมพันธ์ของ Object ให้เหมาะกับปัญหา Encapsulation ควบคุมสถานะ Inheritance นำโครงสร้างเดิมมาใช้ Polymorphism รองรับพฤติกรรมที่แตกต่างผ่าน Method ร่วม และ Abstraction กำหนดสัญญาการใช้งาน Composition ช่วยประกอบระบบจากหลาย Object ส่วน Repository และ Transaction ช่วยเชื่อมระบบกับฐานข้อมูลอย่างเป็นระเบียบ

## แหล่งเนื้อหาต้นฉบับ

- [WST-01_GUI_Fundamentals](resources/WST-01_GUI_Fundamentals.md)
- [WST-02_Interactive_Objects](resources/WST-02_Interactive_Objects.md)
- [WST-03_Object_Composition](resources/WST-03_Object_Composition.md)
- [WST-04_Extensible_Application](resources/WST-04_Extensible_Application.md)
- [WST-05_SQLite_Application](resources/WST-05_SQLite_Application.md)
- [งาน WST-06](https://docs.google.com/forms/d/e/1FAIpQLScunmTRbnKJAb3_AamMEYGYkDB80GPuGA0ZZYigVaFE3mTOJw/viewform?usp=publish-editor)
- [ใบงานโปรเจค](resources/project.md)
  
