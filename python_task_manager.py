"""
NEXORA TASK MANAGER
A feature-rich terminal task manager using only Python's standard library.
Run: python python_task_manager.py
"""

import json
from pathlib import Path
from datetime import datetime

DATA_FILE = Path("nexora_tasks.json")


def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: task data could not be read. Starting with an empty list.")
        return []


def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def next_id(tasks):
    return max((task["id"] for task in tasks), default=0) + 1


def show_tasks(tasks, include_done=True):
    visible = [t for t in tasks if include_done or not t["done"]]
    if not visible:
        print("\nNo tasks to display.")
        return
    print("\n" + "-" * 76)
    print(f"{'ID':<5}{'STATUS':<12}{'PRIORITY':<12}{'TASK':<30}{'CREATED':<12}")
    print("-" * 76)
    for task in visible:
        status = "Done" if task["done"] else "Pending"
        print(f"{task['id']:<5}{status:<12}{task['priority']:<12}"
              f"{task['title'][:28]:<30}{task['created']:<12}")
    print("-" * 76)


def add_task(tasks):
    title = input("Task title: ").strip()
    if not title:
        print("A task title cannot be empty.")
        return
    description = input("Description (optional): ").strip()
    priority = input("Priority [low/medium/high]: ").strip().lower()
    if priority not in {"low", "medium", "high"}:
        priority = "medium"
    tasks.append({
        "id": next_id(tasks),
        "title": title,
        "description": description,
        "priority": priority,
        "done": False,
        "created": datetime.now().strftime("%Y-%m-%d")
    })
    save_tasks(tasks)
    print("Task added successfully!")


def complete_task(tasks):
    show_tasks(tasks, include_done=False)
    try:
        task_id = int(input("Enter task ID to mark complete: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print("Task marked as complete.")
            return
    print("Task ID not found.")


def delete_task(tasks):
    show_tasks(tasks)
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            confirm = input(f"Delete '{task['title']}'? [y/N]: ").strip().lower()
            if confirm == "y":
                tasks.pop(index)
                save_tasks(tasks)
                print("Task deleted.")
            else:
                print("Deletion cancelled.")
            return
    print("Task ID not found.")


def search_tasks(tasks):
    query = input("Search title or description: ").strip().lower()
    matches = [
        t for t in tasks
        if query in t["title"].lower() or query in t["description"].lower()
    ]
    show_tasks(matches)


def show_stats(tasks):
    total = len(tasks)
    done = sum(task["done"] for task in tasks)
    pending = total - done
    print("\nTASK STATISTICS")
    print(f"Total tasks:      {total}")
    print(f"Completed:        {done}")
    print(f"Pending:          {pending}")
    print(f"Completion rate:  {(done / total * 100):.1f}%" if total else
          "Completion rate:  0.0%")


def main():
    tasks = load_tasks()
    actions = {
        "1": lambda: add_task(tasks),
        "2": lambda: show_tasks(tasks),
        "3": lambda: complete_task(tasks),
        "4": lambda: delete_task(tasks),
        "5": lambda: search_tasks(tasks),
        "6": lambda: show_stats(tasks),
        "7": lambda: show_tasks(tasks, include_done=False),
    }
    while True:
        print("""
╔══════════════════════════════════════╗
║          NEXORA TASK MANAGER         ║
╠══════════════════════════════════════╣
║  1. Add a task                       ║
║  2. View all tasks                   ║
║  3. Complete a task                  ║
║  4. Delete a task                    ║
║  5. Search tasks                     ║
║  6. View statistics                  ║
║  7. View pending tasks               ║
║  0. Exit                             ║
╚══════════════════════════════════════╝
""")
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Your tasks are saved. Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid option. Choose 0 to 7.")


if __name__ == "__main__":
    main()
