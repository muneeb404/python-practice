import json
import os

# File name where tasks will be saved
FILENAME = "tasks.json"

def load_tasks():
    """Load tasks from JSON file. Return empty list if file doesn't exist."""
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            return json.load(file)
    return []

def save_tasks(tasks):
    """Save the current list of tasks to JSON file."""
    with open(FILENAME, "w") as file:
        json.dump(tasks, file, indent=4)

def get_next_id(tasks):
    """Generate the next unique ID."""
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1

def display_menu():
    """Show the main menu."""
    print("\n===== TO-DO LIST MANAGER =====")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")
    print("==============================")

def add_task(tasks):
    """Add a new task."""
    print("\n--- Add New Task ---")
    description = input("Enter task description: ").strip()
    
    if not description:
        print("Error: Task description cannot be empty!")
        return

    priority = input("Enter priority (High / Medium / Low) [Medium]: ").strip().capitalize()
    if priority not in ["High", "Medium", "Low"]:
        priority = "Medium"

    due_date = input("Enter due date (optional, press Enter to skip): ").strip()

    new_task = {
        "id": get_next_id(tasks),
        "description": description,
        "priority": priority,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print(f"\nTask added successfully! (ID: {new_task['id']})")

def view_tasks(tasks):
    """Display all tasks."""
    print("\n--- Your Tasks ---")
    
    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        status = "✓ Completed" if task["completed"] else "Pending"
        due = task["due_date"] if task["due_date"] else "No due date"
        print(f"[{task['id']}] {task['description']}")
        print(f"    Priority: {task['priority']} | Due: {due} | Status: {status}")
        print("-" * 50)

def mark_completed(tasks):
    """Mark a task as completed."""
    if not tasks:
        print("\nNo tasks available.")
        return

    view_tasks(tasks)
    
    try:
        task_id = int(input("\nEnter the ID of the task to mark as completed: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            if task["completed"]:
                print("This task is already completed.")
            else:
                task["completed"] = True
                save_tasks(tasks)
                print(f"Task {task_id} marked as completed!")
            return

    print("Task ID not found!")

def delete_task(tasks):
    """Delete a task by ID."""
    if not tasks:
        print("\nNo tasks available.")
        return

    view_tasks(tasks)
    
    try:
        task_id = int(input("\nEnter the ID of the task to delete: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted = tasks.pop(i)
            save_tasks(tasks)
            print(f"Task '{deleted['description']}' deleted successfully!")
            return

    print("Task ID not found!")

def main():
    """Main program loop."""
    tasks = load_tasks()

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_completed(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("\nAll tasks saved. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 5.")

# Start the program
if __name__ == "__main__":
    main()