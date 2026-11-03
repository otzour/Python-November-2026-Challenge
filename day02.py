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
    password_length = input("Enter password length: ")

    if password_length.isdigit():
        password_length = int(password_length)

        if password_length >= 4:
            password_valid = True

        else:
            print("Password must be at least 4 characters long.")
    else:
        print("Password must be a whole number.")

password += secrets.choice(lower)
password += secrets.choice(upper)
password += secrets.choice(digits)
password += secrets.choice(special_chars)

for _ in range(password_length - 4):
    password += secrets.choice(password_chars)

password_list = list(password)
secrets.SystemRandom().shuffle(password_list)
password = "".join(password_list)

print(password)