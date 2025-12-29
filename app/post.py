# post.py
from dataclasses import dataclass, asdict
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)

@dataclass
class Post:
    title: str
    content: str

_posts: List[Post] = []

def create_post(title: str, content: str, user_role: str) -> Dict[str, str]:
    if user_role != "ADMIN":
        logger.debug("Permission denied for user_role: %s", user_role)
        return {"status": "error", "message": "Permission denied"}
    if not title or not content:
        return {"status": "error", "message": "Title and content required"}
    post = Post(title=title, content=content)
    _posts.append(post)
    logger.info("Post created: %s", title)
    return {"status": "ok", "message": "Post created"}

def list_posts() -> List[Dict[str, str]]:
    return [asdict(p) for p in _posts]
