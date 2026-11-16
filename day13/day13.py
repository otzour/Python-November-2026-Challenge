# Imports
from dotenv import load_dotenv
from openai import OpenAI
import time 

# Global variables
load_dotenv()

client = OpenAI()
yes_no_prompt="Classify the user's answer as a 'yes', 'no' or 'unclear'. Reply only with one of those answers."
inventory = []

# Functions
def send_to_ai(message, prompt):
    response = client.responses.create(
        model="gpt-6-luna",
        instructions=prompt,
        input=message
    )
    return response.output_text.strip().lower()

def ask_yes_no(question):
    while True:
        user_answer = input(question)
        ai_answer = send_to_ai(user_answer, yes_no_prompt)

        if ai_answer in ("yes", "no"):
            return ai_answer

        print("I did not understand that. Please try again.")

print("Hello! Welcome to my project of Day 13: The Haunted House!\n")

# The game begins here
print("It is a rainy night on the 13th of November in 2026...")
time.sleep(4)

print("You are walking the street and see a haunted house.\n")
time.sleep(3)

answer = ask_yes_no("Do you go there? ")

if answer == "yes":
    print("You walk towards the house...\n")
    time.sleep(4)

    for i in range(4):
        print("*stomp*\n")
        time.sleep(1)

    print("You reach the house.\n")
    time.sleep(2)

    answer = ask_yes_no("You see a flashlight on the ground. Do you pick it up? ")

    if answer == "yes":
        inventory.append("flashlight")

        print("Yout pick up the flashlight and try to turn it on...\n")
        time.sleep(2)

        print("*Flashlight flickers*\n")
        time.sleep(1)

        print("*Flashlight flickers*\n")
        time.sleep(0.5)

        print("*Flashlight turns on*\n")
        time.sleep(3)

        print("You shine the flashlight around and a key starts shining next to the doormat.\n")
        time.sleep(2)

        print("You figure the key is the key to the house.")
        time.sleep(4)

        answer = ask_yes_no("Do you pick up the key and open the door? ")

        if answer == "yes":
            print("You pick up the key and open the door...\n")
            time.sleep(2)

            print("*Door creaks*\n")
            time.sleep(3)

            print("You enter the hallway...\n")
            time.sleep(3)

            print("You hear a noise from the kitchen.\n")
            time.sleep(2)

            answer = ask_yes_no("Do you head to the kitchen? ")
            time.sleep(3)

            if answer == "yes":
                print("You walk to the kitchen and see a shadowy creature...\n")
                time.sleep(2)

                print("...but it somehow disappears into thin air\n")
                time.sleep(2)

