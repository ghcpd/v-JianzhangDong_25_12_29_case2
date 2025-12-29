# main.py
"""Simple demo runner for the app package."""
from __future__ import annotations

from app.user import register_user, login_user
from app.post import create_post, list_posts


def main() -> None:
    # create demo admin
    register_user("admin", "admin-pass")
    assert login_user("admin", "admin-pass")

    # create several users and an admin post
    for i in range(3):
        username = f"user{i}"
        register_user(username, "password123")
        assert login_user(username, "password123")

    post = create_post("Hello World", "This is the first post", author="admin", user_role="ADMIN")
    print(post)
    print(list_posts())


if __name__ == "__main__":
    main()
