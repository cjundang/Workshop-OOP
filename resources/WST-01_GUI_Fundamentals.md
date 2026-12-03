# WST-01 - My First GUI Application

## การสร้างโปรแกรม GUI และพื้นฐาน OOP ด้วย Python

**หลักสูตร:** Python OOP through GUI Development\
**กรณีศึกษา:** Smart Café --- ระบบร้านกาแฟ\
**ระยะเวลา:** 60 นาที\
**ชื่อ--นามสกุล:** ........................................ **รหัส:** ....................

## 1. เป้าหมายการเรียนรู้

เมื่อจบใบงาน ผู้เรียนสามารถสร้างหน้าต่างและ Widget ด้วย Tkinter จัดวางองค์ประกอบด้วย Frame, pack และ grid สร้าง Class และ Object ของตนเอง และอธิบายการทำงานของ Attribute, Method, `__init__()` และ `self` จากโปรแกรมที่เขียนได้

ใบงานนี้ใช้วิธีสาธิต → คัดลอกโค้ด → รัน → สังเกต → อธิบายหลักการ → ทดลองแก้ไข ไม่จำเป็นต้องท่องจำนิยามก่อนลงมือทำ

## 2. การเตรียมเครื่องมือ (ก่อนเริ่มจับเวลา)

ต้องมีพื้นฐานตัวแปร ฟังก์ชัน เงื่อนไข และการเรียกใช้ Python เบื้องต้น ใช้ Python 3 และ VS Code บนเครื่องที่มี Desktop GUI ไม่ใช้ Google Colab เพราะ Tkinter ต้องอาศัยระบบแสดงผลหน้าต่าง

เปิด Terminal แล้วตรวจสอบ:

``` bash
python --version
python -m tkinter
```

บน macOS/Linux หากคำสั่ง `python` ไม่พบ ให้ใช้ `python3` แทนทุกคำสั่ง หาก Ubuntu ไม่มี Tkinter สำหรับ Python ของระบบ ให้ติดตั้งด้วย `sudo apt install python3-tk` แล้วทดสอบใหม่ หากใช้ Python จากแหล่งอื่นต้องติดตั้ง Tkinter ให้ตรงกับ interpreter นั้น บน Windows ควรใช้ Python ที่ติดตั้ง Tcl/Tk มาด้วย

เมื่อคำสั่งทดสอบแสดงหน้าต่าง ให้ปิดหน้าต่างก่อนทำงานต่อ สร้างโฟลเดอร์ `smart_cafe` และเปิดด้วย VS Code

**วิธีทำใบงาน:** ทุกขั้นที่ระบุว่า "สร้างไฟล์" ให้คัดลอกโค้ดทั้งบล็อกลงไฟล์ใหม่ บันทึก แล้วรันคำสั่งที่กำหนด ปิดหน้าต่างเดิมก่อนรันครั้งต่อไป ไม่ต้องนำโค้ดจากขั้นก่อนหน้ามาต่อท้ายไฟล์ใหม่ เว้นแต่ระบุให้แก้ไขเฉพาะส่วน

## 3. สถานการณ์และหน้าจอเป้าหมาย

ร้าน Smart Café ต้องการหน้าจอแสดงชื่อร้าน ชื่อลูกค้า รายการเครื่องดื่มและราคา ในใบงานแรกจะสร้างหน้าจอและจัดโครงสร้างเป็น Class ยังไม่คำนวณยอดสั่งซื้อหรือจัดเก็บข้อมูลจริง ซึ่งจะเรียนในใบงานถัดไป

``` text
+---------------------------------------------------+
|                    SMART CAFÉ                     |
|              Welcome to our coffee shop           |
| Customer: [________________________]              |
| Menu                    Price       Action        |
| Americano               45 Baht     [Select]      |
| Cappuccino              60 Baht     [Select]      |
| Matcha Latte            65 Baht     [Select]      |
| Ready to select a drink                           |
+---------------------------------------------------+
```

