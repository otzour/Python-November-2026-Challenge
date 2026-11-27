from wordfreq import top_n_list
import random, time

correct_chars = 0

print("\nHello! Welcome to Day 24 challenge - A Typing Speed Test!")
print("Choose a number corresponding to a difficulty:")
print("1. Short (5 words)")
print("2. Medium (10 words)")
print("3. Long (15 words)\n")

def generate_sentence(sentence_difficulty):
    sentence_length = sentence_difficulty * 5
    words = top_n_list("en", 1000)
    selected_words = random.choices(words, k=sentence_length)
    sentence = " ".join(selected_words)
    return sentence

while True:
    try:  
        sentence_difficulty = int(input("Enter sentence length from the three choices: "))

        if sentence_difficulty not in (1, 2, 3):
            raise ValueError
        else:
            break

    except ValueError:
        print("\nInvalid difficulty. Enter 1, 2 or 3.\n")

sentence = generate_sentence(sentence_difficulty)
print(f"\nSentence: {sentence}\n")

input("Press Enter to start: ")
start = time.perf_counter()

user_sentence = input("\nType sentence: ")
end = time.perf_counter()

chars = len(user_sentence)
char_count = max(len(sentence), len(user_sentence))
write_time = end - start

wpm = (chars / 5) / (write_time / 60)

for a, b in zip(sentence, user_sentence):
    if a == b:
        correct_chars += 1

accuracy = (correct_chars / char_count) * 100

print(f"\nTime: {write_time:.2f} seconds")
print(f"Typing speed: {wpm:.2f} WPM")
print(f"Accuracy: {accuracy:.2f} %\n")