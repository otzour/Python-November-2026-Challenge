import random

fruits = ["Banana", "Apple", "Mango", "Orange", "Pear"]

print("Hello! Welcome to Day 14 challenge, A Fruit Slot Machine! (exit by writing 'exit')\n")

while True:
    if input("Spin the machine: ").strip().lower() == "exit":
        break

    print()
    fruit1 = random.choice(fruits)
    fruit2 = random.choice(fruits)
    fruit3 = random.choice(fruits)

    print(f"{fruit1} | {fruit2} | {fruit3}\n")

    if fruit1 == fruit2 == fruit3:
        print("Jackpot, all three match!") 

    elif len(set([fruit1, fruit2, fruit3])) == 2:
        print("Small win, two match!")

    else:
        print("None match. Spin again!")

    print("-" * 20)