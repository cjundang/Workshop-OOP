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
        if self._quantity < 20:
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
        root.geometry("820x560")
        self.products = [Product("Americano", 45),
                         Product("Cappuccino", 60),
                         Product("Matcha Latte", 65),
                         Product("Chocolate Cake", 75),
                         Product("Croissant", 55),
                         Product("Mocha", 70),
                         Product("Brownie", 65),
                         Product("Lemon Tea", 50)]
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
        ttk.Button(panel, text="Remove Selected", command=self.remove_selected).pack(side="left")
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
