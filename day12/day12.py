import json, sys, math
from pathlib import Path

json_file = Path(__file__).resolve().parent / "day12.json"

try: 
    with open(json_file, "r", encoding="utf-8") as file:
        expenses = json.load(file)
        
    if not isinstance(expenses, list):
        expenses = []

except (FileNotFoundError, json.JSONDecodeError):
    expenses = []

print("Hello! Welcome to my project of Day 12: An expense tracker!")
print("(Note: You must input price with decimal periods and without currency symbols.)\n")

print("Options:\n1. View Expenses\n2. Add Expense\n3. Remove Expense\n4. Show total\n5. Exit\n")

def save_expenses():
    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)

def list_expenses():
    if not expenses:
        print("No expenses.")
    for number, expense in enumerate(expenses, start=1):
        print(f"{number}. {expense['name']} - {expense['price']:.2f} €")
    print()

while True:
    try:
        action = int(input("Enter action: "))

        match action:
            case 1:
                list_expenses()
            case 2:
                name = input("Enter expense name: ").strip()

                if not name:
                    print("Name cannot be empty.\n")
                    continue

                price = float(input("Enter expense price: "))

                if price < 0 or not math.isfinite(price):
                    print("Enter a valid non-negative price.\n")
                    continue

                expenses.append({
                    "name": name,
                    "price": price
                })
                save_expenses()
                print("Expense saved!\n")
            case 3:
                if not expenses:
                    print("No expenses.\n")
                    continue

                list_expenses()
                removed_expense = int(input("Enter expense to remove: "))

                if 1 <= removed_expense <= len(expenses):
                    del expenses[removed_expense - 1]
                    save_expenses()
                    print("Expense removed!")
                else:
                    print("Invalid expense number.")
                print()
            case 4:
                total = 0

                for expense in expenses:
                    total += expense["price"]

                print(f"Total price: {total:.2f} €")
            case 5:
                sys.exit()

            case _:
                print("Invalid action.")

    except ValueError:
        print("Enter a valid number.\n")