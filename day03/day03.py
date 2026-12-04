import random
import sys

choices = ["rock", "paper", "scissors"]

print("Hello! Welcome to my project of Day 3!")
print()
print("Let's play rock, paper and scissors!")
print("You can end the game by typing 'end'.")
print()

while True:
    player_choice = input("Choose one from above: ").strip().lower()
    print()

    if player_choice == "end":
        print("Bye!")
        sys.exit()

    while player_choice not in choices:
        player_choice = input("Choose rock, paper or scissors: ").strip().lower()

        if player_choice == "end":
            print("Bye!")
            sys.exit()

        print()

    computer_choice = random.choice(choices)

    print(f"Computer chose {computer_choice}.")

    if computer_choice == player_choice:
        print("It's a tie!")
        print()

    elif (
        computer_choice == "rock" and player_choice == "scissors" or 
        computer_choice == "paper" and player_choice == "rock" or
        computer_choice == "scissors" and player_choice == "paper"
    ): 
        print("Computer wins!")
        print()

    else:
        print("Player wins!")
        print()