import pytest

from .post import create_post, list_posts

def test_create_post():
    # Test successful creation
    assert create_post("Test Title", "Test Content", "ADMIN") == "Post created"
    # Test permission denied
    assert create_post("Title", "Content", "USER") == "Permission denied"
    # Test invalid input
    assert create_post("", "Content", "ADMIN") == "Invalid input"
    assert create_post("Title", "", "ADMIN") == "Invalid input"

def test_list_posts():
    posts = list_posts()
    assert isinstance(posts, list)
    # Assuming at least one post from above
    assert len(posts) >= 1