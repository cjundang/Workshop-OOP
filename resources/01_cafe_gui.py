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
        self.root.title("My Coffee House")
        self.root.geometry("600x400")

        self.products = [
            Product("Americano", 45),
            Product("Cappuccino", 60),
            Product("Matcha Latte", 65),
            Product("Chocolate", 70),
        ]
        self.build_header()
        self.build_customer()
        self.build_menu()
        self.status = tk.Label(self.root, text="Ready to select a drink")
        self.status.pack(pady=10)
        tk.Button(self.root, text="Clear",
                  command=self.clear_customer).pack(pady=5)

    def build_header(self):
        header = tk.Frame(self.root, bg="#345B52")
        header.pack(fill="x")
        tk.Label(header, text="MY COFFEE HOUSE", bg="#345B52",
                 fg="white", font=("Arial", 22, "bold")).pack(pady=12)
        tk.Label(header, text="Welcome to our coffee shop",
                 bg="#345B52", fg="white").pack(pady=(0, 8))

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


    def clear_customer(self):
        self.customer_entry.delete(0, tk.END)
        self.status.config(text="Ready to select a drink")


if __name__ == "__main__":
    root = tk.Tk()
    app = CafeApp(root)
    root.mainloop()
