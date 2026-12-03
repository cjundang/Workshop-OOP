from database import Database
from repositories import ProductRepository

repo = ProductRepository(Database())
for p in repo.find_all():
    print(p.id, type(p).__name__, p.name, p.unit_price())
