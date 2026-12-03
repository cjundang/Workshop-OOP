# WST-02 — Interactive Objects
## การสร้าง GUI แบบโต้ตอบและการจัดการสถานะของวัตถุ

**หลักสูตร:** Python OOP through GUI Development | **เวลา:** 60 นาที | **กรณีศึกษา:** Smart Café v2.0

ชื่อ–นามสกุล: ........................................ ชั้น: ........ วันที่: ........

## 1. จุดประสงค์การเรียนรู้

เมื่อจบใบงาน ผู้เรียนสามารถเชื่อม Button กับ Method, สร้าง Object ที่มีสถานะของตนเอง, ควบคุมการเปลี่ยนแปลงข้อมูลด้วย Encapsulation และปรับ GUI ให้สะท้อนข้อมูลจริงได้ โดยไม่ต้องท่องจำนิยามก่อนลงมือทำ

## 2. การเตรียมตัว

ใช้ Python 3, Tkinter และ VS Code บนเครื่องที่มี Desktop GUI เปิดโฟลเดอร์จาก WST-01 และเก็บ `01_cafe_gui.py` ไว้โดยไม่แก้ทับ สร้างไฟล์ใหม่ตามแต่ละขั้น ตรวจ Tkinter ด้วย `python -m tkinter` (Windows อาจใช้ `py` และ Linux/macOS อาจใช้ `python3` แทน `python` ตลอดใบงาน)

## 3. สถานการณ์และเป้าหมาย

จากใบงาน 01 โปรแกรมเลือกเครื่องดื่มและแสดงชื่อสินค้าได้ แต่ยังไม่จดจำจำนวนที่สั่ง ร้านต้องการปุ่มเพิ่มและลดจำนวน แสดงราคาต่อรายการและยอดรวม พร้อมป้องกันจำนวนติดลบ

```text
SMART CAFÉ — Interactive Order
Customer: [ Anna                 ]
Menu             Price     Qty       Action       Amount
Americano        45        2         [-] [+]      90
Cappuccino       60        0         [-] [+]       0
Matcha Latte     65        1         [-] [+]      65
Total: 155 Baht                         [Reset Order]
```

| ขั้น | กิจกรรม | นาที |
|---|---|---:|
| 1 | Button Event และ Callback | 5 |
| 2 | ตัวนับจำนวนด้วย Instance Attribute | 7 |
| 3 | Product Class และ Object State | 8 |
| 4 | Encapsulation และ Property | 10 |
| 5 | เชื่อม Product กับ GUI | 10 |
| 6 | พัฒนา Smart Café v2.0 | 10 |
| 7 | ทดสอบและภารกิจอิสระ | 10 |
| | รวม | 60 |

**วิธีเรียน:** ผู้สอนสาธิตทีละขั้น ผู้เรียนคัดลอกโค้ดลงไฟล์ที่ระบุ รัน สังเกตผล และทดลองเปลี่ยนโค้ดตามคำถาม ทุกบล็อกที่ระบุว่าเป็นไฟล์เต็มสามารถรันได้เอง ส่วนบล็อกที่ระบุว่าเป็นส่วนแก้ไขต้องวางในตำแหน่งที่กำหนด

## Step 1 — ทำให้ปุ่มตอบสนอง (5 นาที)

สร้าง `02_step1.py` แล้วคัดลอกทั้งบล็อก

```python
import tkinter as tk

root = tk.Tk()
root.title("Button Event")
root.geometry("320x180")
label = tk.Label(root, text="Ready")
label.pack(pady=20)

def on_click():
    label.config(text="Americano selected")

button = tk.Button(root, text="Select", command=on_click)
button.pack()
root.mainloop()
```

รัน `python 02_step1.py` แล้วกด Select ข้อความเปลี่ยนจาก Ready เป็น Americano selected

**อธิบายพร้อมสาธิต:** `mainloop()` รอเหตุการณ์จากผู้ใช้ เมื่อคลิกปุ่ม Tkinter เรียกฟังก์ชันที่ส่งผ่าน `command` เรียกว่า Callback ส่วน `config()` เป็น Method ของ Label ที่เปลี่ยนคุณสมบัติของ Widget โดยไม่สร้าง Label ใหม่

