tasks = []

while True:
    command = input("add/view/exit: ").strip().lower()
    if command == "add":
        tasks.append(input("Task: ").strip())
    elif command == "view":
        if not tasks:
            print("No tasks yet.")
        for index, task in enumerate(tasks, start=1):
            print(index, task)
    elif command == "exit":
        break
    else:
        print("Unknown command.")
