import os
import tempfile

from app import storage
from app.user import register_user, login_user
from app.post import create_post, list_posts
from app.utils import read_file, write_file


def setup_function():
    storage.clear_all()


def test_register_and_login():
    assert register_user("alice", "secret") is True
    assert register_user("alice", "secret") is False  # duplicate
    assert login_user("alice", "secret") is True
    assert login_user("alice", "wrong") is False


def test_post_permissions_and_storage():
    register_user("admin", "pass")
    # admin should be able to create a post
    post = create_post("t", "c", author="admin", user_role="ADMIN")
    assert post["title"] == "t"
    assert list_posts()

    # non-admin cannot create posts
    register_user("bob", "p")
    try:
        create_post("t2", "c2", author="bob", user_role="USER")
        assert False, "Expected PermissionError"
    except PermissionError:
        pass


def test_utils_read_write(tmp_path):
    p = tmp_path / "sample.txt"
    write_file(str(p), "hello")
    assert read_file(str(p)) == "hello"


def test_main_runs():
    # ensure main() executes without raising
    from app import main as app_main

    app_main.main()
