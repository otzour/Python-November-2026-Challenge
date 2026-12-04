import json
from pathlib import Path

json_file = Path(__file__).resolve().parent / "day11.json"

try: 
    with open(json_file, "r", encoding="utf-8") as file:
        tasks = json.load(file)

    if not isinstance(tasks, list):
        tasks = []
        
except (FileNotFoundError, json.JSONDecodeError):
    tasks = []

print("Hello! Welcome to my project of Day 11!")
print()

print("This is a To-Do List Manager!")
print()

print("Options:")
print("1. View Tasks")
print("2. Add Task")
print("3. Remove Task")
print("4. Exit")
print()

def save_tasks():
    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)

def check_tasks():
    if not tasks:
        print("No tasks.\n")
        return False
    else:
        for number, task in enumerate(tasks, start=1):
            print(f"{number}. {task}")
        print()
        return True

while True:
    try:
        option = int(input("Enter option: "))

        if 1 <= option <= 4:
            if option == 1:
                check_tasks()
                
            elif option == 2:                
                task = input("Enter task to add: ").strip()
                if not task:
                    print("Task cannot be empty.\n")
                    continue

                tasks.append(task)
                save_tasks()
                print("Task added!\n")

            elif option == 3:
                if check_tasks():
                    removed_task = int(input("Enter which task to remove: "))
                    if 1 <= removed_task <= len(tasks):
                        del tasks[removed_task - 1]
                        save_tasks()

                        print("Task removed!\n")
                    else:
                        print("Invalid task number.\n")
            else:
                break
        else:
            print("Enter a number in between 1-4.\n")

    except ValueError:
        print("Enter a number.\n")