# Imports

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError, AuthenticationError, APIConnectionError

from datetime import datetime
from pathlib import Path

import time, json, math, sys

# Load API-key
load_dotenv()

# Global variables
yes_no_prompt="Classify the user's answer as a 'yes', 'no' or 'unclear'. Reply only with one of those answers."

#OpenAI stuff
try:
    client = OpenAI()
except OpenAIError:
    print("An unexpected OpenAI error occurred.")
    sys.exit(1)

# Inventory
inventory = []

# Defaults
reading_speed = 190
manual_mode = False

# Define correct writing of days in English

def ordinal(day):
    if 11 <= day <= 13:
        return f"{day}th"

    suffixes = {1: "st", 2: "nd", 3: "rd"}
    return f"{day}{suffixes.get(day % 10, 'th')}"

# Time variables
now = datetime.now()

day = now.day
month = now.strftime("%B")
year = now.year

date = f"{ordinal(day)} of {month} in {year}"

# Functions

def send_to_ai(message, prompt):
    try:
        response = client.responses.create(
            model="gpt-6-luna",
            instructions=prompt,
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

def ask_yes_no(question):
    while True:
        user_answer = input(question).strip()

        if not user_answer:
            return "no"
        else:
            ai_answer = send_to_ai(user_answer, yes_no_prompt)

            if ai_answer in ("yes", "no"):
                return ai_answer

        print("I did not understand that. Please try again.")

def ask_choice(question, choices):
    options = ", ".join(choices)

    prompt = (
        f"Classify the user's answer as one of these options: {options}. "
        "If the answer is unclear, reply with 'unclear'. "
        "Reply only with the selected option or 'unclear'."
    )

    while True:
        user_answer = input(question).strip()

        if not user_answer:
            print("Please select an option.\n")
            continue
        else:
            ai_answer = send_to_ai(user_answer, prompt)

            if ai_answer in choices:
                return ai_answer

        print("I did not understand that. Please try again.\n")

def calculate_sleep(text):
    words = len(text.split())
    return max(1, math.ceil(words / reading_speed * 60))

def display_text(text, sleep=None, force_auto=False):
    text = text.replace("(date)", date)
    print(f"{text}\n")

    if manual_mode and not force_auto:
        input("(Press Enter to continue.)\n")

    else:
        if sleep is None:
            sleep = calculate_sleep(text)

        time.sleep(sleep)

def select_mode():
    print("1. Automatic mode")
    print("2. Manual mode\n")

    while True:
        choice = input("Select a progression mode: ").strip().strip(".")

        if choice == "1":
            return False
        elif choice == "2":
            return True

        print("Invalid choice. Please try again.\n")

def play_timeline(timeline):
    scenes = timeline["scenes"]
    current_scene = timeline["start"]

    while current_scene is not None:
        scene = scenes[current_scene]

        if "question" in scene:

            if "choices" in scene:
                answer = ask_choice(scene["question"] + " ", scene["choices"])
                next_scene = scene["choices"][answer]

            else:
                answer = ask_yes_no(scene["question"] + " ")
                next_scene = scene[answer]

        elif "condition" in scene:
            condition = scene["condition"]

            if all(item in inventory for item in condition["items"]):
                next_scene = condition["yes"]
            else:
                next_scene = condition["no"]

        else:
            for event in scene.get("events", []):
                event_type = event.get("type", "text")

                if event_type == "repeat":
                    for _ in range(event["times"]):
                        display_text(
                            event["content"],
                            event.get("sleep"),
                            force_auto=True
                        )

                elif event_type == "flicker":
                    for delay in event["sleep"]:
                        time.sleep(delay)
                        print(event["content"], "\n")

                elif event_type == "add_item":
                    inventory.append(event["item"])

                elif event_type == "text":
                    display_text(event["content"], event.get("sleep"))

                else:
                    print(f"Unknown event type: {event_type}")
                    sys.exit(1)

            next_scene = scene.get("next")

        if next_scene and next_scene.startswith("timeline"):
            target, _, target_scene = next_scene.partition(":")

            number = int(target.removeprefix("timeline"))
            timeline = load_timeline(number)

            scenes = timeline["scenes"]
            current_scene = target_scene or timeline["start"]

        else:
            current_scene = next_scene

def load_timeline(number):
    path = Path(__file__).resolve().parent / "timelines" / f"timeline{number}.json"

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print(f"Timeline {number} could not be found.")
        sys.exit(1)

    except json.JSONDecodeError:
        print(f"Timeline {number} contains invalid JSON.")
        sys.exit(1)

# Runs the game
if __name__ == "__main__":
    print("\nHello! Welcome to my project of Day 13: The Haunted House of Unexpected! (Pressing Enter in a yes/no question without an answer will be interpreted as no).")
    manual_mode = select_mode()
    play_timeline(load_timeline(1))