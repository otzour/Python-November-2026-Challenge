print("Hello! Welcome to my project of Day 8: A unit converter!")
print()

print("You can convert in between:")
print("1. Kilometers and Miles")
print("2. Celsius and Fahrenheit")
print("3. Kilograms and Pounds")
print()

while True:
    choice = input("Select unit pair: ")

    try:
        choice = int(choice)
    
    except ValueError:
        print("Acceptable values: 1 / 2 / 3.")
        continue

    if choice == 1:
        print("1. Kilometers | 2. Miles")
        break
    elif choice == 2:
        print("1. Celsius | 2. Fahrenheit")
        break
    elif choice == 3:
        print("1. Kilograms | 2. Pounds")
        break
    else:
        print("Acceptable values: 1 / 2 / 3.")
        
print()

while True:
    choice2 = input("Enter source unit: ")

    try:
        choice2 = int(choice2)

    except ValueError:
        print("Acceptable values: 1 / 2.")
        continue

    if choice2 == 1 or choice2 == 2:
        break

    else:
        print("Acceptable values: 1 / 2.")

    print()

while True:
    number = input("Enter number: ")

    try:
        number = float(number)
        break
    
    except ValueError:
        print("Acceptable values: integers and decimals.")

if choice2 == 1:
    match choice:
        case 1:
            result = number * 0.621371
            unit = "mi"
        case 2:
            result = (number * 1.8) + 32
            unit = "°F"
        case 3:
            result = number * 2.20462262
            unit = "lbs"

elif choice2 == 2:
    match choice:
        case 1:
            result = number / 0.621371
            unit = "km"
        case 2:
            result = (number - 32) / 1.8
            unit = "°C"
        case 3:
            result = number * 0.45359237
            unit = "kg"

print(f"Result: {result:.2f} {unit}")