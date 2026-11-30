import json
from pathlib import Path

json_file = Path(__file__).resolve().parent / "day29.json"

try:
    with open(json_file, "r", encoding="utf-8") as file:
        notes = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    notes = [] 

def save_notes():
    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(notes, file, indent=4)

def check_notes():
    if not notes:
        print("No notes.")
        return
    else:
        for number, note in enumerate(notes, start=1):
            print(f"{number}. {note}")
    
print("Hello! Welcome to Day 29 challenge - A Note Taking App!\n")

print("1. Add a note")
print("2. View notes")
print("3. Delete a note")
print("4. Exit\n")

while True:
    try:
        choice = int(input("Enter action: ").strip().strip("."))
    except ValueError:
        print("Enter a number (1-4)")

    match choice:
        case 1:
            note = input("Enter a note: ")
            notes.append(note)
            save_notes()

            print("Note added!")
        case 2:
            check_notes()
        case 3:
            if not check_notes():
                selected_note = int(input("Enter which note to delete: "))
                if 1 <= selected_note <= len(notes):
                    del notes[selected_note - 1]
                    save_notes()

                    print("Note removed!")
                else:
                    print("Invalid note number!")

        case 4:
            pass

        case _:
            print("Enter a number (1-4)")