# Imports

from dotenv import load_dotenv
from openai import OpenAI
import time, sys, json
from pathlib import Path

load_dotenv()

# Global variables
client = OpenAI()
yes_no_prompt="Classify the user's answer as a 'yes', 'no' or 'unclear'. Reply only with one of those answers."
inventory = []
default_sleep = 3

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
            next_scene = scene[answer]

        else:
            for event in scene.get("events", []):
                if event["type"] == "text":
                    display_text(event["content"], event.get("sleep", default_sleep))

                elif event["type"] == "repeat":
                    for _ in range(event["times"]):
                        display_text(event["content"], event.get("sleep", default_sleep))

                elif event["type"] == "flicker":
                    for delay in event["sleep"]:
                        time.sleep(delay)
                        print(event["content"])

                elif event["type"] == "add_item":
                    inventory.append(event["item"])

            next_scene = scene.get("next")

        if next_scene and next_scene.startswith("timeline"):
            number = int(next_scene.removeprefix("timeline"))
            timeline = load_timeline(number)

            scenes = timeline["scenes"]
            current_scene = timeline["start"]

        else:
            current_scene = next_scene

def load_timeline(number):
    path = Path(__file__).resolve().parent / "timelines" / f"timeline{number}.json"

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)

# Start game
if __name__ == "__main__":
    play_timeline(load_timeline(1))