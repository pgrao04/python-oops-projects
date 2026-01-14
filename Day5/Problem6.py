# Password Strength Validator

attempts = 3

while attempts > 0:
    password = "pass123"  # assume input

    if len(password) < 6:
        print("Password too short")
    elif not any(char.isdigit() for char in password):
        print("Must contain a number")
    else:
        print("Strong password")
        break

    attempts -= 1
