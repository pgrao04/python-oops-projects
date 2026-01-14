# Shopping Cart with Discounts

prices = [1200, 800, -100, 600]
total = 0

for price in prices:
    if price < 0:
        continue
    total += price

if total > 3000:
    discount = total * 0.2
elif total > 2000:
    discount = total * 0.1
else:
    discount = 0

final_amount = total - discount
print("Final bill:", final_amount)
