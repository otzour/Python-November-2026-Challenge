import random

print("Hello! Welcome to my project of Day 6!")
print()

print("This is a dice-roller!")
print()

while True:
    input("Press Enter to roll the dice. ")

    dice_roll = random.randint(1, 6)

    print()
    print(f"You rolled {dice_roll}!")

    question = input("Roll again? ('no' for stopping)? ").lower()
    print()

    if question == "no":
        break