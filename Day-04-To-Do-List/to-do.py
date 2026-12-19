import json
import os
FILE_NAME = "tasks.json"
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)
def add_task(tasks):
    task = input("Enter your task: ").strip()
    if task:
        tasks.append({"task": task, "completed": False})
        save_tasks(tasks)
        print("Task added successfully!")
    else:
        print("Task cannot be empty!")
def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return
    print("\nYour To-Do List:")

    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. {task['task']} - {status}")
def complete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        number = int(input("Enter task number to complete: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            save_tasks(tasks)
            print("Task marked as completed!")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number!")
def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        number = int(input("Enter task number to delete: "))
        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            save_tasks(tasks)
            print("Deleted task:", removed["task"])
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number!")
def main():
    tasks = load_tasks()
    while True:
        print("\n==============================")
        print("       TO-DO LIST APP")
        print("==============================")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Thank you for using To-Do List App!")
            break
        else:
            print("Invalid choice! Please select 1-5.")
if __name__ == "__main__":
    main()
