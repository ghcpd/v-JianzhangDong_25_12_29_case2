"""Small CLI to demo the application behaviour. Safe to import in tests."""
from __future__ import annotations

import argparse
import logging
from typing import Any

from .user import register_user, login_user, get_user
from .post import create_post, list_posts


logger = logging.getLogger(__name__)


def demo_create_users_and_post(count: int = 10) -> None:
    for i in range(count):
        username = f"user{i}"
        try:
            register_user(username, "password123")
        except ValueError:
            logger.debug("user %s already exists", username)
        login_user(username, "password123")

    # create an admin and a post
    try:
        register_user("admin", "adminpass", role="ADMIN")
    except ValueError:
        pass
    admin = get_user("admin")
    if admin:
        post = create_post("Hello World", "This is the first post", username="admin", user_role=admin["role"])
        print(post)
    print(list_posts())


def main(argv: Any = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo", action="store_true", help="run demo flow")
    parser.add_argument("--count", type=int, default=10, help="number of demo users to create")
    args = parser.parse_args(argv)
    if args.demo:
        demo_create_users_and_post(args.count)


if __name__ == "__main__":
    main()
