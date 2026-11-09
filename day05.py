import time
import random

print("Hello! Welcome to my project of Day 5!")
print()

print("It's a reaction time test.")
print("(Note: Results may not be fully accurate due to display latency.)")
print()

input("Press Enter to start test. ")

print("Press Enter when the text changes...")

wait_time = random.uniform(2, 5)
time.sleep(wait_time)

start_time = time.perf_counter()

input("GO! Press Enter!")
print()

end_time = time.perf_counter()

reaction_time = (end_time - start_time) * 1000
reaction_time = round(reaction_time, 2)

if reaction_time <= 100:
    print(f"Wow! {reaction_time} ms!")
    print("You are either super fast or pressed Enter more than one time!")

elif reaction_time >= 1000:
    print(f"Oh, {reaction_time} ms... Were you focused enough?")
    print("Try again with more focus this time.")

else:
    print(f"Your reaction time was {reaction_time} ms! Pretty good!")