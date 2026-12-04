from datetime import datetime, date
today = date.today()

print("Hello! Welcome to Day 15 challenge - A Date Calculator!\n")

while True:
    try: 
        users_date = (input("Enter date to calculate: ")).strip()
        input_date = datetime.strptime(users_date, "%d.%m.%Y").date()
        break

    except ValueError:
        print("Enter date as numbers in 'DD.MM.YYYY' -format.\n")

difference = (input_date - today).days

if difference == 0:
    print(f"{users_date} is today!\n")
elif difference < 0:
    difference = abs(difference)

    if difference == 1:
        print(f"{users_date} was 1 day ago.\n")
    else:
        print(f"{users_date} was {difference} days ago.\n")

else:
    if difference == 1:
        print(f"{users_date} is in 1 day.\n")
    else:
        print(f"{users_date} is in {difference} days.\n")