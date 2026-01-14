# ATM Withdrawal System

balance = 5000
attempts = 3

while attempts > 0 and balance > 0:
    withdraw = 2000  # assume input

    if withdraw <= balance:
        balance -= withdraw
        print("Withdrawal successful. Balance:", balance)
        break
    else:
        attempts -= 1
        print("Insufficient balance. Attempts left:", attempts)

if attempts == 0:
    print("Account blocked")