## 4. แผนการปฏิบัติ

  ขั้น   กิจกรรม                       นาที
  ---- -------------------------- -----
  1    หน้าต่างแรก                      5
  2    Label, Button, Entry           8
  3    สี ขนาด และ Method              5
  4    Frame, pack, grid             10
  5    Class และ Object               7
  6    CafeApp, self และ Method      10
  7    ทดลองและทดสอบ                  5
  8    ภารกิจอิสระและสรุป               10
       รวม                           60

## Step 1 - สร้างหน้าต่างแรก (5 นาที)

**ผู้สอนสาธิต:** สร้างไฟล์ `step01_window.py` แล้วให้ผู้เรียนคัดลอกและรัน

``` python
import tkinter as tk

root = tk.Tk()
root.title("Smart Café")
root.geometry("500x350")
root.mainloop()
```

``` bash
python step01_window.py
```

**ผลที่คาดหวัง:** หน้าต่างว่างชื่อ Smart Café ขนาดเริ่มต้น 500 × 350 พิกเซล

  คำสั่ง                     การทำงาน
  ------------------------ -----------------------------------------
  `import tkinter as tk`   นำเข้าโมดูลและตั้งชื่อย่อ tk
  `tk.Tk()`                สร้าง Object หน้าต่างหลัก
  `root.title(...)`        เรียก Method เพื่อกำหนดชื่อหน้าต่าง
  `root.geometry(...)`     กำหนดขนาดเริ่มต้น
  `root.mainloop()`        เริ่มวงรอบรับเหตุการณ์ เช่น การคลิกและปิดหน้าต่าง

**ทฤษฎี ณ จุดปฏิบัติ:** `Tk` คือ Class ส่วน `root` เป็นตัวแปรที่อ้างอิง Object ที่สร้างจาก Class นั้น การเรียก `root.title()` เป็นการขอให้ Object ทำงานผ่าน Method เราจึงใช้ OOP อยู่แล้วแม้ยังไม่ได้ประกาศ Class เอง

**ทดลอง:** เปลี่ยนขนาดเป็น `600x400` และชื่อเป็น `My Café` แล้วรันใหม่ สังเกตว่าต้องเปลี่ยนคำสั่งใด

## Step 2 - เพิ่ม Widget (8 นาที)

สร้างไฟล์ `step02_widgets.py` และคัดลอกทั้งหมด

``` python
import tkinter as tk

root = tk.Tk()
root.title("Smart Café")
root.geometry("500x350")

heading = tk.Label(root, text="SMART CAFÉ")
heading.pack(pady=10)

prompt = tk.Label(root, text="Customer name")
prompt.pack()

customer_entry = tk.Entry(root, width=25)
customer_entry.pack(pady=5)

coffee_button = tk.Button(root, text="Americano")
coffee_button.pack(pady=5)

tea_button = tk.Button(root, text="Matcha Latte")
tea_button.pack(pady=5)

root.mainloop()
```

``` bash
python step02_widgets.py
```

**ผลที่คาดหวัง:** มีหัวข้อ ช่องกรอกชื่อ และปุ่มสองปุ่มเรียงแนวตั้ง พิมพ์ชื่อได้ แต่ปุ่มยังไม่ทำงานทางธุรกิจ

`Label` แสดงข้อความ, `Entry` รับข้อความหนึ่งบรรทัด, `Button` เป็นปุ่ม และ `pack()` จัดวาง Widget ภายใน parent ที่ระบุในอาร์กิวเมนต์แรก

**ทฤษฎี:** ปุ่มทั้งสองสร้างจาก Class `Button` เดียวกัน แต่เป็นคนละ Object และมีการตั้งค่าข้อความต่างกัน การสร้าง Object เรียกว่า Instantiation ส่วนตัวแปร `coffee_button` และ `tea_button` เป็นตัวอ้างอิงไปยัง Object เหล่านั้น

