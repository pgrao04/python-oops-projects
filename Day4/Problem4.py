# Problem 4: Shopping Cart Discount System

cart_total = 4500

if cart_total > 5000:
    discount = cart_total * 0.20
elif cart_total > 3000:
    discount = cart_total * 0.10
else:
    discount = 0

final_price = cart_total - discount
print("Final Price:", final_price)
