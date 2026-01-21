# PROBLEM 4: Inventory Management System (State Handling)

class Product:
    def __init__(self, name, stock):
        self.name = name
        self.stock = stock

    def purchase(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
            print("Purchase successful")
        else:
            print("Not enough stock")

    def get_stock(self):
        return self.stock


item = Product("Laptop", 10)
item.purchase(3)
print("Remaining stock:", item.get_stock())
