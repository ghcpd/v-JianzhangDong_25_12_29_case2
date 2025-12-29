"""Post creation/listing with authorization checks and storage backing."""
from __future__ import annotations

from typing import List, Dict

from .storage import default_storage


def create_post(title: str, content: str, username: str, user_role: str) -> Dict:
    """Create a post authored by `username`. Only ADMIN may create posts.

    Raises:
        PermissionError: if the user_role is not permitted to create posts.
        ValueError: if input is invalid.
    """
    if not title or not content:
        raise ValueError("title and content are required")
    if user_role != "ADMIN":
        raise PermissionError("only ADMIN users can create posts")

    post = {"title": title, "content": content, "author": username}
    post_id = default_storage.save_post(post)
    post["id"] = post_id
    return post


def list_posts() -> List[Dict]:
    return default_storage.list_posts()
