# PROBLEM 5: Payment System (Polymorphism)

class Payment:
    def pay(self):
        pass

class CardPayment(Payment):
    def pay(self):
        print("Paid using Card")

class UPIPayment(Payment):
    def pay(self):
        print("Paid using UPI")


payments = [CardPayment(), UPIPayment()]

for payment in payments:
    payment.pay()
