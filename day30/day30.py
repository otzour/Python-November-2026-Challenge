import subprocess, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent

day05b = root / "day05" / "day05bonus.py"
day08 = root / "day08" / "day08.py"
day28 = root / "day28" / "day28.py"

acceptable_values = [1, 2, 3, 4, 5, 8, 28]

print("\nHello! Welcome to Day 30 challenge - A Mini Project Launcher!")
print("(Typing either the day number or a number from 1 - 4 works. 'exit' also works for exiting).\n")

while True:
    print("1. Day 5 Bonus | Cylinder Volume Calculator")
    print("2. Day 8 | Unit Converter")
    print("3. Day 28 | AI Random Story Generator")
    print("4. Exit\n")

    choice = input("Enter a number or type 'exit': ").strip().lower()

    if choice == 'exit':
        break

    try:
        choice = int(choice)
        if choice not in acceptable_values:
            raise ValueError
    except ValueError:
        print("Invalid input. Enter an integer in the range 1 - 4, day number or 'exit'.\n")
        continue

    match choice:
        case 1 | 5:
            print()
            subprocess.run([sys.executable, day05b], cwd=day05b.parent)
            print()
        case 2 | 8:
            print()
            subprocess.run([sys.executable, day08], cwd=day08.parent)
            print()
        case 3 | 28:
            subprocess.run([sys.executable, day28], cwd=day28.parent)
            print()
        case 4:
            break