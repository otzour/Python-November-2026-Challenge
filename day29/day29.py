import json
from pathlib import Path

json_file = Path(__file__).resolve().parent / "day29.json"

try:
    with open(json_file, "r", encoding="utf-8") as file:
        notes = json.load(file)

    if not isinstance(notes, list):
        notes = []

except (FileNotFoundError, json.JSONDecodeError):
    notes = [] 

def save_notes():
    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(notes, file, indent=4)

def check_notes():
    if not notes:
        print("No notes.\n")
        return False
    else:
        for number, note in enumerate(notes, start=1):
            print(f"{number}. {note}")
        print()
        return True
    
print("\nHello! Welcome to Day 29 challenge - A Note Taking App!\n")

print("1. Add a note")
print("2. View notes")
print("3. Delete a note")
print("4. Exit\n")

while True:
    try:
        choice = int(input("Enter action: ").strip().strip("."))
    except ValueError:
        print("Enter a number (1-4)\n")
        continue

    match choice:
        case 1:
            note = input("Enter a note: ").strip()

            if not note:
                print("Note cannot be empty.\n")
                continue

            notes.append(note)
            save_notes()
            print("Note added!\n")
        case 2:
            check_notes()
        case 3:
            if check_notes():
                try:
                    selected_note = int(input("Enter which note to delete: "))

                except ValueError:
                    print("Invalid note number!\n")
                    continue

                if 1 <= selected_note <= len(notes):
                    del notes[selected_note - 1]
                    save_notes()
                    print("Note removed!\n")
                else:
                    print("Invalid note number!\n")
        case 4:
            break
        case _:
            print("Enter a number (1-4).\n")