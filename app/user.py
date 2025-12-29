# user.py
from typing import Dict, Any
import hashlib
import base64
import logging
import secrets

logger = logging.getLogger(__name__)

# Store password metadata (salt, hash) instead of plaintext
users_db: Dict[str, Dict[str, str]] = {}  # username -> {"salt":..., "hash":...}


def _hash_password(password: str, salt: bytes = None) -> Dict[str, str]:
    """Hash a password using PBKDF2-HMAC-SHA256 and return base64-encoded salt and hash."""
    if salt is None:
        salt = secrets.token_bytes(16)
    hash_bytes = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return {"salt": base64.b64encode(salt).decode("ascii"), "hash": base64.b64encode(hash_bytes).decode("ascii")}


def _verify_password(stored: Dict[str, str], password: str) -> bool:
    """Verify the provided password against stored salt and hash."""
    salt = base64.b64decode(stored["salt"].encode("ascii"))
    expected_hash = base64.b64decode(stored["hash"].encode("ascii"))
    hash_bytes = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return secrets.compare_digest(hash_bytes, expected_hash)


def register_user(username: str, password: str) -> bool:
    """Register a new user with a hashed password."""
    if username in users_db:
        logger.debug("Register failed: user exists %s", username)
        return False
    users_db[username] = _hash_password(password)
    logger.info("User registered: %s", username)
    return True


def login_user(username: str, password: str) -> bool:
    """Authenticate a user by username and password."""
    stored = users_db.get(username)
    if not stored:
        logger.debug("Login failed: user not found %s", username)
        return False
    if not _verify_password(stored, password):
        logger.debug("Login failed: invalid password %s", username)
        return False
    logger.info("User logged in: %s", username)
    return True
