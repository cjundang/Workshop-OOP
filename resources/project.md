# **Assignment: OOP GUI Application Development**

## **การพัฒนาโปรแกรมเชิงวัตถุร่วมกับ GUI และฐานข้อมูล SQLite**

**คะแนนเต็ม 50 คะแนน | จำนวนจุดตรวจ 25 จุด | จุดละ 2 คะแนน**

## **1. วัตถุประสงค์ (Learning Objectives)**

เมื่อทำงานชิ้นนี้เสร็จสิ้น ผู้เรียนสามารถ

- ประยุกต์ใช้หลักการ Object-Oriented Programming (OOP) ในการพัฒนาโปรแกรม
- ออกแบบ Graphical User Interface (GUI) ให้เหมาะสมกับลักษณะงานและกลุ่มผู้ใช้งาน
- ประยุกต์ใช้ Encapsulation, Inheritance, Polymorphism, Abstraction และ Composition
- เชื่อมต่อโปรแกรมกับฐานข้อมูล SQLite
- พัฒนาโปรแกรมโดยแบ่งโมดูลตามความรับผิดชอบ
- ออกแบบโปรแกรมที่มีความสวยงาม ใช้งานง่าย และสามารถทำงานได้จริง

## **2. โจทย์การพัฒนาโปรแกรม (Assignment)**

ให้นักศึกษานำโปรแกรม **Smart Café v5.0 มาใช้เป็น Code Template** สำหรับพัฒนาโปรแกรมประยุกต์ใหม่ โดยเปลี่ยนบริบทของระบบ (Application Domain) ให้แตกต่างจากระบบร้านกาแฟ

นักศึกษาสามารถนำโครงสร้างคลาส แนวคิดการจัดการรายการ การคำนวณราคา นโยบายส่วนลด การเชื่อมต่อฐานข้อมูล และ Repository Pattern จากโปรแกรมต้นแบบมาประยุกต์ใช้ได้

อย่างไรก็ตาม นักศึกษาต้องออกแบบข้อมูล คลาส กฎทางธุรกิจ รูปภาพ สีสัน และหน้าจอของโปรแกรมให้สอดคล้องกับระบบที่เลือก

**ห้ามพัฒนาระบบร้านกาแฟ หรือเปลี่ยนเพียงชื่อโปรแกรมและชื่อสินค้าโดยไม่ปรับเปลี่ยนองค์ประกอบอื่น**

## **3. ตัวอย่างหัวข้อโปรแกรม**

