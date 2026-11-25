import string

lower = string.ascii_lowercase
upper = string.ascii_uppercase
digits = string.digits
special = string.punctuation

print("Hello! Welcome to Day 18 challenge!")
print("This is a password strength checker!\n")

def password_checker(password):
    print()
    pass_score = 0

    if len(password) >= 8:
        pass_score += 1
    else:
        print("Your password is too short.")

    if any(char in upper for char in password):
        pass_score += 1
    else:
        print("Your password doesn't have uppercase characters.")

    if any(char in lower for char in password):
        pass_score += 1
    else:
        print("Your password doesn't have lowercase characters.")

    if any(char in digits for char in password):
        pass_score += 1
    else:
        print("Your password doesn't have digits.")

    if any(char in special for char in password):
        pass_score += 1
    else:
        print("Your password doesn't have special characters.")    

    if pass_score <= 2:
        pass_strength = "weak"
    elif 2 < pass_score <= 4:
        pass_strength = "moderate"
    else:
        pass_strength = "strong"
    return pass_strength

password = input("Enter password: ")
pass_strength = password_checker(password)
print(f"\nYour password is {pass_strength}.\n")
