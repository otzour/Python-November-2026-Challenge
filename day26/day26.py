from pathlib import Path
import sys

folder_exist = False

extensions = {}

print("\nHello! Welcome to Day 26 challenge!")
print("This is a File Extension Counter!")
print("Leave the path empty to count files in the current directory.\n")

while not folder_exist:
    folder = Path(input("Enter folder path: ").strip())
    print()

    if folder.is_dir():
        folder_exist = True
    else:
        print(f"Directory '{folder}' does not exist.")

try:
    for item in folder.iterdir():
        if not item.is_file():
            continue

        extension = item.suffix.lower()

        if not extension:
            extension = "No extension"

        extensions[extension] = extensions.get(extension, 0) + 1

except OSError:
    print("Could not read the directory.")
    sys.exit(1)

for extension, count in extensions.items():
    print(f"{extension.replace('.', '').upper()}: {count}")

total_files = sum(extensions.values())

print(f"\nTotal Files: {total_files}\n")