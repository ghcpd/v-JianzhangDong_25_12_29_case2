import pytest

from app.user import register_user, get_user, _clear_for_tests
from app.post import create_post, list_posts
from app.storage import default_storage


def setup_function():
    _clear_for_tests()
    default_storage.clear()


def test_admin_can_create_post():
    register_user("admin", "pw", "ADMIN")
    admin = get_user("admin")
    post = create_post("t", "c", "admin", admin["role"])
    assert post["title"] == "t"
    posts = list_posts()
    assert any(p["id"] == post["id"] for p in posts)


def test_non_admin_cannot_create_post():
    register_user("u", "pw", "USER")
    u = get_user("u")
    with pytest.raises(PermissionError):
        create_post("t", "c", "u", u["role"])
