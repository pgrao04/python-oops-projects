# Problem 1: Salary Tax Calculator

monthly_salary = 50000

yearly_salary = monthly_salary * 12

if yearly_salary > 500000:
    tax = yearly_salary * 0.10
else:
    tax = 0

in_hand = yearly_salary - tax

print("Yearly Salary:", yearly_salary)
print("Tax:", tax)
print("In-hand:", in_hand)
