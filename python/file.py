import sys
import json
import os
from datetime import datetime

FILE_NAME = "file.json"


# ------------------ Helpers ------------------

def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=2)


def get_next_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def find_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


# ------------------ Commands ------------------

def add_task(description):
    tasks = load_tasks()
    task = {
        "id": get_next_id(tasks),
        "description": description,
        "status": "todo",
        "createdAt": now(),
        "updatedAt": now()
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added successfully (ID: {task['id']})")


def update_task(task_id, description):
    tasks = load_tasks()
    task = find_task(tasks, task_id)

    if not task:
        print("Error: Task not found.")
        return

    task["description"] = description
    task["updatedAt"] = now()
    save_tasks(tasks)
    print("Task updated successfully.")


def delete_task(task_id):
    tasks = load_tasks()
    task = find_task(tasks, task_id)

    if not task:
        print("Error: Task not found.")
        return

    tasks.remove(task)
    save_tasks(tasks)
    print("Task deleted successfully.")


def mark_task(task_id, status):
    tasks = load_tasks()
    task = find_task(tasks, task_id)

    if not task:
        print("Error: Task not found.")
        return

    task["status"] = status
    task["updatedAt"] = now()
    save_tasks(tasks)
    print(f"Task marked as {status}.")


def list_tasks(filter_status=None):
    tasks = load_tasks()

    if filter_status:
        tasks = [t for t in tasks if t["status"] == filter_status]

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print(f"[{task['id']}] {task['description']} ({task['status']})")


# ------------------ CLI Handler ------------------

def main():
    if len(sys.argv) < 2:
        print("Usage: task-cli <command> [arguments]")
        return

    command = sys.argv[1]

    try:
        if command == "add":
            add_task(sys.argv[2])

        elif command == "update":
            update_task(int(sys.argv[2]), sys.argv[3])

        elif command == "delete":
            delete_task(int(sys.argv[2]))

        elif command == "mark-in-progress":
            mark_task(int(sys.argv[2]), "in-progress")

        elif command == "mark-done":
            mark_task(int(sys.argv[2]), "done")

        elif command == "list":
            if len(sys.argv) == 3:
                status_map = {
                    "todo": "todo",
                    "done": "done",
                    "in-progress": "in-progress"
                }
                list_tasks(status_map.get(sys.argv[2]))
            else:
                list_tasks()

        else:
            print("Unknown command.")

    except IndexError:
        print("Error: Missing arguments.")
    except ValueError:
        print("Error: Invalid task ID.")


if __name__ == "__main__":
    main()
