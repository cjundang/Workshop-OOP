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
        if self._quantity < 20:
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
        root.geometry("680x480")
        self.products = [Product("Americano", 45),
                         Product("Cappuccino", 60),
                         Product("Matcha Latte", 65),
                         Product("Chocolate", 70)]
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
        ttk.Button(frame, text="Clear Customer",
                   command=self.clear_customer).pack(side="left")

    def clear_customer(self):
        self.customer_entry.delete(0, tk.END)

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
