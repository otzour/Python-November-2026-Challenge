# Imports
from dotenv import load_dotenv
from openai import OpenAI
import time, sys, json
from pathlib import Path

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
    print(f"{text}\n")
    time.sleep(sleep)

def play_timeline(timeline):
    scenes = timeline["scenes"]
    current_scene = timeline["start"]

    while current_scene is not None:
        scene = scenes[current_scene]

        if "question" in scene:
            answer = ask_yes_no(scene["question"] + " ")
            current_scene = scene[answer]
            continue

        for event in scene.get("events", []):
            if event["type"] == "text":
                display_text(event["content"], event["sleep"])

            elif event["type"] == "repeat":
                for _ in range(event["times"]):
                    display_text(event["content"], event["sleep"])

            elif event["type"] == "flicker":
                for delay in event["sleep"]:
                    time.sleep(delay)
                    print(event["content"])

        current_scene = scene.get("next")

print("Hello! Welcome to my project of Day 13: The Haunted House!\n")

# Timelines

def timeline_one():
    with open("timelines/timeline1.json", "r", encoding="utf-8") as file:
        timeline = json.load(file)

    play_timeline(timeline)
"""
    display_text("You walk towards the house...", 4)

    for _ in range(4):
        display_text("*stomp*", 1)

    display_text("You reach the house.", 2)

    answer = ask_yes_no("You see a flashlight on the ground. Do you pick it up? ")

    if answer == "yes":
        inventory.append("flashlight")

        print("You pick up the flashlight and try to turn it on...")

        for i in range(3):
            time.sleep(i)
            print("*Flashlight flickers*")
            i = i / 2

        display_text("*Flashlight turns on*", 3)
        display_text("You shine the flashlight around and a key starts shining next to the doormat.", 3.5)
        display_text("You figure the key is the key to the house.", 4)

        answer = ask_yes_no("Do you pick up the key and open the door? ")

        if answer == "yes":
            display_text("You pick up the key and open the door...", 2)
            display_text("*Door creaks*", 1)
            display_text("You enter the hallway...", 3)
            display_text("You hear a noise from the kitchen.", 2)

            answer = ask_yes_no("Do you head to the kitchen? ")
            time.sleep(3)

            if answer == "yes":
                display_text("You walk to the kitchen and see a shadowy creature...", 2)
                display_text("...but it somehow disappears into thin air.", 3)
                display_text("You are catching your breath...", 7)
                display_text("You hear a sound from the basement.", 3)
                display_text("You walk to the basement door.", 3)

                answer = ask_yes_no("Do you enter the basement? ")

                if answer == "yes":
                    display_text("You enter the basement...", 3)
                    display_text("You are walking down the stairs, shining you flashlight around.", 3)
                    display_text("Then... Your flashlight hits eyes, glowing in the basement.", 1)
                    display_text("You freeze up.", 3)

                    for _ in range(5):
                        print("*Heart beats")
                        time.sleep(0.5)

                    answer = ask_yes_no("Do you dare to go all the way down? ")

                    if answer == "yes":
                        display_text("You walk down to the basement...", 4)
                        display_text("You reach the basement.", 2)
                        display_text("You hear something behind you.", 4)
                        display_text("You turn around and see something that can only be described as a hairless dog.", 4)
                        display_text("You realize it is...", 3)
                        display_text("...The Rake.", 4)
                        display_text("It attacks you, but you can not defend yourself...", 4)
                        display_text("Theres nothing to be done and you die. The Rake's house has claimed another victim.", 1)
                        display_text("The end (Of timeline 1.)", 2)
                        sys.exit()
"""
# The game begins here
display_text("It is a rainy night on the 13th of November in 2026...", 2)
display_text("You are walking the street and see a haunted house.", 3)

answer = ask_yes_no("Do you go there? ")

if answer == "yes":
    timeline_one()