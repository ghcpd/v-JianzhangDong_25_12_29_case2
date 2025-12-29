# user.py
"""User management with secure password storage and validation.

This module delegates persistence to `app.storage` and stores passwords
using PBKDF2 (stdlib) with a per-user salt.
"""
from __future__ import annotations

import hashlib
import os
from typing import Dict, Optional

from app import storage

PBKDF2_ITERATIONS = 100_000


def _hash_password(password: str, salt: bytes) -> str:
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, PBKDF2_ITERATIONS).hex()


def register_user(username: str, password: str) -> bool:
    """Register a new user.

    Returns True on success, False if the username already exists.
    """
    if not username or not password:
        raise ValueError("username and password must be non-empty")

    if storage.user_exists(username):
        return False

    salt = os.urandom(16)
    pw_hash = _hash_password(password, salt)
    storage.save_user(username, {"password_hash": pw_hash, "salt": salt.hex()})
    return True


def login_user(username: str, password: str) -> bool:
    """Validate username/password. Returns True when credentials match."""
    user = storage.get_user(username)
    if not user:
        return False
    salt = bytes.fromhex(user.get("salt", ""))
    return user.get("password_hash") == _hash_password(password, salt)


def get_user(username: str) -> Optional[Dict[str, str]]:
    """Return stored user metadata (never return raw password)."""
    return storage.get_user(username)
