# School Nutrition Task Manager
# IS 3020 Final Project - Shanita Adams

import csv
import os

FILENAME = "tasks.csv"


def load_tasks():
    tasks = []
    if os.path.exists(FILENAME):
        with open(FILENAME, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                tasks.append(row)
    return tasks


def save_tasks(tasks):
    with open(FILENAME, mode="w", newline="", encoding="utf-8") as file:
        fieldnames = ["name", "category", "due_date", "status"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for task in tasks:
            writer.writerow(task)


def main_menu():
    print("\n--- School Nutrition Task Manager ---")
    print("1. Add a Task")
    print("2. View All Tasks")
    print("3. View Pending Tasks (Sorted by Due Date)")
    print("4. Filter Tasks by Category")
    print("5. Mark Task as Completed")
    print("6. Delete a Task")
    print("7. View Task Summary")
    print("8. Save and Exit")
    choice = input("Enter your choice (1-8): ")
    return choice


def add_task(tasks):
    name = input("Enter task name: ")
    category = input("Enter category (Daily, Weekly, Monthly): ")
    if category not in ["Daily", "Weekly", "Monthly"]:
        print("Invalid category. Task not added.")
        return

    due_date = input("Enter due date (YYYY-MM-DD): ")

    new_task = {
        "name": name,
        "category": category,
        "due_date": due_date,
        "status": "Pending"
    }
    tasks.append(new_task)
    print("Task added!")


def view_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks found.")
        return

    print("\nAll Tasks:")
    for i in range(len(tasks)):
        t = tasks[i]
        print(f"{i + 1}. {t['name']} - {t['category']} - Due: {t['due_date']} - [{t['status']}]")


def view_pending(tasks):
    pending = []
    for t in tasks:
        if t["status"] == "Pending":
            pending.append(t)

    if len(pending) == 0:
        print("No pending tasks!")
        return

    pending.sort(key=lambda x: x["due_date"])

    print("\nPending Tasks (Sorted by Due Date):")
    for i in range(len(pending)):
        t = pending[i]
        print(f"{i + 1}. {t['name']} ({t['category']}) - Due: {t['due_date']}")


def filter_by_category(tasks):
    cat = input("Which category do you want to view (Daily, Weekly, Monthly)? ")
    print(f"\n{cat} Tasks:")
    found = False
    for t in tasks:
        if t["category"] == cat:
            print(f"- {t['name']} | Due: {t['due_date']} | Status: {t['status']}")
            found = True

    if not found:
        print("No tasks found for that category.")


def complete_task(tasks):
    view_tasks(tasks)
    if len(tasks) == 0:
        return

    try:
        num = int(input("Enter the task number to mark as completed: "))
        if num >= 1 and num <= len(tasks):
            tasks[num - 1]["status"] = "Completed"
            print("Task marked as completed!")
        else:
            print("That task number does not exist.")
    except ValueError:
        print("Please enter a valid number.")


def delete_task(tasks):
    view_tasks(tasks)
    if len(tasks) == 0:
        return

    try:
        num = int(input("Enter the task number to delete: "))
        if num >= 1 and num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"Deleted task: {removed['name']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def task_summary(tasks):
    pending_count = 0
    completed_count = 0

    for t in tasks:
        if t["status"] == "Pending":
            pending_count += 1
        elif t["status"] == "Completed":
            completed_count += 1

    print("\n--- Task Summary ---")
    print(f"Pending Tasks: {pending_count}")
    print(f"Completed Tasks: {completed_count}")
    print(f"Total Tasks: {len(tasks)}")


def main():
    tasks = load_tasks()
    while True:
        choice = main_menu()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            view_pending(tasks)
        elif choice == "4":
            filter_by_category(tasks)
        elif choice == "5":
            complete_task(tasks)
        elif choice == "6":
            delete_task(tasks)
        elif choice == "7":
            task_summary(tasks)
        elif choice == "8":
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()