import subprocess, sys
from pathlib import Path

print("\nHello! Welcome to Day 18 Bonus project where I connected day two's password generator to day 18's password strength checker.")

while True:
    try:
        length = int(input("\nEnter password length (Range 4 - 80 chars): "))
        if not 4 <= length <= 80:
            raise ValueError
        break
    except ValueError:
        print("Invalid password length Enter a number from 4 - 80.")

root = Path(__file__).resolve().parent.parent

day02 = root / "day02" / "day02.py"
day18 = root / "day18" / "day18.py"

result2 = subprocess.run(
    [sys.executable, day02],
    input=f"{length}\n",
    capture_output=True,
    text=True,
    check=True
)

password = result2.stdout.split("Password: ", 1)[1].rstrip("\r\n")

result18 = subprocess.run(
    [sys.executable, day18],
    input=password + "\n",
    capture_output=True,
    text=True,
    check=True
)

strength = result18.stdout.strip().splitlines()[-1]
print(f"Password: {password}")
print(f"Strength: {strength}\n")
