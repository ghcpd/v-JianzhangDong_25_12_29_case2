# storage.py
"""In-memory thread-safe storage used by the application modules.

This is intentionally simple (in-memory) for the exercise, but provides a
single API surface for users and posts.
"""
from __future__ import annotations

import threading
from typing import Any, Dict, List, Optional

_lock = threading.RLock()

_data_store: Dict[str, Any] = {"users": {}, "posts": []}


def save_user(user_id: str, user_data: Dict[str, str]) -> None:
    with _lock:
        _data_store["users"][user_id] = user_data


def get_user(user_id: str) -> Optional[Dict[str, str]]:
    with _lock:
        return _data_store["users"].get(user_id)


def user_exists(user_id: str) -> bool:
    with _lock:
        return user_id in _data_store["users"]


def save_post(post: Dict[str, str]) -> None:
    with _lock:
        _data_store["posts"].append(post)


def get_posts() -> List[Dict[str, str]]:
    with _lock:
        return list(_data_store["posts"])


def clear_all() -> None:
    """Clear storage (test helper)."""
    with _lock:
        _data_store["users"].clear()
        _data_store["posts"].clear()
