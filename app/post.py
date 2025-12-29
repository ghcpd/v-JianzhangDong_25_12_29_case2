# post.py
from typing import List, Dict, Any

posts: List[Dict[str, Any]] = []
post_counter = 0

def create_post(title: str, content: str, user_id: str, is_admin: bool) -> str:
    """Create a post with proper access control validation."""
    global post_counter
    
    if not is_admin:
        return "Permission denied"
    
    post_counter += 1
    posts.append({
        "id": post_counter,
        "title": title,
        "content": content,
        "user_id": user_id
    })
    return "Post created"

def list_posts() -> List[Dict[str, Any]]:
    """Return all posts."""
    return posts
