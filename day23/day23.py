import random

print("\nHello! Welcome to Day 23 challenge!")
print("Chat with a simple chatbot - Sam Ctrlman!\n")
print("(No AI used so the answers you can receive are limited).\n")

answers = {
        "hello": [
            "Hello! I am Sam Ctrlman!",
            "What's up? Nice to meet you!",
            "Hey! How are you doing?",
            "What's good man? Nice to see you!"
        ],
        "how are you doing": [
            "I am doing great! Thanks for asking!",
            "Nothing much. How about you?",
            "Great? You?",
            "I'm doing good! And you?"
        ],
        "sam altman": [
            "Haha, yes I am. We live on the same keyboard.",
            "Yes we are. We are actually neighbors.",
            "Correct. We share the same keyboard.",
            "Yes, I am his neighbor."
        ],
        "who are you": [
            "I am Sam Ctrlman. A simple chatbot without AI, and the neighbor of Sam Altman.",
            "I am a chatbot without AI.",
            "The neighbor of Sam Altman.",
            "A neighbor of Sam Altman, living just two keys apart."
        ],
        "are you ai": [
            "No, I'm not. My responses are hard-coded and randomly chosen.",
            "I have Anti-Intelligence :D. I mean that there is no neural network predicting responses behind me.",
            "I am just based on hard coded randomly chosen responses.",
            "No. No Large Language Models in action while you use me."
        ],
        "joke": [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why did the computer go to the doctor? It had a virus!",
            "I told my computer I needed a break. Now it won't stop sending me KitKat ads.",
            "Why did the programmer quit his job? Because he didn't get arrays!",
            "What's the difference between me and ChatGPT? About a billion dollars and a few trillion parameters.",
            "A random unfunny joke, but guess who made these jokes, a human or an AI? An actual AI, ChatGPT!"
        ]
    }

def ask_question(message):
    for keyword, responses in answers.items():
        if keyword in message:
            return random.choice(responses)

    return "Sorry, I did not understand."

while True:
    message = input().strip().lower()

    if message == "exit":
        print("Bye!")
        break

    else:
        answer = ask_question(message)
        print(f"{answer}\n")