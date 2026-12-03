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

class Bakery(Product):
    def unit_price(self):
        return super().unit_price() + 5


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

class VIPDiscount(Discount):
    def calculate(self, amount):
        return amount * 0.20


class CafeApp:
    def __init__(self, root):
        self.root = root
        root.title("Smart Café v4.0")
        root.geometry("900x580")
        self.products = [
            Beverage("Americano (Regular)", 45),
            Beverage("Americano (Large)", 45, "Large"),
            Beverage("Cappuccino (Regular)", 60),
            Beverage("Matcha Latte (Large)", 65, "Large"),
            Food("Chocolate Cake", 75),
            Food("Croissant", 55),
            Bakery("Butter Bun", 50),
        ]
        self.discounts = {
            "Regular": RegularDiscount(),
            "Member": MemberDiscount(),
            "VIP": VIPDiscount(),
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
