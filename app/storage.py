# storage.py
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

data_store: Dict[str, Any] = {
    "users": {},
    "posts": []
}

def save_user(user_id: str, user_data: Dict[str, Any]) -> None:
    data_store["users"][user_id] = user_data
    logger.debug("Saved user %s", user_id)

def save_post(post_id: str, post_data: Dict[str, Any]) -> None:
    if not isinstance(post_data, dict):
        raise ValueError("post_data must be a dict")
    data_store["posts"].append({"id": post_id, **post_data})
    logger.debug("Saved post %s", post_id)
