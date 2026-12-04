from dotenv import load_dotenv
from openai import OpenAI, OpenAIError, AuthenticationError, APIConnectionError
import random, sys

load_dotenv()

try:
    client = OpenAI()

except OpenAIError:
    print("Could not initialize the OpenAI client. Check your API key.")
    sys.exit(1)

print("Hello! Welcome to my project of Day 10!")
print()

print("This is a short minigame which uses AI to interpret your answers.")
print("This means you can freely answer yes/no questions!")
print()

def send_to_ai(message):
    try:
        response = client.responses.create(
            model="gpt-6-luna",
            instructions="Classify the user's answer as a 'yes', 'no' or 'unclear'. Reply only with one of those answers.",
            input=message
        )
        return response.output_text.strip().lower()
    except AuthenticationError:
        print("Invalid API key. Check your API key.")
        sys.exit(1)
    except APIConnectionError:
        print("Could not connect to OpenAI. Check your internet connection.")
        sys.exit(1)
    except OpenAIError:
        print("An unexpected OpenAI error occurred.")
        sys.exit(1)

question = input("Let's begin! Do you want to play the game? ")
answer = send_to_ai(question)

if answer == "yes":
    print("Great! Let's begin!")

    question = input("Do you want to buy a lottery ticket? ")
    answer = send_to_ai(question)

    if answer == "yes":
        while True:
            try: 
                win_guess = int(input("Amazing! Guess a lottery winning number (between 1-10): "))

                if 1 <= win_guess <= 10:
                    break

                else:
                    print("Guess a number in between 1-10.")

            except ValueError:
                print("Guess a valid number.")

        winning_number = random.randint(1, 10)

        if win_guess == winning_number:
            print(f"Congratulations! You have just won $1,000,000 with the number {winning_number}!")

        else:
            print(f"You did not win it. The winning number was {winning_number}. Maybe next time!")
    elif answer == "no":
        print("Okay, no problem. Bye!")

    else:
        print("AI was not sure if you wanted to buy the lottery ticket.")

elif answer == "no":
    print("Okay, that's fine. Goodbye!")

else:
    print("AI was not sure of your answer.")
