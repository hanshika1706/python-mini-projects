import random

while True:
    command = input("Press Enter to roll, or type q to quit: ").strip().lower()
    if command == "q":
        break
    print("You rolled:", random.randint(1, 6))
