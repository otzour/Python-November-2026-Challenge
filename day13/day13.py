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

def display_text(text, sleep):
    print(text)
    time.sleep(sleep)

print("Hello! Welcome to my project of Day 13: The Haunted House!\n")

# The game begins here
display_text("It is a rainy night on the 13th of November in 2026...", 2)
display_text("You are walking the street and see a haunted house.\n", 3)

answer = ask_yes_no("Do you go there? ")

if answer == "yes":
    display_text("You walk towards the house...\n", 4)

    for _ in range(4):
        display_text("*stomp*\n", 1)

    display_text("You reach the house.\n", 2)

    answer = ask_yes_no("You see a flashlight on the ground. Do you pick it up? ")

    if answer == "yes":
        inventory.append("flashlight")

        print("You pick up the flashlight and try to turn it on...\n")

        for i in range(3):
            time.sleep(i)
            print("*Flashlight flickers*\n")
            i = i / 2

        display_text("*Flashlight turns on*\n", 3)
        display_text("You shine the flashlight around and a key starts shining next to the doormat.\n", 3.5)
        display_text("You figure the key is the key to the house.", 4)

        answer = ask_yes_no("Do you pick up the key and open the door? ")

        if answer == "yes":
            display_text("You pick up the key and open the door...\n", 2)
            display_text("*Door creaks*\n", 1)
            display_text("You enter the hallway...\n", 3)
            display_text("You hear a noise from the kitchen.\n", 2)

            answer = ask_yes_no("Do you head to the kitchen? ")
            time.sleep(3)

            if answer == "yes":
                display_text("You walk to the kitchen and see a shadowy creature...\n", 2)
                display_text("...but it somehow disappears into thin air\n", 2)
                display_text("You hear a sound from the basement.", 3)
                display_text("You start walking towards the basement door.", 3)

                answer = ask_yes_no("Do you enter the basement? ")

                if answer == "yes":
                    display_text("You enter the basement...", 3)