**ทดลอง:** เพิ่มปุ่ม Cappuccino โดยใช้รูปแบบเดียวกันก่อน `root.mainloop()` แล้วรันใหม่

## Step 3 - เปลี่ยนรูปลักษณ์ผ่าน Method (5 นาที)

แก้ไขไฟล์ `step02_widgets.py` โดยเพิ่มโค้ดต่อไปนี้ก่อน `root.mainloop()` ไม่ต้องลบโค้ดเดิม

``` python
root.configure(bg="#F5E9DA")
heading.config(font=("Arial", 22, "bold"), bg="#F5E9DA")
prompt.config(bg="#F5E9DA")
coffee_button.config(bg="#6F4E37", fg="white", width=18)
tea_button.config(width=18)
```

รัน `python step02_widgets.py` อีกครั้ง

**ผลที่คาดหวัง:** หัวข้อใหญ่ขึ้น พื้นหลังเปลี่ยนสี ปุ่มกาแฟมีการตั้งค่าสีและความกว้างใหม่ สีจริงอาจต่างกันตามระบบปฏิบัติการ โดยเฉพาะปุ่มบน macOS

**ทฤษฎี:** Object มีสถานะและพฤติกรรม การเรียก `config()` เปลี่ยนค่าการแสดงผลของ Widget หลังสร้างแล้ว ค่า `text`, `bg` และ `width` เป็นตัวเลือกของ Widget ไม่จำเป็นต้องเป็น Python Attribute ที่เข้าถึงผ่าน dot โดยตรง

ทดลองเพิ่มก่อน `mainloop()`:

``` python
print(coffee_button.cget("text"))
print(tea_button.cget("text"))
```

Terminal ควรแสดง `Americano` และ `Matcha Latte` ตามลำดับ `cget()` อ่านค่าตัวเลือกของ Widget ลองเปลี่ยนข้อความปุ่มแรกด้วย `config(text="Espresso")` แล้วสังเกตว่าปุ่มที่สองไม่เปลี่ยน

## Step 4 - จัดหน้าจอด้วย Frame, pack และ grid (10 นาที)

**ปัญหา:** เมื่อมีหลายสินค้า การเรียงปุ่มอย่างเดียวทำให้ราคาและชื่อไม่ตรงคอลัมน์ จึงแบ่งหน้าจอเป็นกลุ่มด้วย Frame

สร้างไฟล์ `step04_layout.py` และคัดลอกทั้งหมด

``` python
import tkinter as tk

root = tk.Tk()
root.title("Smart Café")
root.geometry("600x400")

header = tk.Frame(root, bg="#6F4E37")
header.pack(fill="x")
tk.Label(header, text="SMART CAFÉ", bg="#6F4E37",
         fg="white", font=("Arial", 22, "bold")).pack(pady=12)

customer_frame = tk.Frame(root)
customer_frame.pack(fill="x", padx=20, pady=10)
tk.Label(customer_frame, text="Customer:").pack(side="left")
customer_entry = tk.Entry(customer_frame, width=25)
customer_entry.pack(side="left", padx=8)

menu = tk.Frame(root)
menu.pack(fill="x", padx=20, pady=10)
menu.columnconfigure(0, weight=1)

tk.Label(menu, text="Menu").grid(row=0, column=0, sticky="w")
tk.Label(menu, text="Price").grid(row=0, column=1)
tk.Label(menu, text="Action").grid(row=0, column=2)

products = [("Americano", 45), ("Cappuccino", 60), ("Matcha Latte", 65)]

for row, (name, price) in enumerate(products, start=1):
    tk.Label(menu, text=name).grid(row=row, column=0, sticky="w", pady=5)
    tk.Label(menu, text=f"{price} Baht").grid(row=row, column=1, padx=12)
    tk.Button(menu, text="Select").grid(row=row, column=2, padx=5)

status = tk.Label(root, text="Ready to select a drink")
status.pack(pady=10)
root.mainloop()
```

