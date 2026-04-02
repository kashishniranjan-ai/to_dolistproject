import os

# Load existing tasks from file
tasks = []
if os.path.exists("tasks.txt"):
    with open("tasks.txt", "r") as f:
        tasks = f.read().splitlines()

while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        task = input("Enter task: ")
        tasks.append(task)
        print("✅ Task added!")

    elif choice == '2':
        print("\nYour Tasks:")
        if len(tasks) == 0:
            print("No tasks yet!")
        else:
            for i, task in enumerate(tasks):
                print(f"{i+1}. {task}")

    elif choice == '3':
        num = int(input("Enter task number to delete: "))
        if 0 < num <= len(tasks):
            removed = tasks.pop(num-1)
            print(f"❌ Deleted: {removed}")
        else:
            print("Invalid number!")

    elif choice == '4':
        # Save tasks before exit
        with open("tasks.txt", "w") as f:
            for task in tasks:
                f.write(task + "\n")
        print("💾 Tasks saved. Goodbye!")
        break

    else:
        print("Invalid choice! Try again.")

input("Press Enter to exit...")
