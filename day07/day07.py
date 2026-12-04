import time
import threading
import sys

stop_time = None

stop_event = threading.Event()

print("Hello! Welcome to my project of Day 7!")
print()

print("This is a stopwatch.")
print()

print("You can close the stopwatch by typing 'close' after you stop it.")
print("Typing anything else will start it again.")
print()

def wait_for_stop():
    global stop_time
    input()
    stop_time = time.perf_counter()
    stop_event.set()

print("Press Enter to start stopwatch, then Enter to stop it.")
input()

while True:
    start_time = time.perf_counter()

    stop_thread = threading.Thread(target=wait_for_stop)
    stop_thread.start()

    while not stop_event.is_set():
        print(f"\rElapsed time: {time.perf_counter() - start_time:.3f} s", end="", flush = True)
        time.sleep(0.01)

    stop_thread.join()
    elapsed_time = stop_time - start_time

    print(f"\033[1A\r\033[2KElapsed time: {elapsed_time:.3f} s")

    question = input("Press Enter to restart or type 'close' to exit: ")

    if question.strip().lower() == "close":
        sys.exit()

    stop_event.clear()