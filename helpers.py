tasks = []


def normalize_priority(priority):
    # resolve status to High/Medium/Low, otherwise return None
    value = priority.strip().lower()
    if value in ["high", "h"]:
        return "High"
    if value in ["medium", "m"]:
        return "Medium"
    if value in ["low", "l"]:
        return "Low"
    return None


def normalize_status(status):
    # resolve status to complete/active, otherwise return None
    value = status.strip().lower()
    if value in ["active", "a"]:
        return "active"
    if value in ["completed", "complete", "c"]:
        return "completed"
    return None


def find_task_by_id(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None

def prompt_for_priority():
    while True:
        priority = input("Enter priority (High/Medium/Low): ").strip()
        normalized = normalize_priority(priority)
        if normalized is not None:
            return normalized
        print("Error: Priority must be High, Medium, or Low.")


def prompt_for_status():
    while True:
        status = input("Enter status filter (active/completed): ").strip()
        normalized = normalize_status(status)
        if normalized is not None:
            return normalized
        print("Error: Status must be active or completed.")
