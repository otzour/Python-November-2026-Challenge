print("\nHello! Welcome to Day 20 challenge!")
print("You are lost in the forest and find an abandoned cabin.\n")

print("Do you:")
print("1. Enter the cabin")
print("2. Walk by it\n")

def get_choice():
    while True:
        try:
            choice = int(input())

            if choice in (1, 2):
                return choice
            else:
                raise ValueError

        except ValueError:
            print("Invalid choice. Enter 1 or 2.\n")

choice = get_choice()

if choice == 1:
    print("You enter the cabin and find some DIY radio-looking device. You also see a bed. Do you:")

    print("1. Try to turn on the device")
    print("2. Go to sleep on the bed\n")

    choice = get_choice()

    if choice == 1:
        print("You use the device and a person responds on the other end.")
        print("You tell the person your situation and they find and save you. You are saved!")

    elif choice == 2:
        print("You go to sleep on the bed.")
        print("The bed looked fine on the outside but was actually a trap.")
        print("You end up falling through the bed and fall down about 200 meters ... to your death.\n") # Minecraft ahh trap 😭

elif choice == 2:
    print("You continue walking and walk for about 50 meters until you spot a path.")
    print("Do you:")
    print("1. Follow the path")
    print("2. Return to the forest\n")

    choice = get_choice()

    if choice == 1:
        print("You start following the path.")
        print("You keep following it and eventually come across a highway.")
        print("You try hitchhiking for a ride back to your home.")
        print("You manage to get a ride home safely. You are saved!")

    elif choice == 2:
        print("You return to the forest and keep walking deeper for a few kilometers.")
        print("In the forest you come across a bear which attacks you. You can't defend yourself. Game over.")
print()