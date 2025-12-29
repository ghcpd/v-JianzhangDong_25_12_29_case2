import pytest

from app.user import register_user, login_user, get_user, _clear_for_tests


def setup_function():
    _clear_for_tests()


def test_register_and_login():
    uid = register_user("alice", "s3cr3t")
    assert isinstance(uid, str)
    assert login_user("alice", "s3cr3t") is True
    u = get_user("alice")
    assert u["username"] == "alice"


def test_register_duplicate_raises():
    register_user("bob", "pw")
    with pytest.raises(ValueError):
        register_user("bob", "pw2")
