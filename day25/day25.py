import sys
print("\nHello! Welcome to Day 25 challenge, A prime number checker!")

while True:
    while True:
        question = input("\nEnter a whole number or 'exit' to exit: ").strip().lower()

        if question == "exit":
            sys.exit()
        try:
            number = int(question)       
            break
        except ValueError:
            print("\nInvalid input. Enter an integer.")

    i = 2
    while i < number and number % i != 0:
        i += 1

    if i == number:
        print(f"{number} is a prime number!")

    else:
        print(f"{number} is not a prime number.")