``` bash
python step04_layout.py
```

**ผลที่คาดหวัง:** หัวข้อร้าน ช่องกรอกชื่อ และตารางเมนู 3 แถวพร้อมราคาและปุ่ม Select

  คำสั่ง                             ความหมาย
  -------------------------------- ---------------------------------
  `Frame(root)`                    สร้างพื้นที่จัดกลุ่ม Widget
  `pack(fill="x")`                 ขยายพื้นที่ตามแนวนอน
  `grid(row=..., column=...)`      จัดตำแหน่งตามแถวและคอลัมน์ เริ่มจาก 0
  `sticky="w"`                     จัด Widget ชิดด้านซ้าย
  `padx`, `pady`                   ระยะห่างภายนอกแนวนอนและแนวตั้ง
  `columnconfigure(0, weight=1)`   ให้คอลัมน์แรกขยายเมื่อมีพื้นที่เพิ่ม
  `enumerate(..., start=1)`        สร้างหมายเลขแถวพร้อมข้อมูลสินค้า

**ข้อควรระวัง:** ไม่ใช้ `pack()` และ `grid()` ปะปนกันสำหรับ Widget ที่มี parent เดียวกัน ในตัวอย่างนี้ Frame อยู่ใน root ด้วย pack ส่วน Widget ใน menu ใช้ grid จึงทำงานร่วมกันได้

**ทฤษฎี:** หน้าต่างประกอบด้วย Object หลายตัวที่มีความสัมพันธ์แบบ parent--child การจัดกลุ่มช่วยให้โปรแกรมมีโครงสร้างชัดเจน แต่ยังไม่จำเป็นต้องเรียกความสัมพันธ์ของ Widget ทุกชนิดว่า Composition ในความหมาย UML อย่างเคร่งครัด

## Step 5 - สร้าง Class ของตนเอง (7 นาที)

พักจาก GUI ชั่วคราวเพื่อทดลองว่า Object ที่เราออกแบบเองทำงานอย่างไร สร้าง `step05_product.py`

``` python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def description(self):
        return f"{self.name}: {self.price} Baht"


coffee = Product("Americano", 45)
tea = Product("Matcha Latte", 65)

print(coffee.description())
print(tea.description())

coffee.price = 50
print(coffee.description())
print(tea.description())
```

``` bash
python step05_product.py
```

ผลใน Terminal:

``` text
Americano: 45 Baht
Matcha Latte: 65 Baht
Americano: 50 Baht
Matcha Latte: 65 Baht
```

  --------------------------------------------------------------------------------------------------------------
  ส่วนของโปรแกรม                       หลักการ OOP
  ----------------------------------- --------------------------------------------------------------------------
  `class Product:`                    Class กำหนดโครงสร้างและพฤติกรรมร่วม

  `Product("Americano", 45)`          สร้าง Instance ของ Product

  `__init__()`                        Method กำหนดค่าเริ่มต้นหลัง Object ถูกสร้าง มักเรียกว่า constructor ในบทเรียนเบื้องต้น

  `self`                              อ้างอิง Instance ที่กำลังทำงาน

  `self.name`, `self.price`           Instance Attribute เก็บข้อมูลของแต่ละ Object

  `description()`                     Instance Method คืนข้อความจากข้อมูลของ Object
  --------------------------------------------------------------------------------------------------------------

เมื่อเรียก `coffee.description()` Python ส่ง Object `coffee` เป็น `self` ให้อัตโนมัติ ดังนั้น `self.price` หมายถึงราคาของ coffee ในการเรียกครั้งนั้น ไม่ใช่ราคาของ tea

**ทดลองก่อนรัน:** เพิ่ม `cake = Product("Cake", 75)` และ `print(cake.description())` คาดการณ์ผล จากนั้นรันและเปรียบเทียบ เหตุใดการแก้ราคา coffee ไม่กระทบ tea? ........................................