ทดลองเปลี่ยนข้อความใน `on_click()` เป็นชื่อของตนเอง แล้วรันใหม่ สังเกตว่าการส่ง `command=on_click` ต่างจาก `command=on_click()` เพราะแบบหลังเรียกฟังก์ชันทันทีขณะสร้างปุ่ม ไม่ใช่รอคลิก

## Step 2 — ทำให้โปรแกรมจดจำจำนวน (7 นาที)

สร้าง `02_step2.py` (ไฟล์เต็ม)

```python
import tkinter as tk

class CounterApp:
    def __init__(self, root):
        self.quantity = 0
        self.label = tk.Label(root, text="0", font=("Arial", 24))
        self.label.pack(pady=10)
        tk.Button(root, text="+", command=self.add).pack()
        tk.Button(root, text="-", command=self.remove).pack()

    def add(self):
        self.quantity += 1
        self.label.config(text=str(self.quantity))

    def remove(self):
        self.quantity -= 1
        self.label.config(text=str(self.quantity))

root = tk.Tk()
root.title("Counter")
root.geometry("300x200")
app = CounterApp(root)
root.mainloop()
```

รัน `python 02_step2.py` กด + สามครั้ง แล้วกด - หนึ่งครั้ง ควรเห็น 2

| คำสั่ง | ความหมาย |
|---|---|
| `self.quantity = 0` | Instance Attribute เก็บจำนวนของ Object |
| `self.quantity += 1` | เปลี่ยนสถานะของ Object |
| `self.add` | Method ที่ผูกกับ Object app |
| `self.label.config(...)` | ปรับหน้าจอให้ตรงกับสถานะ |

**ทฤษฎีในบริบท:** State คือค่าของข้อมูลใน Object ณ ขณะหนึ่ง Method คือพฤติกรรมที่อ่านหรือเปลี่ยนข้อมูลนั้น `self` ทำให้ Method เข้าถึงข้อมูลของ Instance เดิมได้แม้การคลิกเกิดขึ้นคนละครั้ง

**ทดลอง:** กด - จนต่ำกว่าศูนย์ โปรแกรมยอมให้ติดลบหรือไม่? ........ เหตุใดจึงไม่เหมาะกับระบบร้านกาแฟ? ........

## Step 3 — แยกข้อมูลสินค้าออกจาก GUI (8 นาที)

หากมีเครื่องดื่มหลายชนิด การเก็บจำนวนทั้งหมดใน CounterApp ทำให้จัดการยาก เราจะให้ Product รับผิดชอบข้อมูลและการคำนวณเอง สร้าง `02_step3.py` (ไฟล์เต็ม)

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.quantity = 0

    def add(self):
        self.quantity += 1

    def remove(self):
        self.quantity -= 1

    def total(self):
        return self.price * self.quantity

coffee = Product("Americano", 45)
tea = Product("Matcha Latte", 65)
coffee.add()
coffee.add()
tea.add()
print(coffee.name, coffee.quantity, coffee.total())
print(tea.name, tea.quantity, tea.total())
```

รัน `python 02_step3.py` ผลที่คาดหวัง:

```text
Americano 2 90
Matcha Latte 1 65
```

`add()` และ `remove()` เปลี่ยน State ส่วน `total()` อ่าน State เพื่อคำนวณโดยไม่เปลี่ยนจำนวน ทั้งสอง Object ใช้ Class เดียวกัน แต่มีข้อมูลคนละชุด การเรียก `coffee.add()` ไม่เพิ่มจำนวนของ tea

**Predict before running:** เพิ่ม `coffee.add()` ก่อน print ผลรวมของ coffee จะเป็นเท่าใด? tea จะเปลี่ยนหรือไม่? ........ ทดลองรันเพื่อยืนยัน

**ปัญหา:** ลองเพิ่ม `coffee.quantity = -5` ก่อน print จะได้ยอดติดลบ แม้เรามี Method สำหรับจัดการจำนวนแล้ว ผู้ใช้ Class ยังแก้ Attribute โดยตรงได้

## Step 4 — ควบคุมสถานะด้วย Encapsulation (10 นาที)

สร้าง `02_step4.py` (ไฟล์เต็ม)

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self._quantity = 0

    @property
    def quantity(self):
        return self._quantity

    def add(self):
        self._quantity += 1

    def remove(self):
        if self._quantity > 0:
            self._quantity -= 1

    def reset(self):
        self._quantity = 0

    def total(self):
        return self.price * self.quantity

if __name__ == "__main__":
    coffee = Product("Americano", 45)
    coffee.remove()
    print(coffee.quantity)
    coffee.add()
    coffee.add()
    print(coffee.quantity, coffee.total())
    coffee.reset()
    print(coffee.quantity, coffee.total())
```

