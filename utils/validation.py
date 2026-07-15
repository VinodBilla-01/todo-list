import re

def validate_email(email: str) -> bool:
    """Basic email format validation."""
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(pattern, email) is not None

def validate_password_strength(password: str) -> dict:
    """
    Checks password strength. 
    Requires at least 8 chars, 1 uppercase, 1 lowercase, 1 digit.
    Returns dict with 'valid' boolean and 'message' string.
    """
    if len(password) < 8:
        return {"valid": False, "message": "Password must be at least 8 characters long."}
    if not re.search(r"[A-Z]", password):
        return {"valid": False, "message": "Password must contain at least one uppercase letter."}
    if not re.search(r"[a-z]", password):
        return {"valid": False, "message": "Password must contain at least one lowercase letter."}
    if not re.search(r"\d", password):
        return {"valid": False, "message": "Password must contain at least one digit."}
    
    return {"valid": True, "message": "Strong password."}

def validate_task_fields(title: str, due_date) -> dict:
    """Validates task title and due date."""
    if not title or title.strip() == "":
        return {"valid": False, "message": "Task title cannot be empty."}
    if due_date is None:
        return {"valid": False, "message": "Due date is required."}
    return {"valid": True, "message": ""}
