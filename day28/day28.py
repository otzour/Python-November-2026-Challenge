from openai import OpenAI, APIError
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

def generate_story():
    response = client.responses.create(
        model="gpt-6-luna",
        input="Generate a random funny story which is 3 - 5 sentences long."
    )
    return response.output_text

print("\nHello! Welcome to Day 28 challenge! - An AI Story Generator!\n")

while True:
    if input("Press Enter to generate a story, type 'exit' to close program: ").strip().lower() == "exit":
        break
    else:
        try:
            print(f"\n{generate_story()}\n")
        except APIError as e:
            print("\nAn API error occurred. It may be a problem with your internet connection or your API key.\n")