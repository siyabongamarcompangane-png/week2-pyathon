tasks = []

while True:
    choice = input ("\n1: view tasks 2: add task 3: remove task 4: exit: ")
    
    if choice == "1":
        print("\n".join(f"{i+1}. {tasks}" for i, task in enumerate(tasks)) or "No tasks available.")

    elif choice == "2":
        tasks.append(input("Enter a new task: "))

    elif choice == "3":
        for i, task in enumerate(tasks):
            print(f"{i}. {task}")
        tasks.pop(int(input("Enter the task number: ")))

    elif choice == "4":
        break  