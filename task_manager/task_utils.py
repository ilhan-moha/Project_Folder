from datetime import datetime
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    if (validate_task_title(title) and 
        validate_task_description(description) and 
        validate_due_date(due_date)):

        new_task = {
            "title": title,
            "description": description,
            "due_date": due_date,
            "completed": False
        }
        tasks.append(new_task)
    print("Task added successfully!")
    return True
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    try:
        idx = int(index)
        if 0 <= idx < len(tasks):
            tasks[idx]["completed"] = True
            print("Task marked as complete!")
            return True
        else:
            print("Invalid task index.")
    except ValueError:
        print("Invalid task index. Please enter a valid integer.")
        return False

# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
   pending_found = False
   print("\n--- Pending Tasks ---")

   for i, task in enumerate(tasks):
       if not task["completed"]:
           print(f"{i}. {task['title']} - {task['description']} (Due: {task['due_date']})")
           pending_found = True
   if not pending_found:
       print("No pending tasks.")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    total = len(tasks)
    if total == 0:
      return 0.0
    completed_count = sum(1 for task in tasks if task["completed"])
    progress = (completed_count / total) * 100
    print(f"Progress: {progress:.2f}%")
    return progress