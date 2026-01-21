# PROBLEM 1: Bank Account System (Encapsulation + Methods)

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.balance


account = BankAccount(5000)
account.deposit(1000)
account.withdraw(2000)
print("Balance:", account.get_balance())
