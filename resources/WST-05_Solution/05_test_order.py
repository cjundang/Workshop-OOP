from database import Database
from repositories import ProductRepository, OrderRepository
from models import Order, MemberDiscount

db = Database()
products = ProductRepository(db).find_all()
menu = {p.name: p for p in products}
order = Order()
order.add_product(menu["Americano (Large)"])
order.add_product(menu["Americano (Large)"])
order.add_product(menu["Chocolate Cake"])
repo = OrderRepository(db)
oid = repo.save(order, "Demo", "Member", MemberDiscount())
print("Saved order:", oid)
print(repo.history()[0])
