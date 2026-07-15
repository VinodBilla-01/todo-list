import pandas as pd
from datetime import datetime, date
from typing import List, Dict, Any
import io

def format_date(date_str: str) -> str:
    """Formats an ISO date string to a more readable format."""
    try:
        dt = datetime.fromisoformat(date_str)
        return dt.strftime("%b %d, %Y")
    except (ValueError, TypeError):
        return "Unknown"
        
def format_datetime(date_str: str) -> str:
    """Formats an ISO datetime string."""
    try:
        dt = datetime.fromisoformat(date_str)
        return dt.strftime("%b %d, %Y %I:%M %p")
    except (ValueError, TypeError):
        return "Unknown"

def get_priority_color(priority: str) -> str:
    """Returns a CSS color code for task priorities."""
    priority = priority.lower()
    if priority == "high":
        return "#ff4b4b" # Streamlit red
    elif priority == "medium":
        return "#ffa421" # Streamlit orange
    else:
        return "#00c04b" # Streamlit green

def get_status_color(status: str) -> str:
    """Returns a CSS color code for task status."""
    if status.lower() == "completed":
        return "#00c04b"
    return "#4b8bf5"

def export_tasks_to_csv(tasks: List[Dict[str, Any]]) -> str:
    """Converts a list of tasks to a CSV string."""
    if not tasks:
        return ""
    df = pd.DataFrame(tasks)
    # Reorder or format columns if necessary
    return df.to_csv(index=False)

def import_tasks_from_csv(csv_file, user_id: str) -> List[Dict[str, Any]]:
    """Reads a CSV file and converts it to a list of task dicts."""
    try:
        df = pd.read_csv(csv_file)
        tasks = df.to_dict(orient="records")
        valid_tasks = []
        import uuid
        from datetime import datetime
        
        for task in tasks:
            # Basic mapping and defaults
            if 'title' not in task or pd.isna(task['title']):
                continue
                
            valid_task = {
                "id": str(uuid.uuid4()),
                "user_id": user_id,
                "title": str(task.get("title", "Imported Task")),
                "description": str(task.get("description", "")) if not pd.isna(task.get("description")) else "",
                "priority": str(task.get("priority", "Medium")).capitalize(),
                "due_date": str(task.get("due_date", datetime.now().date().isoformat())),
                "category": str(task.get("category", "Others")),
                "status": str(task.get("status", "Pending")),
                "created_at": datetime.now().isoformat(),
                "updated_at": datetime.now().isoformat()
            }
            # Ensure valid enums
            if valid_task["priority"] not in ["Low", "Medium", "High"]:
                valid_task["priority"] = "Medium"
            if valid_task["status"] not in ["Pending", "Completed"]:
                valid_task["status"] = "Pending"
            
            valid_tasks.append(valid_task)
            
        return valid_tasks
    except Exception as e:
        print(f"Error importing CSV: {e}")
        return []

def calculate_stats(tasks: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Calculates statistics for a list of tasks."""
    total = len(tasks)
    completed = sum(1 for t in tasks if t.get("status") == "Completed")
    pending = total - completed
    high_priority = sum(1 for t in tasks if t.get("priority") == "High" and t.get("status") != "Completed")
    completion_rate = (completed / total * 100) if total > 0 else 0
    
    return {
        "total": total,
        "completed": completed,
        "pending": pending,
        "high_priority": high_priority,
        "completion_rate": completion_rate
    }
