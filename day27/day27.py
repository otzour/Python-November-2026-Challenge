attempts = 3

print("\nHello! Welcome to Day 27 challenge! - A PIN-Code Simulator!\n")

while True:
    pin_code = input("Set PIN-Code: ")

    if len(pin_code) == 4 and pin_code.isascii() and pin_code.isdigit():
        break
    else:
        print("Invalid PIN-Code. PIN-Code must be exactly 4 digits long.\n")

print("PIN-Code set.\n")

while attempts > 0:
    pin_guess = input("Enter PIN-Code: ")

    if pin_guess == pin_code:
        print("PIN-Code correct. Access granted.\n")
        break
    else:
        attempts -= 1

        print(f"PIN-Code incorrect. {attempts} attempts left.\n")

if attempts == 0:
    print("Access denied.\n")