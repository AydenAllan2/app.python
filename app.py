from asyncio import tasks
import json

TASKS_FILE = "tasks.json"


def load_tasks():
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def add_task(tasks, description):
    tasks.append({"description": description, "completed": False})


def complete_task(tasks, index):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        return True
    return False


def list_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    for index, task in enumerate(tasks, start=1):
        status = "✓" if task["completed"] else " "
        print(f"{index}. [{status}] {task['description']}")


def main():
    tasks = load_tasks()
print("Welcome to the Task Manager!")
    while True:
        print("\nOptions:")
        print("1. Add Task")
        print("2. Complete Task")
        print("3. List Tasks")
        print("4. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            description = input("Enter task description: ")
            add_task(tasks, description)
            save_tasks(tasks)
        elif choice == "2":
            list_tasks(tasks)
            try:
                index = int(input("Enter task number to complete: ")) - 1
                if not complete_task(tasks, index):
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")
            save_tasks(tasks)
        elif choice == "3":
            list_tasks(tasks)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")