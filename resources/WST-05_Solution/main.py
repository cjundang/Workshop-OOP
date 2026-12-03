import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from models import Order, RegularDiscount, MemberDiscount, VIPDiscount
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
