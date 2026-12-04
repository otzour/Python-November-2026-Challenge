from dotenv import load_dotenv
from openai import OpenAI, OpenAIError, AuthenticationError, APIConnectionError
from Levenshtein import distance

import time, sys

load_dotenv()

try:
    client = OpenAI()
except OpenAIError:
    print("Could not initialize OpenAI client. Check your API key.")
    sys.exit(1)

print("\nHello! Welcome to Day 24 challenge - A Typing Speed Test!")
print("Choose a number corresponding to a difficulty:")
print("1. Short (5 words)")
print("2. Medium (10 words)")
print("3. Long (15 words)\n")

def generate_sentence(sentence_length):
    sentence = client.responses.create(
        model="gpt-6-luna",
        input=f"Generate a random English sentence containing exactly {sentence_length} words. Return only the sentence."
    )
    return sentence.output_text.strip()

while True:
    try:  
        sentence_length = int(input("Choose a difficulty. Then start typing once the sentence appears: ").strip().strip(".")) * 5

        if sentence_length not in (5, 10, 15):
            raise ValueError
        else:
            break

    except ValueError:
        print("\nInvalid difficulty. Enter 1, 2 or 3.\n")

try:
    sentence = generate_sentence(sentence_length)
    
except AuthenticationError:
    print("Invalid API key.")
    sys.exit(1)

except APIConnectionError:
    print("Could not connect to OpenAI. Check your internet connection.")
    sys.exit(1)

except OpenAIError:
    print("An unexpected OpenAI error occurred.")
    sys.exit(1)

print(f"\nSentence: {sentence}\n")

start = time.perf_counter()
user_sentence = input("Type sentence: ")
end = time.perf_counter()

chars = len(user_sentence)
write_time = end - start

wpm = (chars / 5) / (write_time / 60)

original = "".join(char for char in sentence if char.isalnum()).lower()
typed = "".join(char for char in user_sentence if char.isalnum()).lower()

char_count = max(len(original), len(typed))
errors = distance(original, typed)

correct_chars = char_count - errors
accuracy = (correct_chars / char_count) * 100 if char_count else 100

print(f"\nTime: {write_time:.2f} seconds")
print(f"Typing speed: {wpm:.2f} WPM")
print(f"Accuracy: {accuracy:.2f} %\n")