# Multi-User Login Validation System

users = ["admin", "manager", "intern"]
password = "1234"
attempts = 3
username = "admin"  # assume input

if username in users:
    while attempts > 0:
        entered_password = "1234"  # assume input

        if entered_password == password:
            print("Login successful")
            break
        else:
            attempts -= 1
            print("Wrong password. Attempts left:", attempts)
else:
    print("User not found")
