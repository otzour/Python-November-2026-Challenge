import secrets
import string

password = ""
password_valid = False

lower = string.ascii_lowercase
upper = string.ascii_uppercase
digits = string.digits
special_chars = string.punctuation

password_chars = ( 
    lower + 
    upper +
    digits +
    special_chars
)
print("Hello! Welcome to my project of Day 2!")

while not password_valid:
    try:
        password_length = int(input("Enter password length: "))

        if 4 <= password_length <= 80:
            password_valid = True
        else:
            print("Password must be 4 to 80 characters long.")

    except ValueError:
        print("Enter a number between 4 and 80.")

password += secrets.choice(lower)
password += secrets.choice(upper)
password += secrets.choice(digits)
password += secrets.choice(special_chars)

for _ in range(password_length - 4):
    password += secrets.choice(password_chars)

password_list = list(password)
secrets.SystemRandom().shuffle(password_list)
password = "".join(password_list)

print(f"\nPassword: {password}")