รัน `python 02_step4.py` ผลที่คาดหวัง:

```text
0
2 90
0 0
```

**อธิบายทฤษฎี:** Encapsulation คือการรวมข้อมูลและพฤติกรรมที่เกี่ยวข้อง พร้อมกำหนดช่องทางใช้งานที่ควบคุมความถูกต้องของข้อมูลได้ ในตัวอย่างนี้ `remove()` ตรวจเงื่อนไขก่อนเปลี่ยนสถานะ จึงรักษากฎว่าจำนวนต้องไม่ติดลบ

- `_quantity` เป็นชื่อที่สื่อว่าใช้ภายใน Class ตามธรรมเนียม Python ไม่ใช่การห้ามเข้าถึงอย่างเด็ดขาด
- `@property` ทำให้ผู้ใช้ Class อ่าน `coffee.quantity` ได้เหมือน Attribute แต่เมื่อไม่มี setter จะกำหนดค่าให้ property นี้โดยตรงไม่ได้
- GUI ควรเรียก `add()`, `remove()` และ `reset()` แทนการแก้ `_quantity` โดยตรง

ทดลองเพิ่มบรรทัด `coffee.quantity = -5` ภายในบล็อก main หลังสร้าง coffee แล้วรัน จะเกิด AttributeError ให้ลบบรรทัดทดลองก่อนดำเนินการต่อ ไม่ควรใช้ `_quantity` จากภายนอกเพื่อหลบการควบคุม

## Step 5 — เชื่อม Model กับ GUI (10 นาที)

สร้าง `02_step5.py` ในโฟลเดอร์เดียวกับ `02_step4.py` คัดลอกทั้งบล็อก

```python
import tkinter as tk
from importlib import import_module

# ชื่อไฟล์ขึ้นต้นด้วยตัวเลข จึงโหลดโมดูลด้วย import_module
Product = import_module("02_step4").Product

class CafeApp:
    def __init__(self, root):
        self.product = Product("Americano", 45)
        root.title("Smart Café — One Product")
        root.geometry("360x250")
        tk.Label(root, text=self.product.name,
                 font=("Arial", 20)).pack(pady=10)
        self.quantity_label = tk.Label(root)
        self.quantity_label.pack()
        self.total_label = tk.Label(root)
        self.total_label.pack(pady=8)
        tk.Button(root, text="+", command=self.add).pack()
        tk.Button(root, text="-", command=self.remove).pack()
        self.refresh()

    def add(self):
        self.product.add()
        self.refresh()

    def remove(self):
        self.product.remove()
        self.refresh()

    def refresh(self):
        self.quantity_label.config(text=f"Quantity: {self.product.quantity}")
        self.total_label.config(text=f"Total: {self.product.total()} Baht")

root = tk.Tk()
app = CafeApp(root)
root.mainloop()
```

รัน `python 02_step5.py` กด + สองครั้ง ควรแสดง Quantity: 2 และ Total: 90 Baht กด - สามครั้ง ต้องหยุดที่ 0

```text
Button click -> CafeApp.add() -> Product.add()
             -> CafeApp.refresh() -> Label.config()
```

**หลักการ:** Product รับผิดชอบข้อมูลและการคำนวณ ส่วน CafeApp รับเหตุการณ์และแสดงผล การแบ่งหน้าที่นี้เรียกว่า Separation of Concerns ทำให้ทดสอบ Product ได้โดยไม่เปิดหน้าต่าง GUI และลดการเขียนสูตรซ้ำในปุ่มหลายปุ่ม

## Step 6 — Smart Café v2.0 (10 นาที)

ต่อยอดหน้าจอ WST-01 โดยคงชื่อร้าน ช่องกรอกชื่อลูกค้า และรายการเครื่องดื่มเดิม เปลี่ยนปุ่ม Select เป็นปุ่มเพิ่มและลดจำนวน สร้าง `02_cafe_interactive.py` แล้วคัดลอกไฟล์เต็มต่อไปนี้ (ไม่ต้อง import ไฟล์ทดลอง)

