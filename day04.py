operators = ["+", "-", "*", "/"]

print("Hello! Welcome to my project of Day 4!")
print()

print("This is a four-function calculator.")
print("It has the basic operators: +, -, * and /.")
print("The numbers can also include decimals.")
print()

while True:
    try:
        num1 = float(input("Enter the first number: ").strip())
        break
    except ValueError:
        print("Enter a whole number or a decimal.")

operator = input("Enter operator: ").strip()

while operator not in operators:
    print(f"Operator: '{operator}' is not supported or doesn't exist.")
    operator = input("Enter operator: ").strip()

while True:
    try:
        num2 = float(input("Enter the second number: ").strip())
        break
    except ValueError:
        print("Enter a whole number or a decimal.")

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 == 0:
        result = "Division by zero is undefined"
    else:
        result = num1 / num2

if isinstance(result, float):
    if result.is_integer():
        result = int(result)
print(result)