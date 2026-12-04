import os, time, random

print("Hello! Welcome to Day 16 challenge - A Memory Game!\n")

max_num = 999
points = 0

while True:
    number = random.randint(0, max_num)
    print(f"Memorize this number: {number:0{points + 3}d}")

    time.sleep(3)

    os.system("cls" if os.name == "nt" else "clear")

    print("Time's up!")
    while True:
        try:
            guess = int(input("Guess what the number was: "))
            break

        except ValueError:
            print("Enter an integer.\n")

    if guess == number:
        print("Your answer was correct!")

        points += 1
        print(f"Points: {points}.\n")

        max_num = max_num * 10 + 9

        print("Starting next round in 5 seconds...")
        time.sleep(5)
    else:
        print(f"Your answer was incorrect. Ended with {points} points. Exiting Game.")
        time.sleep(2)
        break