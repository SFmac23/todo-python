tasks = []

while True:
    print("\nTo-Do List App")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Exit")

    choice = int(input("Enter a choice (1-4): "))

    if choice == 1:
        new_task = input("Enter a task: ")
        tasks.append(new_task)
        print(f"Task '{new_task}' added!")

    elif choice == 2:
        if len(tasks) == 0:
            print("No tasks yet!")
        else:
            print("\nYour Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

    elif choice == 3:
        if len(tasks) == 0:
            print("No tasks to complete!")
        else:
            print("\nWhich task number did you complete?")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")
            
            done = int(input("Enter task number: "))
            
            if 1 <= done <= len(tasks):
                completed = tasks.pop(done - 1)
                print(f"Good job! You completed '{completed}'")
            else:
                print("Invalid task number!")

    elif choice == 4:
        print("Goodbye! Have a productive day! 👋")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 4.")