import pytest

from .user import register_user, login_user

def test_register_user():
    # Test successful registration
    assert register_user("testuser", "testpass") == True
    # Test duplicate registration
    assert register_user("testuser", "testpass") == False
    # Test empty username
    assert register_user("", "testpass") == False
    # Test empty password
    assert register_user("testuser2", "") == False

def test_login_user():
    register_user("loginuser", "loginpass")
    # Test successful login
    assert login_user("loginuser", "loginpass") == True
    # Test wrong password
    assert login_user("loginuser", "wrongpass") == False
    # Test non-existent user
    assert login_user("nonuser", "loginpass") == False
    # Test empty inputs
    assert login_user("", "pass") == False
    assert login_user("user", "") == False