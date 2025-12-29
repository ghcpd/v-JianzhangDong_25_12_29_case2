# user.py
from typing import Dict
import hashlib

users_db: Dict[str, str] = {}  # username -> hashed_password

def _hash_password(password: str) -> str:
    """Hash password using SHA-256 for secure storage."""
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username: str, password: str) -> bool:
    """Register a new user with hashed password."""
    if username in users_db:
        return False
    users_db[username] = _hash_password(password)
    return True

def login_user(username: str, password: str) -> bool:
    """Authenticate user by verifying hashed password."""
    if username not in users_db:
        return False
    if users_db[username] != _hash_password(password):
        return False
    return True
