from database import Database
from models import Beverage, Food
from repositories import ProductRepository

def seed_products(repo):
    for product in [
        Beverage("Americano (Regular)", 45),
        Beverage("Americano (Large)", 45, "Large"),
        Beverage("Cappuccino (Regular)", 60),
        Beverage("Matcha Latte (Large)", 65, "Large"),
        Food("Chocolate Cake", 75),
        Food("Croissant", 55),
        Food("Brownie", 50),
    ]:
        repo.save(product)

if __name__ == "__main__":
    db = Database()
    db.create_tables()
    repo = ProductRepository(db)
    seed_products(repo)
    for p in repo.find_all():
        print(p.id, type(p).__name__, p.name, p.unit_price())
