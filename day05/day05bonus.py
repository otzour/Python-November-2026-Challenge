import math

print("Hello! Welcome to my bonus project of Day 5!")
print()

print("It's a cylinder volume calculator (in metric units).")
print()

print("It's useful for e.g. calculating the size of a single-cylinder engine.")
print()

bore = float(input("Enter cylinder bore (mm): "))
stroke = float(input("Enter cylinder stroke (mm): "))
print()

radius = bore / 2

volume = (math.pi * radius ** 2) * stroke
volume = volume / 1000

print(f"The cylinder volume, rounded to two decimals, is {volume:.2f} cm^3.")

volume = int(round(volume))
print(f"The cylinder volume, rounded to a whole number, is {volume} cm^3.")