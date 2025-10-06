# Simple To-Do List in Python

todo_list = []

def show_menu():
    print("\n--- To-Do List Menu ---")
    print("1. Show Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        if len(todo_list) == 0:
            print("\nNo tasks yet!")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(todo_list, start=1):
                print(f"{i}. {task}")

    elif choice == "2":
        task = input("Enter new task: ")
        todo_list.append(task)
        print(f"Task '{task}' added!")

    elif choice == "3":
        if len(todo_list) == 0:
            print("No tasks to remove!")
        else:
            for i, task in enumerate(todo_list, start=1):
                print(f"{i}. {task}")
            task_num = int(input("Enter task number to remove: "))
            if 0 < task_num <= len(todo_list):
                removed = todo_list.pop(task_num - 1)
                print(f"Task '{removed}' removed!")
            else:
                print("Invalid task number!")

    elif choice == "4":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice, try again!")