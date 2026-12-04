from openai import OpenAI, OpenAIError, AuthenticationError, APIConnectionError 
from dotenv import load_dotenv
import sys

load_dotenv()

try:
    client = OpenAI()
except OpenAIError:
    print("Could not initialize OpenAI client. Check your API key.")
    sys.exit(1)

def generate_story():
    response = client.responses.create(
        model="gpt-6-luna",
        input="Generate a random funny story which is 3 - 5 sentences long."
    )
    return response.output_text.strip()

print("\nHello! Welcome to Day 28 challenge! - An AI Story Generator!\n")

while True:
    if input("Press Enter to generate a story, type 'exit' to close program: ").strip().lower() == "exit":
        break
    else:
        try:
            print(f"\n{generate_story()}\n")

        except AuthenticationError:
            print("Invalid API key.")
            sys.exit(1)

        except APIConnectionError:
            print("Could not connect to OpenAI. Check your internet connection.")
            sys.exit(1)

        except OpenAIError:
            print("An unexpected OpenAI error occurred.")
            sys.exit(1)