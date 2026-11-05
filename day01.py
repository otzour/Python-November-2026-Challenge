import random

answer_correct = False
guesses = 0
print("Hello! Welcome to my project of Day 1!")

number = random.randint(1, 10)
answer = int(input("Guess a number in between 1 and 10: "))

while not answer_correct:
    if answer == number:
        guesses += 1
        print("Your answer is correct!")
        print(f"You got it right in {guesses} guesses!")
        answer_correct = True
    else:
        print("Your answer was wrong.")
        guesses += 1
        if answer < number:
            print("The number is bigger.")
        else:
            print("The number is smaller.")
        answer = int(input("Try again: "))