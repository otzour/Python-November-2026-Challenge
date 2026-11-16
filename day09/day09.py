print("Hello! Welcome to my project of Day 9!")
print()

print("This is a word counter.")
print()
print("Type a sentence down below, then press Enter.")

sentence = input()

words = sentence.split()
word_count = len(words)

print(f"Word amount: {word_count} words.")