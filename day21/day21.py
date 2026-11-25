import random, time
participants = []

print("Hello! Welcome to Day 21 challenge!")
print("Do you need to randomly pick a person from a group?\n")

print("Well you have come to the right place!")
print("You can finish adding the participants by leaving the question empty.\n")


while True:
    participant = input("Add a participant: ").strip().capitalize()
    print()
    if participant:
        participants.append(participant)

    else:
        if participants:
            break

        else:
            print("Add at least one participant.\n")
            continue

winner = random.choice(participants)
print("The winner is... (*drum roll*)\n")
time.sleep(3)

print(f"{winner}!\n")