import pytest
from app import user


def test_register_and_login():
    user.users_db.clear()
    assert user.register_user("alice", "s3cr3t")
    assert not user.register_user("alice", "s3cr3t")
    assert user.login_user("alice", "s3cr3t")
    assert not user.login_user("alice", "wrong")
    stored = user.users_db["alice"]
    assert "hash" in stored and "salt" in stored
    assert stored["hash"] != "s3cr3t"  
