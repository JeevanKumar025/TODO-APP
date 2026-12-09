import json

FILE_NAME = "tasks.json"


def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=2)


def add_task(tasks):
    title = input("Task title: ").strip()
    if title == "":
        print("Title cannot be empty.")
        return
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print("Task added.")


def view_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks yet.")
        return
    print("\nYour tasks:")
    for number, task in enumerate(tasks, start=1):
        mark = "[x]" if task["done"] else "[ ]"
        print(f"{number}. {mark} {task['title']}")


def ask_task_number(tasks):
    if len(tasks) == 0:
        print("No tasks yet.")
        return None
    try:
        number = int(input("Task number: "))
    except ValueError:
        print("Please enter a valid number.")
        return None
    if number < 1 or number > len(tasks):
        print("That task number does not exist.")
        return None
    return number - 1


def mark_done(tasks):
    view_tasks(tasks)
    index = ask_task_number(tasks)
    if index is None:
        return
    tasks[index]["done"] = True
    save_tasks(tasks)
    print("Task marked as done.")


def delete_task(tasks):
    view_tasks(tasks)
    index = ask_task_number(tasks)
    if index is None:
        return
    removed = tasks.pop(index)
    save_tasks(tasks)
    print(f"Deleted: {removed['title']}")


def main():
    tasks = load_tasks()
    while True:
        print("\n===== TO-DO MENU =====")
        print("1. Add task")
        print("2. View tasks")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Quit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()