import os
import json

FILE = "tasks.json"

def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f)

def list_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
    else:
        for i, t in enumerate(tasks, start=1):
            print(f"{i}. {t}")

def main():
    tasks = load_tasks()
    while True:
        print("\n--- To Do List ---")
        print("1. Add task")
        print("2. View tasks")
        print("3. Remove Task")
        print("4. Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            task = input("Enter task: ").strip()
            if task:
                tasks.append(task)
                print("Task added.")
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            list_tasks(tasks)
            if tasks:
                try:
                    n = int(input("Task number to remove: "))
                    if 1 <= n <= len(tasks):
                        removed = tasks.pop(n-1)
                        print(f"Removed: {removed}")
                except ValueError:
                    print("Invalid number.")
        elif choice == "4":
            save_tasks(tasks)
            print("Tasks saved.")
            break
        else:
            print("Invalid task.")

if __name__ == "__main__":
    main()