[全世界最美的書店落腳台灣，台灣版蔦屋書店TSUTAYA BOOKSTORE開幕！](https://images.openai.com/static-rsc-4/9uhb5M7IyVQhIDfOt538bAlozOzAOFDiZzsQJVdjpQMDONQ2_5jEDjvk6ICwMrGLXKFYhrStLNVC-NuihQodHx5HVPOhcz9GjhvsFWLCTTbh_Y-uIWV9QTTBwBB0SezmwDPxUYnoVLltfmptkEmaM0ZVUExblwq4Cy_ExhSuW9g?purpose=inline)

**01. Smart Bookstore**

ระบบจำหน่ายหนังสือและเครื่องเขียน

[Boutique LDLC Saint Nazaire Trignac - Magasin informatique, réparation et dépannage ordinateur](https://images.openai.com/static-rsc-4/IrZEIeGABsJ-L2wzGwTfpghSHUS2LH4mKhMgEifYo7JtMvRwB7zx_xIOoErUEO-x9vXthg_MS-SSzc-Z8MIx4oCF3rmypIFdgQTWEBFa-obzh__xrNA7O7xliJmD-lFLQ_NPyQZzsUEoKSkD_HXaMe1HHJtmdgschpfxkwR1tHc?purpose=inline)

**02. Computer Shop**

ระบบจำหน่ายอุปกรณ์คอมพิวเตอร์

[The Arc Cinema Great Yarmouth - All You SHOULD Know Before You Go 2026 (w/ Reviews & Photos)](https://images.openai.com/static-rsc-4/zzYBwBQFbSQat01H_-SSFMiUmI5XgtnKptf33p5f2aJRXtqcmoGEaYJtr2oEZ238sr2PBOA61d9KpOorYTJ5SE5jCd6O1frZxteqVTOteOBfLJNDUaBwDxKzikoarlEY9bKMvPTil9SITBlKWNsxiMP61qASfBQPGvMQeRaVAZg?purpose=inline)

**03. Cinema Ticket System**

ระบบจำหน่ายตั๋วภาพยนตร์

[Woof Gang Expands Retail Experience with Toys, Cosmetics and Celebratory Treats for Every Occasion](https://images.openai.com/static-rsc-4/KZ26CwBJhz6V24M4iimW5k2nXA__7CLr6_cjJ4fihqzn44rDITgfrGwYxQo1qk_q47-0cFCcXMJhTMAccoDksyg6ZO-Jv-WD-n-2-8lcTMGYqzmGTHkfDBgWGMxn2Qwjkm4dEKi5FM6Y1cFvUuWH_TSM9Dg0NBRa33vDZgYZkWM?purpose=inline)

**04. Smart Pet Shop**

ระบบจำหน่ายสินค้าเกี่ยวกับสัตว์เลี้ยง

[Store - Bure Shopping Centar](https://images.openai.com/static-rsc-4/QEnmKiol8Mt0z8AjcZYGqXPSA9Dyx1h4fK1U6qza77qe5xwHNvkTnmRDUig0Z2dqKpIWCHVqjWHl6-Mhmr2zhATuzaNqJRJa6-6w19SZ0WDfrzr0IdIhh8XPgnol02X7QyXXLTHy5SByCiMdpGwq79TgutHZVIgqdsW6ur7VSp8?purpose=inline)

**05. Sport Shop**

ระบบจำหน่ายอุปกรณ์กีฬา

[Floral Trends in 2024 - Flora Market](https://images.openai.com/static-rsc-4/j1gndGDA4HApAWc5D8VOVuQPS48UDDV_8Yd4V7llkgIwGjzxe2Cv0DK5jUic67Iz1EeZs4jqG3cWNCX95XBJhjHj07RzSQDMBgpaIM1FeT77zkvJ2n-IW3gpvCRbEYeqnKFW6lhgDkew9aeG8mM7oDliq3RumDCZ--XwCVlOfRI?purpose=inline)

**06. Flower Shop**

ระบบจำหน่ายดอกไม้และของขวัญ

[KeePer PRO SHOP × CAFE!N 跨界合作！  汽車美容與咖啡文化的完美結合，全新體驗登場！ - CarStuff 人車事](https://images.openai.com/static-rsc-4/Ui7HmLKAC3EPmYBYMfMGjB-1a7uCBDOGF4tTWfvYk0WP5TCN4iwdqSsMetmRy3o43AFEjtKsyx9h2aVQQopgKNOdhcuND4cK2pDgfn2T3GY02l0XTXlM4dcmwt5iGZNf66TCErGlCvCOO9j02Bjygf-oTjjx8t5LOFWp05AGGyg?purpose=inline)

**07. Car Care System**

ระบบเลือกบริการดูแลรถยนต์

[The differences between a Key Holder and a Store Manager](https://images.openai.com/static-rsc-4/_TkqlbnEk5GUf75wX17uX3MTxs29tMoXq8t_Sr_w2np-TVJQIEfX_yVWXAUCf6Ig1yBfxpyJjmq7yZtMMffwqtY_mn6KzZSOVQWwRHLcq-vqrYekPf3mT_-fF9bdBG2wiFtQWiK8Bw-vzfBEdfQc2iPBvuk20lASZhdS4RO6fAE?purpose=inline)

**08. Fashion Store**

ระบบจำหน่ายเสื้อผ้าและเครื่องแต่งกาย

[ZNTRX — Reality, Plugged In](https://images.openai.com/static-rsc-4/DCpBxmbIctFSdZ_ezdWvZLpvd5fsfQHP-4sIp5E--pd9CRAEdSlpQ5MXSUlJHSU5ZD8jCOmkra1H5HxdJpbhjuhpHahjjDRLvXSVxXm1TH57qfMktKWzjp82FZ0drduUiIfBSpSt1WpLIyIJUD_jhgy3eKoFRTCGse99au6rxKM?purpose=inline)

**09. Gaming Center**

ระบบเลือกแพ็กเกจและบริการเกม

[Coral Travel | Wola Park - EN](https://images.openai.com/static-rsc-4/w792duMpdWOJLqxv7VKPAN7rnzInqLcS_ouPQQXF_mmj-CivWMDBZ6vQp93V_let_ostr2mWGSuals68fSZZ0mFT8BezJjF1vXGJCN-m4e-o20GkE1KN9rvais8AkaHpotp1bCy77KP0mXu2OlunKp3hQP6pcYJ4W7xi9DF_UBE?purpose=inline)

**10. Travel Booking System**

ระบบเลือกและจองแพ็กเกจท่องเที่ยว

นักศึกษาสามารถกำหนดหัวข้ออื่นนอกเหนือจากตัวอย่างได้ โดยต้องมีความซับซ้อนของระบบไม่น้อยกว่าโปรแกรมต้นแบบ

## **4. ข้อกำหนดด้านเทคโนโลยี (Technical Requirements)**

| องค์ประกอบ           | ข้อกำหนด                                |
| -------------------- | --------------------------------------- |
| Programming Language | Python 3                                |
| Programming Paradigm | Object-Oriented Programming             |
| GUI Framework        | Tkinter / ttk                           |
| Database             | SQLite                                  |
| Database Library     | sqlite3                                 |
| Image Format         | PNG, JPG หรือ JPEG                      |
| Image Processing     | Tkinter PhotoImage หรือ Pillow          |
| Architecture         | Modular / Layered Architecture          |
| Design Pattern       | Repository Pattern และ Strategy Pattern |
| Execution            | สามารถรันโปรแกรมผ่าน `main.py`          |

## **5. ข้อกำหนดด้านการออกแบบ GUI**

นักศึกษาต้องออกแบบหน้าจอใหม่ให้มีเอกลักษณ์เฉพาะของระบบ โดยเน้นความสวยงาม ความสอดคล้องขององค์ประกอบ และประสบการณ์ของผู้ใช้งาน

### **5.1 องค์ประกอบหน้าจอ**

ตัวอย่างแนวทางการออกแบบ GUI สำหรับระบบ Smart Bookstore ไม่ใช่ภาพหน้าจอจากโปรแกรมจริง

### **5.2 ข้อกำหนดด้าน Visual Design**

| องค์ประกอบ         | ข้อกำหนดขั้นต่ำ                                 |
| ------------------ | ----------------------------------------------- |
| Application Title  | มีชื่อโปรแกรมที่ชัดเจน                          |
| Color Palette      | กำหนดชุดสีหลักอย่างน้อย 3 สีที่สอดคล้องกัน      |
| Typography         | กำหนดขนาดและรูปแบบตัวอักษรอย่างเหมาะสม          |
| Layout             | จัดวางองค์ประกอบอย่างเป็นระเบียบ                |
| Product Images     | สินค้าหรือบริการทุกประเภทต้องมีภาพประกอบ        |
| Image Button       | ปุ่มเลือกสินค้าแสดงทั้งรูปภาพและข้อความ         |
| Action Buttons     | ปุ่มคำสั่งหลักแสดงข้อความร่วมกับไอคอนหรือรูปภาพ |
| Data Table         | แสดงข้อมูลเป็นตารางที่อ่านง่าย                  |
| Feedback           | มีข้อความแจ้งสถานะและผลการทำงาน                 |
| Visual Consistency | สี รูปภาพ ปุ่ม และตัวอักษรมีรูปแบบสอดคล้องกัน   |

### **5.3 ตัวอย่างปุ่มที่ประกอบด้วยรูปภาพและข้อความ**

[Mike Murach & Assoc. Murach's Python Programming, 2nd Edition - Micro Center](https://images.openai.com/static-rsc-4/ZJRt-KMpOoirWlqIRnD48Ev4hXRAyHJGdg19YGp9veDwd46mgZ3F0Lm_7Xy-inEEcz8qIElkqVYD_Vy3KT8Jggcl9OK8nGHte5PM8ZnwU8DT1pkrqI5ARrEIeYHAeM-N9fG33ZtzQtT_EwDF2FZpL9_r8DWFWqgEnCkrbzbxx7w?purpose=inline)

Python Book

350 บาท

\+ Add Product

[DELUX | GAMING DEVICE | ERGONOMIC MOUSE AND KEYBOARD | OFFICE DEVICE](https://images.openai.com/static-rsc-4/SOFlaM6leHRKOgf9ff36vWVxDZJB9H-gRYIZZ5fSElu0bm_aWCHUiU62FttpZIo_W34K4sje75SHJM9-FeIugo9n14wVyRsF7zFR86FGta9cjDTjicl03Id7taA4G0D2Alo2rDmdrZ4OX2255laY4If7OUx_z-k4RySdwEvnwr8?purpose=inline)

Wireless Mouse

450 บาท

\+ Add Product

[Soccer ball](https://images.openai.com/static-rsc-4/VkXoXhS3ERQz2WQ5vxC1w9qqXWsRP1GgXWc1JMfWKC4ELVQKeiNf1qucDimvCWAQucEJSjlV4xAk3TzASn9MNPIOdWFTIgGlgveGH4Q4_F7PU65x36mXEel7qC7E7AEpIrks3FCnX7UOFLuH6li9Z5TVana1P3dHneTFbrN5nrmKezk_w9G1yidQOOOWjY22?purpose=inline)

Football

590 บาท

\+ Add Product

ตัวอย่างการปรับ Code Template เพื่อให้ปุ่มแสดงทั้งภาพและข้อความ โดยใช้ Pillow

```
from tkinter import ttkfrom PIL import Image, ImageTkimage = Image.open("assets/products/python.png")image = image.resize((100, 100))photo = ImageTk.PhotoImage(image)button = ttk.Button(    parent,    text="Python Book\n350 Baht",    image=photo,    compound="top",    command=lambda: self.add_product(product))button.image = photobutton.pack(padx=5, pady=5)
```

ผู้เรียนต้องประยุกต์ใช้โค้ดนี้กับโครงสร้างคลาสและรายการสินค้าของตนเอง โดยกำหนด `parent` และ `product` ให้เหมาะสม และเก็บ reference ของรูปภาพเพื่อป้องกันภาพหายจากหน้าจอ

## **6. ข้อกำหนดด้าน Functional Features**

ระบบที่พัฒนาต้องมีความสามารถขั้นต่ำดังนี้

| ID  | Feature               | ข้อกำหนด                                                  |
| --- | --------------------- | --------------------------------------------------------- |
| F01 | Product Catalog       | มีสินค้าหรือบริการอย่างน้อย 8 รายการ                      |
| F02 | Product Category      | มีสินค้าหรือบริการอย่างน้อย 2 ประเภท                      |
| F03 | Customer Information  | สามารถระบุชื่อผู้ใช้บริการ                                |
| F04 | Customer Type         | มีประเภทลูกค้าอย่างน้อย 3 ประเภท                          |
| F05 | Add Item              | เพิ่มรายการผ่านปุ่มภาพและข้อความ                          |
| F06 | Quantity Management   | เพิ่มจำนวนอัตโนมัติเมื่อเลือกรายการซ้ำ                    |
| F07 | Remove Item           | ลบรายการที่เลือกได้                                       |
| F08 | Reset Order           | ล้างรายการทั้งหมดได้                                      |
| F09 | Dynamic Pricing       | มีเงื่อนไขการคำนวณราคาที่แตกต่างกันตามประเภทหรือคุณสมบัติ |
| F10 | Discount Policy       | มีนโยบายส่วนลดตามประเภทลูกค้า                             |
| F11 | Automatic Calculation | คำนวณยอดรวม ส่วนลด และยอดสุทธิอัตโนมัติ                   |
| F12 | Checkout              | ยืนยันและบันทึกธุรกรรม                                    |
| F13 | History               | เรียกดูประวัติธุรกรรมย้อนหลัง                             |
| F14 | Database              | จัดเก็บข้อมูลใน SQLite อย่างน้อย 3 ตาราง                  |
| F15 | Validation            | ตรวจสอบข้อมูลและแจ้งเตือนข้อผิดพลาด                       |

## **7. ข้อกำหนดด้านโครงสร้างโปรแกรม**

ให้นักศึกษาใช้โครงสร้างโปรแกรม Smart Café เป็นต้นแบบ โดยแยกไฟล์ตามหน้าที่อย่างชัดเจน

```
StudentProject/
│
├── main.py
├── models.py
├── database.py
├── repositories.py
├── seed.py
├── requirements.txt
├── README.md
│
├── application.db
│
├── assets/
│   ├── products/
│   │   ├── product01.png
│   │   ├── product02.png
│   │   ├── product03.png
│   │   └── ...
│   │
│   ├── icons/
│   │   ├── checkout.png
│   │   ├── remove.png
│   │   ├── reset.png
│   │   └── history.png
│   │
│   └── logo.png
│
└── screenshots/
    ├── 01_main.png
    ├── 02_order.png
    ├── 03_checkout.png
    └── 04_history.png
```

| File               | หน้าที่                         |
| ------------------ | ------------------------------- |
| `main.py`          | ออกแบบ GUI และควบคุมการทำงาน    |
| `models.py`        | กำหนดคลาสและ Business Logic     |
| `database.py`      | เชื่อมต่อและสร้างฐานข้อมูล      |
| `repositories.py`  | จัดการการบันทึกและเรียกดูข้อมูล |
| `seed.py`          | สร้างข้อมูลเริ่มต้น             |
| `requirements.txt` | ระบุ Library ที่จำเป็น          |
| `README.md`        | อธิบายโปรแกรมและวิธีติดตั้ง     |
| `assets/`          | จัดเก็บภาพและไอคอน              |
| `screenshots/`     | จัดเก็บภาพหน้าจอผลการทำงาน      |

นักศึกษาสามารถเปลี่ยนชื่อคลาส ตาราง และไฟล์ฐานข้อมูลให้สอดคล้องกับบริบทของระบบที่เลือกได้

## **8. เกณฑ์การตรวจให้คะแนน (Assessment Rubric)**

กำหนดจุดตรวจทั้งหมด **25 จุด จุดละ 2 คะแนน รวม 50 คะแนน** แบ่งออกเป็น 5 หมวด หมวดละ 10 คะแนน

คะแนนเต็ม

# **50 คะแนน**

จำนวนจุดตรวจ

# **25 จุด**

คะแนนต่อจุด

# **2 คะแนน**

Application Design

10

Object-Oriented Programming

10

GUI & Visual Design

10

Functional Features

10

Database & Deliverables

10

### **หมวด A: Application Design — 10 คะแนน**

| จุดตรวจ | รายการตรวจ                                                       | คะแนน  |
| ------- | ---------------------------------------------------------------- | ------ |
| 1       | กำหนดหัวข้อระบบใหม่ที่ไม่ใช่ร้านกาแฟ มีวัตถุประสงค์ชัดเจน        | 2      |
| 2       | ออกแบบคลาส ชื่อข้อมูล และ Business Logic ให้สอดคล้องกับบริบทใหม่ | 2      |
| 3       | มีสินค้าหรือบริการอย่างน้อย 8 รายการ และอย่างน้อย 2 ประเภท       | 2      |
| 4       | มีประเภทลูกค้าอย่างน้อย 3 ประเภท พร้อมเงื่อนไขส่วนลด             | 2      |
| 5       | แบ่งโครงสร้างโปรแกรมเป็นโมดูลตามความรับผิดชอบ                    | 2      |
|         | **รวม**                                                          | **10** |

### **หมวด B: Object-Oriented Programming — 10 คะแนน**

| จุดตรวจ | รายการตรวจ                                                 | คะแนน  |
| ------- | ---------------------------------------------------------- | ------ |
| 6       | ใช้ Class และ Object เพื่อแทนองค์ประกอบของระบบอย่างเหมาะสม | 2      |
| 7       | ใช้ Encapsulation เพื่อควบคุมการเข้าถึงและแก้ไขข้อมูล      | 2      |
| 8       | ใช้ Inheritance โดยมีคลาสแม่และคลาสลูกอย่างน้อย 2 คลาส     | 2      |
| 9       | ใช้ Abstraction และ Polymorphism ในการคำนวณราคาหรือส่วนลด  | 2      |
| 10      | ใช้ Composition ในการจัดการคำสั่งซื้อหรือรายการบริการ      | 2      |
|         | **รวม**                                                    | **10** |

### **หมวด C: GUI & Visual Design — 10 คะแนน**

| จุดตรวจ | รายการตรวจ                                                                         | คะแนน  |
| ------- | ---------------------------------------------------------------------------------- | ------ |
| 11      | ออกแบบหน้าจอใหม่ มี Layout และองค์ประกอบที่เหมาะสม ไม่คัดลอกหน้าจอเดิมทั้งหมด      | 2      |
| 12      | ออกแบบชุดสีอย่างน้อย 3 สี ตัวอักษร และความสอดคล้องทางสายตา                         | 2      |
| 13      | มีภาพประกอบสินค้าหรือบริการครบทุก 8 รายการขึ้นไป                                   | 2      |
| 14      | ปุ่มเลือกสินค้าและปุ่มคำสั่งหลักแสดงทั้งภาพหรือไอคอนร่วมกับข้อความ                 | 2      |
| 15      | จัดวางตาราง ปุ่ม ข้อความ และองค์ประกอบต่าง ๆ อย่างเป็นระเบียบ ไม่ซ้อนทับหรือตัดขอบ | 2      |
|         | **รวม**                                                                            | **10** |

### **หมวด D: Functional Features — 10 คะแนน**

| จุดตรวจ | รายการตรวจ                                                     | คะแนน  |
| ------- | -------------------------------------------------------------- | ------ |
| 16      | เพิ่มรายการและเพิ่มจำนวนอัตโนมัติเมื่อเลือกรายการซ้ำได้ถูกต้อง | 2      |
| 17      | ลบรายการที่เลือกและล้างรายการทั้งหมดได้                        | 2      |
| 18      | คำนวณราคาต่อรายการและยอดรวมตามเงื่อนไขของระบบได้ถูกต้อง        | 2      |
| 19      | คำนวณส่วนลดและยอดสุทธิอัตโนมัติเมื่อเปลี่ยนประเภทลูกค้า        | 2      |
| 20      | Checkout ได้จริง มีการตรวจสอบคำสั่งซื้อว่าง และแจ้งผลการทำงาน  | 2      |
|         | **รวม**                                                        | **10** |

### **หมวด E: Database & Deliverables — 10 คะแนน**

| จุดตรวจ | รายการตรวจ                                                                | คะแนน  |
| ------- | ------------------------------------------------------------------------- | ------ |
| 21      | ใช้ SQLite อย่างน้อย 3 ตาราง พร้อม Primary Key และ Foreign Key ที่เหมาะสม | 2      |
| 22      | ใช้ Repository Pattern เพื่ออ่านข้อมูลสินค้าและบันทึกธุรกรรม              | 2      |
| 23      | เรียกดูประวัติธุรกรรมได้ และข้อมูลยังคงอยู่หลังปิดและเปิดโปรแกรมใหม่      | 2      |
| 24      | ส่งภาพหน้าจอครบตามที่กำหนด และแสดงผลการทำงานจริง                          | 2      |
| 25      | ส่ง ZIP ครบถ้วน มี Source Code, Assets, README และสามารถติดตั้งและรันได้  | 2      |
|         | **รวม**                                                                   | **10** |

### **8.1 ระดับการให้คะแนนในแต่ละจุดตรวจ**

| คะแนน | ระดับ            | คำอธิบาย                                         |
| ----- | ---------------- | ------------------------------------------------ |
| 2     | Complete         | มีองค์ประกอบครบถ้วน ทำงานถูกต้องตามข้อกำหนด      |
| 1     | Partial          | มีองค์ประกอบบางส่วน หรือทำงานได้แต่ยังไม่สมบูรณ์ |
| 0     | Missing / Failed | ไม่มีองค์ประกอบดังกล่าว หรือไม่สามารถทำงานได้    |

### **8.2 แบบประเมินตนเองก่อนส่งงาน**

นักศึกษาสามารถใช้แบบตรวจสอบนี้เพื่อประเมินความสมบูรณ์ของโปรแกรมก่อนส่ง

คะแนนประเมินตนเอง

# **0 / 50**

# **0%**

**A. Application Design**

0/10

1\. หัวข้อใหม่ ไม่ใช่ร้านกาแฟ

012

2\. คลาสและ Business Logic ใหม่

012

3\. สินค้า 8 รายการ / 2 ประเภท

012

4\. ลูกค้า 3 ประเภท

012

5\. โครงสร้างแบบ Modular

012

**B. Object-Oriented Programming**

0/10

6\. Class and Object

012

7\. Encapsulation

012

8\. Inheritance

012

9\. Abstraction and Polymorphism

012

10\. Composition

012

**C. GUI & Visual Design**

0/10

11\. ออกแบบ Layout ใหม่

012

12\. ชุดสีและตัวอักษร

012

13\. ภาพประกอบสินค้าครบ

012

14\. ปุ่มภาพร่วมกับข้อความ

012

15\. การจัดวางหน้าจอ

012

**D. Functional Features**

0/10

16\. เพิ่มรายการและจำนวน

012

17\. Remove และ Reset

012

18\. คำนวณราคาและยอดรวม

012

19\. ส่วนลดและยอดสุทธิ

012

20\. Checkout และ Validation

012

**E. Database & Deliverables**

0/10

21\. SQLite 3 ตาราง

012

22\. Repository Pattern

012

23\. History และ Persistence

012

24\. ภาพหน้าจอครบ

012

25\. ZIP และ README

012

**คะแนนรวม**

# **0 / 50**

&#x20;คัดลอกผลการประเมินเริ่มประเมินใหม่

## **9. สิ่งที่ต้องส่ง (Deliverables)**

นักศึกษาต้องส่งงาน 2 ส่วน ได้แก่ ภาพหน้าจอโปรแกรม และไฟล์ Source Code แบบ ZIP

### **ส่วนที่ 1: ภาพหน้าจอโปรแกรม (Screenshots)**

กำหนดให้ส่งภาพหน้าจออย่างน้อย 4 ภาพ

Screenshot 01

**Main Screen**

แสดงหน้าจอหลัก สีสัน ภาพสินค้า และปุ่มต่าง ๆ

Screenshot 02

**Order Screen**

แสดงการเลือกสินค้า จำนวน ราคา และส่วนลด

Screenshot 03

**Checkout Screen**

แสดงผลการบันทึกธุรกรรมสำเร็จ

Screenshot 04

**History Screen**

แสดงข้อมูลประวัติธุรกรรมจากฐานข้อมูล

ภาพทั้งหมดต้องเป็นภาพที่บันทึกจากการรันโปรแกรมจริง ไม่ใช่ภาพ Mockup หรือภาพที่สร้างขึ้นด้วย Generative AI

### **ส่วนที่ 2: Source Code (ZIP File)**

ไฟล์ ZIP ต้องประกอบด้วย Source Code ทั้งหมด ไฟล์รูปภาพและไอคอน ไฟล์ฐานข้อมูลหรือกลไกสร้างฐานข้อมูลอัตโนมัติ ไฟล์ README และภาพหน้าจอทั้ง 4 ภาพ

กำหนดรูปแบบชื่อไฟล์ดังนี้

```
StudentID_ProjectName.zip
```

ตัวอย่าง

```
67123456_SmartBookstore.zip
```

ภายใน `README.md` ต้องระบุชื่อโครงการ ชื่อและรหัสนักศึกษา รายละเอียดระบบ คุณสมบัติหลัก Library ที่ใช้ วิธีติดตั้ง วิธีรันโปรแกรม และแหล่งที่มาของภาพประกอบ

ตัวอย่างคำสั่งติดตั้งและรันโปรแกรม

```
pip install -r requirements.txt

python main.py
```

## **10. เงื่อนไขการส่งงาน**

- อนุญาตให้นำ Source Code ของ Smart Café v5.0 มาใช้เป็นต้นแบบ
- อนุญาตให้ใช้ Generative AI ช่วยพัฒนาโค้ด ออกแบบ GUI และสร้างภาพประกอบสินค้า
- นักศึกษาต้องสามารถอธิบายโครงสร้างคลาสและการทำงานของโปรแกรมที่ตนเองส่งได้
- ห้ามส่งโปรแกรมร้านกาแฟเดิม หรือเปลี่ยนเฉพาะชื่อโปรแกรมโดยไม่มีการออกแบบใหม่
- รูปภาพทั้งหมดต้องจัดเก็บภายในโครงการ ไม่อ้างอิง Absolute Path จากเครื่องของผู้พัฒนา
- โปรแกรมต้องสามารถรันได้โดยไม่จำเป็นต้องเชื่อมต่ออินเทอร์เน็ต หลังจากติดตั้ง Library ที่จำเป็นแล้ว
- ต้องตรวจสอบว่าไฟล์ ZIP สามารถแตกไฟล์และรันโปรแกรมได้ก่อนส่ง
- คะแนนจะพิจารณาจากความสามารถในการทำงานจริงตามจุดตรวจทั้ง 25 จุด ไม่ใช่จากความสวยงามเพียงอย่างเดียว

## **11. สรุปสัดส่วนคะแนน**

| หมวดการประเมิน                 | จุดตรวจ | คะแนน  | สัดส่วน  |
| ------------------------------ | ------- | ------ | -------- |
| A. Application Design          | 5       | 10     | 20%      |
| B. Object-Oriented Programming | 5       | 10     | 20%      |
| C. GUI & Visual Design         | 5       | 10     | 20%      |
| D. Functional Features         | 5       | 10     | 20%      |
| E. Database & Deliverables     | 5       | 10     | 20%      |
| **รวม**                        | **25**  | **50** | **100%** |

**หมายเหตุสำหรับผู้สอน:** ข้อกำหนดเพิ่มเติมที่กำหนดขึ้นสำหรับงานชิ้นนี้ ได้แก่ สินค้าขั้นต่ำ 8 รายการ ชุดสีอย่างน้อย 3 สี ประเภทลูกค้า 3 ประเภท และภาพหน้าจอ 4 ภาพ เพื่อให้ผู้เรียนมีมาตรฐานการพัฒนาและการส่งงานที่สามารถตรวจสอบได้เท่าเทียมกัน โดยยังรักษาโครงสร้างหลักของ Smart Café v5.0 ไว้ ส่วนวันกำหนดส่ง การหักคะแนนส่งล่าช้า และเงื่อนไขกรณีงานซ้ำกัน ยังไม่ได้กำหนดในโจทย์นี้
