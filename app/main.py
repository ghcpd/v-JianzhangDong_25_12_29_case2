# main.py
import logging
import os

from user import register_user, login_user
from post import create_post, list_posts

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main():
    default_password = os.environ.get("DEFAULT_TEST_PASSWORD", "password123")
    for i in range(10):
        username = f"user{i}"
        register_user(username, default_password)
        login_user(username, default_password)
    
    logger.info("Create post result: %s", create_post("Hello World", "This is the first post", "ADMIN"))
    logger.info("Posts: %s", list_posts())

if __name__ == "__main__":
    main()
