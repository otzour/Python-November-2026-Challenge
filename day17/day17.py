print("Hello! Welcome to Day 17 challenge!")
print("This is a temperature converter in between Celsius and Fahrenheit!\n")

def convert_to_fahrenheit(temperature):
    result = temperature * (9/5) + 32
    return result

def convert_to_celsius(temperature):
    result = (temperature - 32) * (5/9)
    return result

while True:
    unit = input("Enter temperature unit to convert to (C/F): ").strip().upper()

    if unit not in ("C", "F"):
        print("Enter 'C' or 'F'.\n")
        continue
    while True:
        try:
            temperature = float(input("\nEnter temperature: "))
            break
        except ValueError:
            print("Enter temperature as a number.")
    break

if unit == "C":
    result = convert_to_celsius(temperature)
elif unit == "F":
    result = convert_to_fahrenheit(temperature)

print(f"\nTemperature: {result:.2f} °{unit}")