"""User management (secure, thread-safe, minimal API).

This module intentionally keeps an in-memory store for the exercise but
stores hashed passwords and provides a small, well-typed API that raises
clear exceptions on invalid usage. A real application should use a
persistent, audited user store.
"""
from __future__ import annotations

import threading
import uuid
from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Optional

from passlib.hash import bcrypt


@dataclass
class User:
    id: str
    username: str
    password_hash: str
    role: str
    created_at: str


_users_lock = threading.Lock()
_users_db: Dict[str, User] = {}


def register_user(username: str, password: str, role: str = "USER") -> str:
    """Register a new user and return the user id.

    Raises:
        ValueError: if username or password are invalid or user exists.
    """
    if not username or not password:
        raise ValueError("username and password are required")

    with _users_lock:
        if username in _users_db:
            raise ValueError("user already exists")
        user_id = str(uuid.uuid4())
        hashed = bcrypt.hash(password)
        user = User(id=user_id, username=username, password_hash=hashed, role=role, created_at=datetime.utcnow().isoformat())
        _users_db[username] = user
    return user_id


def login_user(username: str, password: str) -> bool:
    """Verify username/password. Returns True on success, False otherwise."""
    with _users_lock:
        user = _users_db.get(username)
        if not user:
            return False
        return bcrypt.verify(password, user.password_hash)


def get_user(username: str) -> Optional[Dict[str, str]]:
    """Return a public-safe snapshot of a user (no password hash)."""
    with _users_lock:
        user = _users_db.get(username)
        if not user:
            return None
        return {"id": user.id, "username": user.username, "role": user.role, "created_at": user.created_at}


# helper used by tests only
def _clear_for_tests() -> None:
    with _users_lock:
        _users_db.clear()