## Step 6 - เปลี่ยนโปรแกรม GUI ให้เป็น OOP (10 นาที)

**ผู้สอนสาธิต:** นำแนวคิด Product จากขั้นที่ 5 มารวมกับหน้าจอจากขั้นที่ 4 โดยสร้าง `CafeApp` เพื่อเก็บ Widget และแบ่งการสร้างหน้าจอเป็น Method เพิ่มการตอบสนองของปุ่มอย่างง่ายเพื่อให้เห็นว่า Object ทำงานร่วมกันได้ ยังไม่ต้องเรียนระบบนับจำนวนสินค้า

สร้างไฟล์ `01_cafe_gui.py` แล้วคัดลอกโค้ดทั้งหมดต่อไปนี้ ไฟล์นี้ทำงานได้โดยไม่ต้อง import ไฟล์ขั้นก่อนหน้า

``` python
import tkinter as tk


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def description(self):
        return f"{self.name}: {self.price} Baht"


class CafeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Café")
        self.root.geometry("600x400")

        self.products = [
            Product("Americano", 45),
            Product("Cappuccino", 60),
            Product("Matcha Latte", 65),
        ]
        self.build_header()
        self.build_customer()
        self.build_menu()
        self.status = tk.Label(self.root, text="Ready to select a drink")
        self.status.pack(pady=10)

    def build_header(self):
        header = tk.Frame(self.root, bg="#6F4E37")
        header.pack(fill="x")
        tk.Label(header, text="SMART CAFÉ", bg="#6F4E37",
                 fg="white", font=("Arial", 22, "bold")).pack(pady=12)
        tk.Label(header, text="Welcome to our coffee shop",
                 bg="#6F4E37", fg="white").pack(pady=(0, 8))

    def build_customer(self):
        frame = tk.Frame(self.root)
        frame.pack(fill="x", padx=20, pady=10)
        tk.Label(frame, text="Customer:").pack(side="left")
        self.customer_entry = tk.Entry(frame, width=25)
        self.customer_entry.pack(side="left", padx=8)

    def build_menu(self):
        menu = tk.Frame(self.root)
        menu.pack(fill="x", padx=20, pady=10)
        menu.columnconfigure(0, weight=1)
        for col, title in enumerate(["Menu", "Price", "Action"]):
            tk.Label(menu, text=title).grid(row=0, column=col)

        for row, product in enumerate(self.products, start=1):
            tk.Label(menu, text=product.name).grid(
                row=row, column=0, sticky="w", pady=5)
            tk.Label(menu, text=f"{product.price} Baht").grid(
                row=row, column=1, padx=12)
            tk.Button(menu, text="Select",
                      command=lambda p=product: self.select_product(p)).grid(
                row=row, column=2, padx=5)

    def select_product(self, product):
        customer = self.customer_entry.get().strip() or "Guest"
        self.status.config(text=f"{customer} selected {product.description()}")


if __name__ == "__main__":
    root = tk.Tk()
    app = CafeApp(root)
    root.mainloop()
```

``` bash
python 01_cafe_gui.py
```

**ผลที่คาดหวัง:** หน้าจอเหมือนเป้าหมาย เมื่อกรอกชื่อ `Anna` และกด Select ของ Americano ข้อความด้านล่างจะเป็น `Anna selected Americano: 45 Baht` หากไม่กรอกชื่อจะแสดง Guest แทน

### อ่านโปรแกรมร่วมกับผู้สอน

