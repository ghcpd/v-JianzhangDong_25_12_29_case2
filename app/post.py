# post.py
"""Post creation/listing with central storage and permission checks."""
from __future__ import annotations

import uuid
from typing import Dict, List

from app import storage


def create_post(title: str, content: str, author: str, user_role: str) -> Dict[str, str]:
    """Create a post only if the user has ADMIN role.

    Raises PermissionError for insufficient privilege and ValueError for
    invalid input. Returns the created post dict on success.
    """
    if not title or not content:
        raise ValueError("title and content must be provided")

    if user_role != "ADMIN":
        raise PermissionError("user does not have permission to create posts")

    post = {"id": str(uuid.uuid4()), "title": title, "content": content, "author": author}
    storage.save_post(post)
    return post


def list_posts() -> List[Dict[str, str]]:
    return storage.get_posts()
