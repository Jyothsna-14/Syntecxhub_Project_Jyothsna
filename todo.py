import os

FILE_NAME = "tasks.txt"

# ---------------- FILE HANDLING ----------------

def load_tasks():
    tasks = []

    if not os.path.exists(FILE_NAME):
        return tasks

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) >= 4:
                    task = {
                        "title": parts[0].strip(),
                        "done": parts[1].strip() == "Done",
                        "due_date": parts[2].strip() if parts[2].strip() else None,
                        "tags": [tag.strip() for tag in parts[3].split(",")] if parts[3].strip() else []
                    }
                    tasks.append(task)
    except IOError:
        print("Error reading file.")

    return tasks


def save_tasks(tasks):
    try:
        with open(FILE_NAME, "w") as file:
            for task in tasks:
                status = "Done" if task["done"] else "Not Done"
                due = task["due_date"] if task["due_date"] else ""
                tags = ",".join(task["tags"])
                file.write(f"{task['title']} | {status} | {due} | {tags}\n")
    except IOError:
        print("Error saving tasks.")


# ---------------- TASK OPERATIONS ----------------

def add_task(tasks):
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty!")
        return

    due_date = input("Enter due date (optional): ").strip()
    tags_input = input("Enter tags separated by commas (optional): ").strip()
    tags = [tag.strip() for tag in tags_input.split(",")] if tags_input else []

    task = {
        "title": title,
        "done": False,
        "due_date": due_date if due_date else None,
        "tags": tags
    }

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Not Done"
        due = f" | Due: {task['due_date']}" if task["due_date"] else ""
        tags = f" | Tags: {', '.join(task['tags'])}" if task["tags"] else ""
        print(f"{i}. {task['title']} [{status}]{due}{tags}")


def mark_task_done(tasks):
    view_tasks(tasks)
    try:
        choice = int(input("Enter task number to mark as done: "))
        if 1 <= choice <= len(tasks):
            tasks[choice - 1]["done"] = True
            save_tasks(tasks)
            print("Task marked as done!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_task(tasks):
    view_tasks(tasks)
    try:
        choice = int(input("Enter task number to delete: "))
        if 1 <= choice <= len(tasks):
            removed = tasks.pop(choice - 1)
            save_tasks(tasks)
            print(f"Task '{removed['title']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


# ---------------- MENU ----------------

def show_menu():
    print("\n====== TO-DO LIST MANAGER ======")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Exit")


def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_task_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Exiting... Your tasks are saved.")
            break
        else:
            print("Invalid choice. Please select between 1 and 5.")


if __name__ == "__main__":
    main()
