import json
import os
from pathlib import Path
from typing import List, Dict, Any

# Define paths
DB_DIR = Path("database")
USERS_FILE = DB_DIR / "users.json"
TASKS_FILE = DB_DIR / "tasks.json"

def init_db():
    """Initialize database files if they don't exist."""
    DB_DIR.mkdir(exist_ok=True)
    if not USERS_FILE.exists():
        with open(USERS_FILE, "w") as f:
            json.dump([], f)
    if not TASKS_FILE.exists():
        with open(TASKS_FILE, "w") as f:
            json.dump([], f)

def _read_json(file_path: Path) -> List[Dict[str, Any]]:
    """Helper to read json files."""
    try:
        with open(file_path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def _write_json(file_path: Path, data: List[Dict[str, Any]]) -> bool:
    """Helper to write json files."""
    try:
        with open(file_path, "w") as f:
            json.dump(data, f, indent=4)
        return True
    except Exception as e:
        print(f"Error writing to {file_path}: {e}")
        return False

# --- User Operations ---

def load_users() -> List[Dict[str, Any]]:
    return _read_json(USERS_FILE)

def save_users(users: List[Dict[str, Any]]) -> bool:
    return _write_json(USERS_FILE, users)

def get_user_by_email(email: str) -> Dict[str, Any]:
    users = load_users()
    for user in users:
        if user.get("email") == email:
            return user
    return None

def get_user_by_id(user_id: str) -> Dict[str, Any]:
    users = load_users()
    for user in users:
        if user.get("id") == user_id:
            return user
    return None

def update_user(user_id: str, updated_data: Dict[str, Any]) -> bool:
    users = load_users()
    for i, user in enumerate(users):
        if user.get("id") == user_id:
            users[i].update(updated_data)
            return save_users(users)
    return False

# --- Task Operations ---

def load_tasks() -> List[Dict[str, Any]]:
    return _read_json(TASKS_FILE)

def save_tasks(tasks: List[Dict[str, Any]]) -> bool:
    return _write_json(TASKS_FILE, tasks)

def get_user_tasks(user_id: str) -> List[Dict[str, Any]]:
    tasks = load_tasks()
    return [task for task in tasks if task.get("user_id") == user_id]

def add_task(task: Dict[str, Any]) -> bool:
    tasks = load_tasks()
    tasks.append(task)
    return save_tasks(tasks)

def update_task(task_id: str, user_id: str, updated_data: Dict[str, Any]) -> bool:
    tasks = load_tasks()
    for i, task in enumerate(tasks):
        if task.get("id") == task_id and task.get("user_id") == user_id:
            tasks[i].update(updated_data)
            return save_tasks(tasks)
    return False

def delete_task(task_id: str, user_id: str) -> bool:
    tasks = load_tasks()
    initial_length = len(tasks)
    tasks = [task for task in tasks if not (task.get("id") == task_id and task.get("user_id") == user_id)]
    if len(tasks) < initial_length:
        return save_tasks(tasks)
    return False

# Ensure db files exist on load
init_db()
