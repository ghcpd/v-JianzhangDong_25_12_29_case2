# user.py
from typing import Dict
import hashlib

from .storage import data_store

users_db = data_store["users"]

def register_user(username: str, password: str):
    if not username or not password:
        return False
    if username in users_db:
        return False
    users_db[username] = hashlib.sha256(password.encode()).hexdigest()
    return True

def login_user(username: str, password: str):
    if not username or not password:
        return False
    if username not in users_db:
        return False
    if users_db[username] != hashlib.sha256(password.encode()).hexdigest():
        return False
    return True
