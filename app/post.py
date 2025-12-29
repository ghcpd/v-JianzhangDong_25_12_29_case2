# post.py
from .storage import data_store

posts = data_store["posts"]

def create_post(title: str, content: str, user_role: str) -> str:
    if not title or not content:
        return "Invalid input"
    if user_role != "ADMIN":
        return "Permission denied"
    posts.append({"title": title, "content": content})
    return "Post created"

def list_posts() -> list:
    return posts
