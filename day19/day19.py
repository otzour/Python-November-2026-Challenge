print("Hello! Welcome to Day 19 challenge, which is a palindrome detector!")

user_input = ""

while not any(char.isalnum() for char in user_input):
    user_input = input("\nEnter a word or a phrase to be checked: ").strip()

word = "".join(char for char in user_input if char.isalnum()).lower()

reversed_word = word[::-1]
if word == reversed_word:
    print(f"The word or phrase: '{user_input}' is a palindrome!")

else:
    print(f"The word or phrase '{user_input}' is not a palindrome.")