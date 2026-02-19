"""
Authentication module for user management
"""
import json
import hashlib
import datetime
import os

USERS_FILE = "users.json"

def load_users():
    """Load users from JSON file"""
    try:
        if os.path.exists(USERS_FILE):
            with open(USERS_FILE, "r") as f:
                return json.load(f)
        return {}
    except Exception as e:
        print(f"Error loading users: {e}")
        return {}

def save_users(users):
    """Save users to JSON file"""
    try:
        with open(USERS_FILE, "w") as f:
            json.dump(users, f, indent=2)
        return True
    except Exception as e:
        print(f"Error saving users: {e}")
        return False

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def authenticate_user(username, password):
    """Authenticate user credentials"""
    users = load_users()
    if username in users:
        return users[username]["password"] == hash_password(password)
    return False

def register_user(username, password):
    """Register a new user"""
    users = load_users()
    if username in users:
        return False
    users[username] = {
        "password": hash_password(password),
        "created_at": datetime.datetime.now().isoformat()
    }
    return save_users(users)

def get_user_info(username):
    """Get user information"""
    users = load_users()
    if username in users:
        return {
            "username": username,
            "created_at": users[username].get("created_at", "")
        }
    return None