```python
import tkinter as tk
from tkinter import ttk

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self._quantity = 0

    @property
    def quantity(self):
        return self._quantity

    def add(self):
        self._quantity += 1

    def remove(self):
        if self._quantity > 0:
            self._quantity -= 1

    def reset(self):
        self._quantity = 0

    def total(self):
        return self.price * self.quantity

class CafeApp:
    def __init__(self, root):
        self.root = root
        root.title("Smart Café v2.0")
        root.geometry("680x430")
        self.products = [Product("Americano", 45),
                         Product("Cappuccino", 60),
                         Product("Matcha Latte", 65)]
        self.rows = []
        self.build_header()
        self.build_customer()
        self.build_menu()
        self.total_label = tk.Label(root, font=("Arial", 20, "bold"),
                                    fg="#166534")
        self.total_label.pack(pady=10)
        ttk.Button(root, text="Reset Order", command=self.reset_order).pack()
        self.status = tk.Label(root, text="Ready to order")
        self.status.pack(pady=8)
        self.refresh()

    def build_header(self):
        tk.Label(self.root, text="SMART CAFÉ", bg="#6F4E37", fg="white",
                 font=("Arial", 24, "bold"), pady=15).pack(fill="x")

    def build_customer(self):
        frame = ttk.Frame(self.root)
        frame.pack(fill="x", padx=20, pady=12)
        ttk.Label(frame, text="Customer:").pack(side="left")
        self.customer_entry = ttk.Entry(frame, width=25)
        self.customer_entry.pack(side="left", padx=8)

    def build_menu(self):
        menu = ttk.Frame(self.root)
        menu.pack(fill="x", padx=20, pady=10)
        menu.columnconfigure(0, weight=1)
        for col, title in enumerate(["Menu", "Price", "Qty", "Action", "Amount"]):
            ttk.Label(menu, text=title).grid(row=0, column=col, padx=5)
        for row, product in enumerate(self.products, start=1):
            ttk.Label(menu, text=product.name).grid(row=row, column=0, sticky="w")
            ttk.Label(menu, text=str(product.price)).grid(row=row, column=1)
            qty = ttk.Label(menu, text="0")
            qty.grid(row=row, column=2)
            actions = ttk.Frame(menu)
            actions.grid(row=row, column=3, pady=4)
            ttk.Button(actions, text="-", width=3,
                       command=lambda p=product: self.change(p, -1)).pack(side="left")
            ttk.Button(actions, text="+", width=3,
                       command=lambda p=product: self.change(p, 1)).pack(side="left")
            amount = ttk.Label(menu, text="0")
            amount.grid(row=row, column=4)
            self.rows.append((product, qty, amount))

    def change(self, product, direction):
        if direction == 1:
            product.add()
        else:
            product.remove()
        customer = self.customer_entry.get().strip() or "Guest"
        self.status.config(text=f"{customer}: {product.name} x {product.quantity}")
        self.refresh()

    def refresh(self):
        for product, qty, amount in self.rows:
            qty.config(text=str(product.quantity))
            amount.config(text=str(product.total()))
        total = sum(product.total() for product in self.products)
        self.total_label.config(text=f"Total: {total} Baht")

    def reset_order(self):
        for product in self.products:
            product.reset()
        self.refresh()
        self.status.config(text="Order reset")

if __name__ == "__main__":
    root = tk.Tk()
    app = CafeApp(root)
    root.mainloop()
```

รัน `python 02_cafe_interactive.py`

**อ่านโค้ดร่วมกัน:** `self.products` เก็บ Object แต่ละตัว; `self.rows` เก็บ Product และ Label ที่สัมพันธ์กัน; `lambda p=product` จับ Object ของแถวนั้นไว้ตอนสร้างปุ่ม ไม่ใช่ใช้สินค้าตัวสุดท้ายของลูปทุกปุ่ม; `refresh()` อ่านข้อมูลจาก Model แล้วอัปเดตทุกแถว; `sum()` รวมยอดของทุกสินค้า; Reset เรียก Method ของทุก Product โดยไม่แก้ Attribute ภายในโดยตรง และไม่ล้างชื่อลูกค้า

## Step 7 — ทดสอบและ Independent Challenge (10 นาที)