-   `app = CafeApp(root)` สร้าง Object ของ Application และส่งหน้าต่างหลักให้ `__init__()`
-   `self.root = root` เก็บหน้าต่างไว้เพื่อให้ Method อื่นเข้าถึงได้
-   `self.products` เป็น List ที่เก็บ Product Object สามตัว ไม่ใช่ List ของชื่อสินค้าอย่างเดียว
-   `self.build_header()` และ Method อื่นแบ่งงานตามหน้าที่ ทำให้ไม่ต้องเขียนทุกคำสั่งใน Method เดียว
-   `self.customer_entry` และ `self.status` ต้องใช้ข้าม Method จึงเก็บเป็น Instance Attribute ส่วน `header` และ `menu` ใช้เฉพาะใน Method ที่สร้าง จึงใช้ตัวแปรท้องถิ่นได้
-   `command=lambda p=product: self.select_product(p)` ส่งฟังก์ชันให้ปุ่มเรียกเมื่อคลิก โดยค่าเริ่มต้น `p=product` จับ Product ของแถวนั้นไว้ ไม่ต้องจำรูปแบบ lambda ในชั่วโมงนี้ จะศึกษาการรับ Event เพิ่มในใบงาน 02
-   `if __name__ == "__main__":` ให้ส่วนเริ่มโปรแกรมทำงานเมื่อรันไฟล์โดยตรง ไม่ทำงานเมื่อ import ไฟล์เป็นโมดูล

ลำดับการทำงาน:

``` text
CafeApp(root) -> __init__() -> build_header/customer/menu
                            -> สร้าง status
root.mainloop() -> ผู้ใช้คลิก Select -> select_product(product)
                -> อ่านชื่อจาก Entry -> เรียก product.description()
                -> เปลี่ยนข้อความใน status Label
```

**ข้อสังเกต:** `self` ไม่ใช่คำสงวนของ Python แต่เป็นชื่อมาตรฐานสำหรับพารามิเตอร์แรกของ Instance Method การใช้ Class ในตัวอย่างนี้ช่วยเก็บข้อมูลและ Widget ที่เกี่ยวข้องไว้ด้วยกัน ไม่ใช่เพียงนำโค้ดทั้งหมดไปครอบด้วย class โดยไม่มีการแบ่งหน้าที่

## Step 7 - ทดลองและตรวจสอบความเข้าใจ (5 นาที)

ใช้ไฟล์ `01_cafe_gui.py` ทดสอบและบันทึกผลจริง

  กรณีทดสอบ                      ผลที่คาดหวัง                              ผลจริง/ผ่านหรือไม่
  ----------------------------- -------------------------------------- ----------------
  เปิดโปรแกรม                    มีสินค้า 3 รายการ                         
  กรอก Anna แล้วเลือก Americano   Anna selected Americano: 45 Baht       
  ลบชื่อแล้วเลือก Matcha Latte      Guest selected Matcha Latte: 65 Baht   
  เลือกปุ่มแต่ละแถว                 ข้อความตรงกับสินค้าที่เลือก                   

เติมโค้ดบนใบงานก่อนทดลอง (ไม่คัดลอกช่องว่างลงโปรแกรมโดยตรง):

``` python
# สร้างสินค้า Chocolate ราคา 70 บาท
chocolate = ______________________
print(chocolate.__________________)
```

คำถาม: หากต้องการให้ Method อื่นเข้าถึงช่องกรอกชื่อ เหตุใด `self.customer_entry` จึงเหมาะกว่าตัวแปร `customer_entry` ที่ประกาศเฉพาะใน `build_customer()`? ........................................

## Step 8 - Independent Challenge (10 นาที)

แก้ไข `01_cafe_gui.py` ด้วยตนเอง โดยไม่สร้างโปรแกรมใหม่ทั้งหมด

1.  เพิ่ม Product ใหม่อย่างน้อยหนึ่งรายการ เช่น Chocolate ราคา 70 บาท ใน `self.products` ให้หน้าจอสร้างแถวใหม่อัตโนมัติ
2.  เปลี่ยนชื่อร้านและสีหัวข้อให้เป็นร้านของตนเอง
3.  เพิ่มปุ่ม Clear ที่ล้างช่องชื่อและคืนข้อความสถานะเป็น `Ready to select a drink` โดยสร้าง Method `clear_customer(self)` ใน CafeApp และเชื่อมปุ่มกับ Method นี้

