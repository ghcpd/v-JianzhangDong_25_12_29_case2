# main.py
from .user import register_user, login_user
from .post import create_post, list_posts

def main():
    for i in range(10):
        username = f"user{i}"
        password = f"pass{i}"
        register_user(username, password)
        login_user(username, password)
    
    print(create_post("Hello World", "This is the first post", "ADMIN"))
    print(list_posts())

if __name__ == "__main__":
    main()
