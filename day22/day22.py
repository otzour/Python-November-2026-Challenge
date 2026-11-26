print("\nHello! Welcome to Day 22 challenge!")
print("Calculate your average grade! (Leave the input empty to calculate).")

grades = []

while True:
    try:
        grade = input("\nEnter grade: ").strip()

        if not grade:
            if not grades:
                print("\nEnter at least one grade.")
            else:
                break
        else:
            grade = int(grade)
            if 4 <= grade <= 10:
                grades.append(grade)
            else:
                raise ValueError

    except ValueError:
        print("\nInvalid grade. Enter an integer in the range: 4 - 10.")

average = sum(grades) / len(grades)
print(f"\nAverage grade: {average:.2f}")
print(f"Highest grade: {max(grades)}")
print(f"Lowest grade: {min(grades)}\n")