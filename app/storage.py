"""In-memory storage with a minimal, thread-safe API.

This is intentionally simple for the kata — production systems should use
durable storage. The API provides small abstractions to keep the rest of
the codebase decoupled from the underlying representation.
"""
from __future__ import annotations

import threading
import uuid
from typing import Dict, List, Optional
from datetime import datetime


class Storage:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._users: Dict[str, Dict] = {}
        self._posts: List[Dict] = []

    def save_user(self, user_id: str, user_data: Dict) -> None:
        with self._lock:
            self._users[user_id] = dict(user_data)

    def get_user(self, user_id: str) -> Optional[Dict]:
        with self._lock:
            return dict(self._users.get(user_id)) if user_id in self._users else None

    def save_post(self, post_data: Dict) -> str:
        """Save a post and return its generated id."""
        with self._lock:
            post_id = str(uuid.uuid4())
            record = dict(post_data)
            record.update({"id": post_id, "created_at": datetime.utcnow().isoformat()})
            self._posts.append(record)
        return post_id

    def list_posts(self) -> List[Dict]:
        with self._lock:
            return [dict(p) for p in self._posts]

    def clear(self) -> None:
        with self._lock:
            self._users.clear()
            self._posts.clear()


# module-level single instance (easy to replace with real DB later)
default_storage = Storage()
