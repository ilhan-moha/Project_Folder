from datetime import datetime
def validate_task_title(title):
    if isinstance(title, str):
        if len(title.strip()) > 0:
            return True

    print("Invalid task title. It cannot be empty.")
    return False
    
def validate_task_description(description):
    if isinstance(description, str):
        return True
    print("Invalid task description. It must be text.")
    return False
    
def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        print("Invalid due date format. Use YYYY-MM-DD.")
        return False