คำใบ้สำหรับข้อ 3: `self.customer_entry.delete(0, tk.END)` ลบข้อความใน Entry และ `self.status.config(text=...)` เปลี่ยนข้อความสถานะ ใช้ `command=self.clear_customer` โดยไม่ใส่วงเล็บท้ายชื่อ Method วางปุ่มใน `__init__()` หลังสร้าง status แล้ว

**ตรวจสอบ:** กรอกชื่อ เลือกสินค้า กด Clear แล้วช่องชื่อว่างและสถานะกลับเป็นค่าเริ่มต้น สินค้าใหม่ต้องเลือกได้ถูกต้อง หากทำไม่ทันให้ทำข้อ 1--2 ก่อน

## 5. การส่งงานและการประเมิน

ส่งไฟล์ `01_cafe_gui.py` ที่แก้ไขแล้ว ภาพหน้าจอหลังเลือกสินค้าใหม่หนึ่งภาพ และคำตอบ Step 5 กับ Step 7 พร้อมตารางผลทดสอบ ไม่ต้องส่งไฟล์ทดลองทุกขั้น เก็บไฟล์ผลงานไว้เพื่อใช้ต่อใน WST-02

  เกณฑ์                                             คะแนน
  ---------------------------------------------- -------
  GUI ทำงานและจัดวางถูกต้อง                               5
  Product และ CafeApp มี Attribute/Method ถูกต้อง         5
  ทดสอบและอธิบายผล                                      3
  เติมโค้ดและทดลองแก้ไข                                   3
  ภารกิจอิสระ (สินค้าใหม่ 1, รูปลักษณ์ 1, Clear 2)             4
  รวม                                                 20

## 6. การแก้ปัญหาที่พบบ่อย

  ----------------------------------------------------------------------------------------
  อาการ                               แนวทางตรวจสอบ
  ----------------------------------- ----------------------------------------------------
  ModuleNotFoundError: tkinter        ตรวจ interpreter และติดตั้ง Tkinter ให้ตรงรุ่น

  TclError: no display name           รันบนเครื่องที่มี Desktop GUI

  IndentationError                    ใช้ช่องว่าง 4 ตัวต่อระดับ ตรวจการเยื้อง Method

  AttributeError                      ตรวจชื่อ Attribute และการกำหนด `self.`

  หน้าต่างไม่แสดง Widget                 ตรวจว่าเรียก pack หรือ grid แล้ว

  ปุ่มทุกแถวเลือกสินค้าตัวสุดท้าย              ตรวจ `lambda p=product` ในลูป

  ปุ่มทำงานทันทีตอนเปิดโปรแกรม             ตรวจว่าไม่ได้เรียก Method ด้วยวงเล็บใน command โดยไม่ตั้งใจ
  ----------------------------------------------------------------------------------------

## 7. สรุปและเตรียมใบงานถัดไป

Class คือโครงสร้างที่กำหนดข้อมูลและพฤติกรรม Object คือ Instance ที่สร้างขึ้นจาก Class แต่ละ Object สามารถมีข้อมูลของตนเอง Method ใช้ดำเนินงานกับ Object และ `self` ใช้อ้างอิง Instance นั้น Tkinter ทำให้เราเห็น Object ในรูปของหน้าต่างและ Widget ขณะที่ Product เป็น Object ที่แทนข้อมูลในระบบ

ใบงานนี้สร้าง Smart Café v1.0 ที่แสดงสินค้าและเลือกสินค้าได้ แต่ยังไม่มีจำนวนสั่งซื้อ ยอดรวม หรือการบันทึกข้อมูล ใน WST-02 จะเพิ่ม Object State, Method เพิ่ม--ลดจำนวน และ Encapsulation เพื่อควบคุมความถูกต้องของข้อมูล
