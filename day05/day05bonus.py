import math

print("Hello! Welcome to my bonus project of Day 5!")
print()

print("It's a cylinder volume calculator (in metric units).")
print()

print("It's useful for e.g. calculating the size of a single-cylinder engine.")
print()

while True:
    try:
        bore = float(input("Enter cylinder bore (mm): "))
        if math.isfinite(bore) and bore > 0:
            break
        else:
            print("Enter a positive finite number.")
    except ValueError:
        print("Enter bore as a positive number.")
print()

while True:
    try:
        stroke = float(input("Enter cylinder stroke (mm): "))
        if math.isfinite(stroke) and stroke > 0:
            break
        else:
            print("Enter a positive finite number.")
    except ValueError:
        print("Enter stroke as a positive number.")
print()

radius = bore / 2

volume = (math.pi * radius ** 2) * stroke
volume = volume / 1000

print(f"The cylinder volume, rounded to two decimals, is {volume:.2f} cm^3.")

volume = int(round(volume))
print(f"The cylinder volume, rounded to a whole number, is {volume} cm^3.")