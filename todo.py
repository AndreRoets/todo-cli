#!/usr/bin/env python3
"""
Simple CLI To-Do App
Usage:
  python todo.py add "Task name"
  python todo.py list
  python todo.py done <task_number>

Notes for your GitHub:
- This shows argument parsing with sys.argv
- It shows basic file I/O (JSON read/write)
- It is intentionally compact and easy to follow
"""

import sys, json, os

TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def cmd_add(task_name):
    tasks = load_tasks()
    tasks.append({"task": task_name, "done": False})
    save_tasks(tasks)
    print(f"Added: {task_name}")

def cmd_list():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one with: python todo.py add "Your task"")
        return
    for i, t in enumerate(tasks, start=1):
        status = "[x]" if t["done"] else "[ ]"
        print(f"{i}. {status} {t['task']}")
    print("\nHow to use:\n- 'add' to create tasks\n- 'done <num>' to mark complete")

def cmd_done(num_str):
    tasks = load_tasks()
    try:
        idx = int(num_str) - 1
        tasks[idx]["done"] = True
        save_tasks(tasks)
        print(f"Marked task {num_str} as done ✔")
    except (ValueError, IndexError):
        print("Invalid task number.")

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return

    action = sys.argv[1]

    if action == "add":
        if len(sys.argv) < 3:
            print("Please provide a task name.")
            return
        cmd_add(" ".join(sys.argv[2:]))

    elif action == "list":
        cmd_list()

    elif action == "done":
        if len(sys.argv) < 3:
            print("Please provide the task number to mark done.")
            return
        cmd_done(sys.argv[2])

    else:
        print("Unknown command.")
        print(__doc__)

if __name__ == "__main__":
    main()
