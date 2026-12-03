class Product:
    def __init__(self, name, price):
        self.id = None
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

class VIPDiscount(Discount):
    def calculate(self, amount):
        return amount * 0.20