| การทดสอบ (เริ่มจาก Reset) | ผลที่คาดหวัง | ผลจริง |
|---|---|---|
| กด - ของ Americano | จำนวน 0 ยอด 0 | |
| กด + Americano สองครั้ง | จำนวน 2 ยอด 90 | |
| ต่อจากข้อก่อน กด + Matcha หนึ่งครั้ง | ยอดรวม 155 | |
| ต่อจากข้อก่อน กด - Americano หนึ่งครั้ง | ยอดรวม 110 | |
| กด Reset Order | ทุกจำนวนและยอดรวมเป็น 0 | |

### เติมโค้ดและแก้ไขด้วยตนเอง

1. เพิ่ม Chocolate ราคา 70 บาทใน `self.products` ตรวจว่าแถวใหม่แสดงผลและกดปุ่มได้โดยไม่ต้องเขียน GUI แยกอีกชุด
2. จำกัดจำนวนแต่ละสินค้าไม่เกิน 20 โดยแก้เฉพาะ `Product.add()` ในไฟล์สุดท้าย เติมเงื่อนไขต่อไปนี้ก่อนนำไปแทน Method เดิม (อย่าคัดลอกช่องว่างโดยไม่เติมคำตอบ)

```python
def add(self):
    if self._quantity < ______:
        self._quantity += 1
```

3. ทดลองกด + 21 ครั้ง จำนวนต้องไม่เกิน 20 และยอด Americano ต้องไม่เกิน 900 บาท
4. อธิบายว่าเหตุใดจึงควรตรวจจำนวนสูงสุดใน Product แทนการตรวจเฉพาะใน Button Callback: ........................................

**โจทย์เสริมเมื่อมีเวลา:** เพิ่มปุ่ม Clear Customer โดยสร้าง Method ใน CafeApp ที่เรียก `self.customer_entry.delete(0, tk.END)` โดยไม่เปลี่ยนจำนวนสินค้า

## 4. การส่งงานและประเมินผล

ส่ง `02_cafe_interactive.py` ฉบับแก้ไข ภาพหน้าจอที่มีสินค้าอย่างน้อยสองรายการถูกสั่งซื้อ ตารางผลทดสอบ และคำตอบคำถามใน Step 3 และ Step 7

| เกณฑ์ | คะแนน |
|---|---:|
| GUI และ Event ทำงานถูกต้อง | 5 |
| Product State และ Encapsulation ถูกต้อง | 5 |
| ทดสอบและอธิบายผล | 3 |
| เติมและแก้ไขโค้ด | 3 |
| ภารกิจอิสระ: เพิ่มสินค้าและจำกัดจำนวน | 4 |
| รวม | 20 |

## 5. ปัญหาที่พบบ่อย

| อาการ | แนวทางแก้ไข |
|---|---|
| ปุ่มทำงานทันที | ตรวจว่า command รับ callback ไม่ใช่ผลการเรียก Method |
| ทุกปุ่มเปลี่ยนสินค้าตัวสุดท้าย | ตรวจ `lambda p=product` |
| จำนวนเปลี่ยนแต่หน้าจอไม่เปลี่ยน | ตรวจการเรียก refresh() |
| AttributeError เมื่อกำหนด quantity | ใช้ Method ของ Product แทนการกำหนด property |
| ModuleNotFoundError ใน Step 5 | ตรวจว่า 02_step4.py อยู่โฟลเดอร์เดียวกัน |
| TclError: no display name | รันบนเครื่องที่มี Desktop GUI |

## 6. สรุปและเตรียม WST-03

Object มีสถานะของตนเอง Method เป็นช่องทางจัดการสถานะ Encapsulation ช่วยรักษากฎของข้อมูล GUI อ่านสถานะและแสดงผลผ่าน Callback และ refresh โดยไม่ต้องรับผิดชอบกฎธุรกิจทั้งหมด

ในใบงานนี้จำนวนยังอยู่ใน Product เพื่อให้เห็น State อย่างง่าย ซึ่งเหมาะกับคำสั่งซื้อเดียว แต่หากมีหลายคำสั่งซื้อพร้อมกันจะเกิดปัญหาการใช้สถานะร่วมกัน ใบงาน 03 จะปรับให้ Product เก็บข้อมูลสินค้า ส่วน OrderItem เก็บจำนวน และ Order จัดการรายการทั้งหมดด้วย Composition พร้อมแสดงตาราง Treeview
