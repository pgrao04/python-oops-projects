# Inventory Management System

stock = 10

while stock > 0:
    purchase = 3  # assume input

    if purchase <= stock:
        stock -= purchase
        print("Purchase successful. Stock left:", stock)
    else:
        print("Not enough stock")
        break

print("Inventory empty or stopped")
