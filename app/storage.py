"""Storage module for managing in-memory data storage."""
from typing import Dict, Any

data_store: Dict[str, Any] = {
    "users": {},
    "posts": {}
}

def save_user(user_id: str, user_data: Dict[str, Any]) -> None:
    """Save or update user data in storage."""
    data_store["users"][user_id] = user_data

def save_post(post_id: int, post_data: Dict[str, Any]) -> None:
    """Save or update post data in storage."""
    data_store["posts"][post_id] = post_data

def get_user(user_id: str) -> Dict[str, Any] | None:
    """Retrieve user data from storage."""
    return data_store["users"].get(user_id)

def get_post(post_id: int) -> Dict[str, Any] | None:
    """Retrieve post data from storage."""
    return data_store["posts"].get(post_id)
