"""Task Management Application

Implemented stories:
US-01 Create Task
US-02 View All Tasks
US-03 Set Task Priority
US-04 Mark Task as Complete
US-05 Filter Tasks by Priority
US-06 Filter Tasks by Status
US-07 Delete Task
US-08 View Task Count Summary
"""

from helpers import find_task_by_id, normalize_priority, prompt_for_priority, prompt_for_status, tasks

PRIORITY_VALUES = ["High", "Medium", "Low"]
STATUS_VALUES = ["active", "completed"]

next_task_id = 1


# this function is written with a help of AI
def add_task(description, priority):
    global next_task_id

    description = description.strip()
    if not description:
        print("Error: Task description cannot be empty.")
        return

    priority = normalize_priority(priority)
    if priority is None:
        print("Error: Priority must be High, Medium, or Low.")
        return

    task = {
        "id": next_task_id,
        "description": description,
        "priority": priority,
        "completed": False,
    }
    tasks.append(task)
    next_task_id += 1

    print(f"Task created successfully. ID: {task['id']}")

# this function is written with a help of AI
def get_filtered_tasks(filter_priority=None, filter_status=None):
    filtered = []

    for task in tasks:
        if filter_priority is not None and task["priority"] != filter_priority:
            continue

        if filter_status == "active" and task["completed"]:
            continue
        if filter_status == "completed" and not task["completed"]:
            continue

        filtered.append(task)

    return filtered

# this function is written with a help of AI
def view_tasks(filter_priority=None, filter_status=None):
    filtered_tasks = get_filtered_tasks(filter_priority, filter_status)

    # ensure correct "no tasks" messages
    if not filtered_tasks:
        if filter_priority is not None and filter_status is None:
            print("No tasks with this priority.")
        elif filter_priority is None and filter_status is not None:
            print("No tasks with this status.")
        else:
            print("No tasks match the selected filter.")
        return

    print("\nID  Priority  Status     Description")
    print("--  --------  ---------  ------------------------------")

    for task in filtered_tasks:
        status = "[DONE]" if task["completed"] else "Active"
        print(f"{task['id']:<3} {task['priority']:<9} {status:<10} {task['description']}")


def set_priority(task_id, new_priority):
    task = find_task_by_id(task_id)
    if task is None:
        print(f"Error: No task found with ID {task_id}.")
        return

    new_priority = normalize_priority(new_priority)
    if new_priority is None:
        print("Error: Priority must be High, Medium, or Low.")
        return

    task["priority"] = new_priority
    print(f"Task {task_id} priority updated to {new_priority}.")


def mark_complete(task_id):
    task = find_task_by_id(task_id)
    if task is None:
        print(f"Error: No task found with ID {task_id}.")
        return

    if task["completed"]:
        print(f"Task {task_id} is already completed.")
        return

    task["completed"] = True
    print(f"Task {task_id} marked as complete.")


def delete_task(task_id):
    task = find_task_by_id(task_id)
    if task is None:
        print(f"Error: No task found with ID {task_id}.")
        return

    confirmation = input(f"Are you sure you want to delete task {task_id}? (Y/N): ").strip().lower()
    while confirmation not in ["y", "n"]:
        confirmation = input("Please enter Y or N: ").strip().lower()

    if confirmation == "n":
        print("Deletion cancelled.")
        return

    tasks.remove(task)
    print(f"Task {task_id} deleted successfully.")

# this function is written with a help of AI
def get_task_summary():
    """Display counts by total, status, and priority."""
    total_tasks = len(tasks)
    completed_count = 0
    active_count = 0
    high_count = 0
    medium_count = 0
    low_count = 0

    for task in tasks:
        if task["completed"]:
            completed_count += 1
        else:
            active_count += 1

        if task["priority"] == "High":
            high_count += 1
        elif task["priority"] == "Medium":
            medium_count += 1
        elif task["priority"] == "Low":
            low_count += 1

    print("\nTASK SUMMARY")
    print("------------")
    print(f"Total tasks: {total_tasks}")
    print(f"Active tasks: {active_count}")
    print(f"Completed tasks: {completed_count}")
    print(f"High priority: {high_count}")
    print(f"Medium priority: {medium_count}")
    print(f"Low priority: {low_count}")

# this function is written with a help of AI
def prompt_for_task_id():
    """Prompt until user enters a valid integer task ID."""
    while True:
        raw = input("Enter task ID: ").strip()
        try:
            return int(raw)
        except ValueError:
            print("Error: Please enter a valid numeric task ID.")

# this function is written with a help of AI
def filter_by_priority_menu():
    """Handle priority filtering menu flow."""
    if not tasks:
        print("No tasks yet.")
        return

    priority = prompt_for_priority()
    print(f"\nTasks filtered by priority: {priority}")
    view_tasks(filter_priority=priority)

    clear = input("\nReturn to viewing all tasks? (Y/N): ").strip().lower()
    while clear not in ["y", "n"]:
        clear = input("Please enter Y or N: ").strip().lower()

    if clear == "y":
        print("\nAll tasks:")
        view_tasks()

# this function is written with a help of AI
def filter_by_status_menu():
    """Handle status filtering menu flow, optionally combined with priority."""
    if not tasks:
        print("No tasks yet.")
        return

    status = prompt_for_status()

    use_priority = input("Apply a priority filter as well? (Y/N): ").strip().lower()
    while use_priority not in ["y", "n"]:
        use_priority = input("Please enter Y or N: ").strip().lower()

    priority = None
    if use_priority == "y":
        priority = prompt_for_priority()

    print("\nFiltered tasks:")
    view_tasks(filter_priority=priority, filter_status=status)

    clear = input("\nReturn to viewing all tasks? (Y/N): ").strip().lower()
    while clear not in ["y", "n"]:
        clear = input("Please enter Y or N: ").strip().lower()

    if clear == "y":
        print("\nAll tasks:")
        view_tasks()

# this function is written with a help of AI
def main_menu():
    """Display menu and handle user choices."""
    while True:
        print("\n==============================")
        print("   TODO LIST MANAGER")
        print("==============================")
        print("1. Add new task")
        print("2. View all tasks")
        print("3. Set task priority")
        print("4. Mark task as complete")
        print("5. Filter by priority")
        print("6. Filter by status")
        print("7. Delete task")
        print("8. View summary")
        print("9. Exit")
        print("==============================")

        choice = input("Choose an option (1-9): ").strip()

        if choice == "1":
            description = input("Enter task description: ")
            priority = prompt_for_priority()
            add_task(description, priority)

        elif choice == "2":
            if not tasks:
                print("No tasks yet")
            else:
                view_tasks()

        elif choice == "3":
            if not tasks:
                print("No tasks yet")
            else:
                task_id = prompt_for_task_id()
                new_priority = prompt_for_priority()
                set_priority(task_id, new_priority)

        elif choice == "4":
            if not tasks:
                print("No tasks yet")
            else:
                task_id = prompt_for_task_id()
                mark_complete(task_id)

        elif choice == "5":
            filter_by_priority_menu()

        elif choice == "6":
            filter_by_status_menu()

        elif choice == "7":
            if not tasks:
                print("No tasks yet")
            else:
                task_id = prompt_for_task_id()
                delete_task(task_id)

        elif choice == "8":
            get_task_summary()

        elif choice == "9":
            print("Exiting Task Manager. Goodbye!")
            break

        else:
            print("Invalid option. Please choose a number from 1 to 9.")


if __name__ == "__main__":
    main_menu()
