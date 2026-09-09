# To-Do List Application
# Python Development Internship - Task 2

import os
import time


tasks = []


def clear_screen():
    """Clear the console screen."""
    os.system("cls" if os.name == "nt" else "clear")


def show_progress():
    """Display the progress bar."""
    if len(tasks) == 0:
        print("\nProgress: [----------] 0%")
        return

    completed = sum(1 for task in tasks if task["completed"])
    total = len(tasks)
    progress = int((completed / total) * 100)

    bar_length = 20
    filled_length = int(bar_length * progress / 100)
    bar = "#" * filled_length + "-" * (bar_length - filled_length)

    print(f"\nProgress: [{bar}] {progress}%")
    print(f"Completed: {completed}/{total} tasks")


def view_tasks():
    """Display all tasks."""
    print("\n========== YOUR TO-DO LIST ==========")

    if not tasks:
        print("No tasks added yet.")
        show_progress()
        return

    for index, task in enumerate(tasks, start=1):
        status = "✓" if task["completed"] else " "
        print(f"{index}. [{status}] {task['name']}")

    show_progress()


def add_task():
    """Add a new task."""
    task_name = input("\nEnter the task: ").strip()

    if task_name == "":
        print("Task cannot be empty.")
        return

    tasks.append({
        "name": task_name,
        "completed": False
    })

    print(f"Task '{task_name}' added successfully!")


def complete_task():
    """Mark a task as completed."""
    if not tasks:
        print("\nThere are no tasks to complete.")
        return

    view_tasks()

    try:
        task_number = int(input("\nEnter the task number to mark as completed: "))

        if 1 <= task_number <= len(tasks):
            if tasks[task_number - 1]["completed"]:
                print("This task is already completed.")
            else:
                tasks[task_number - 1]["completed"] = True
                print("Task marked as completed!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def remove_task():
    """Remove a completed task."""
    if not tasks:
        print("\nThere are no tasks to remove.")
        return

    view_tasks()

    try:
        task_number = int(input("\nEnter the task number to remove: "))

        if 1 <= task_number <= len(tasks):
            task = tasks[task_number - 1]

            if not task["completed"]:
                print("Please complete the task before removing it.")
            else:
                removed_task = tasks.pop(task_number - 1)
                print(f"Task '{removed_task['name']}' removed successfully!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def main():
    """Run the To-Do List application."""

    while True:
        clear_screen()

        print("===================================")
        print("       TO-DO LIST APPLICATION")
        print("===================================")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Remove Completed Task")
        print("5. Exit")
        print("===================================")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            remove_task()

        elif choice == "5":
            print("\nThank you for using the To-Do List Application!")
            break

        else:
            print("\nInvalid choice. Please select between 1 and 5.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()