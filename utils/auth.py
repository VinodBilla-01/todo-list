import bcrypt
import streamlit as st
import uuid
from datetime import datetime
from utils.database import load_users, save_users, get_user_by_email

def hash_password(password: str) -> str:
    """Hashes a password using bcrypt."""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def verify_password(password: str, hashed_password: str) -> bool:
    """Verifies a password against its hash."""
    return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))

def login_user(email: str, password: str) -> bool:
    """Attempts to log in a user. Sets session state if successful."""
    user = get_user_by_email(email)
    if user and verify_password(password, user.get("password")):
        st.session_state["logged_in"] = True
        st.session_state["user_id"] = user.get("id")
        st.session_state["username"] = user.get("username")
        st.session_state["email"] = user.get("email")
        return True
    return False

def register_user(username: str, email: str, password: str) -> bool:
    """Registers a new user if the email doesn't exist."""
    if get_user_by_email(email):
        return False # Email already exists
        
    users = load_users()
    new_user = {
        "id": str(uuid.uuid4()),
        "username": username,
        "email": email,
        "password": hash_password(password),
        "created_at": datetime.now().isoformat()
    }
    users.append(new_user)
    return save_users(users)

def logout_user():
    """Clears session state to log out."""
    for key in ["logged_in", "user_id", "username", "email"]:
        if key in st.session_state:
            del st.session_state[key]
            
def is_authenticated() -> bool:
    """Checks if a user is currently logged in."""
    return st.session_state.get("logged_in", False)
