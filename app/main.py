# main.py
import os
import sys

# Add parent directory to path for proper imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.user import register_user, login_user
from app.post import create_post, list_posts

def main():
    """Main function demonstrating user registration and post creation."""
    # Use environment variable for test password instead of hardcoding
    test_password = os.getenv("TEST_PASSWORD", "test_secure_password")
    
    for i in range(10):
        username = f"user{i}"
        register_user(username, test_password)
        login_user(username, test_password)
    
    # Create post with proper authentication (user_id and admin flag)
    print(create_post("Hello World", "This is the first post", "user0", True))
    print(list_posts())

if __name__ == "__main__":
    main()
