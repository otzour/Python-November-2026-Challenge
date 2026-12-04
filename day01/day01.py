import random

answer_correct = False
guesses = 0
print("Hello! Welcome to my project of Day 1!")

number = random.randint(1, 10)

while True:
    try:
        answer = int(input("Guess a number between 1 and 10: "))
        if 1 <= answer <= 10:
            break
        print("Please enter a number between 1 and 10.")
    except ValueError:
        print("Enter a number.")

while not answer_correct:
    guesses += 1

    if answer == number: 
        print("Your answer is correct!")
        print(f"You got it right in {guesses} guesses!")
        answer_correct = True
    else:
        print("Your answer was wrong.") 
        if answer < number:
            print("The number is higher.")
        else:
            print("The number is lower.")
        while True:
            try:
                answer = int(input("Try again: "))
                if 1 <= answer <= 10:
                    break
                print("Please enter a number between 1 and 10.")
            except ValueError:
                print("Enter a number.")