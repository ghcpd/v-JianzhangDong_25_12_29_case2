"""
test_user.py - Tests for user module security fixes.

This module tests:
- Password hashing functionality
- User registration
- User authentication
"""

import pytest
from app.user import register_user, login_user, _hash_password, users_db


class TestPasswordHashing:
    """Test password hashing functionality."""
    
    def test_hash_password_not_plaintext(self):
        """Verify passwords are hashed, not stored as plaintext."""
        password = "test_password_123"
        hashed = _hash_password(password)
        
        # Hash should not equal plaintext
        assert hashed != password
        # Hash should be consistent
        assert hashed == _hash_password(password)
        # Hash should be 64 characters (SHA-256 hex)
        assert len(hashed) == 64
    
    def test_different_passwords_different_hashes(self):
        """Verify different passwords produce different hashes."""
        hash1 = _hash_password("password1")
        hash2 = _hash_password("password2")
        assert hash1 != hash2


class TestUserRegistration:
    """Test user registration functionality."""
    
    def setup_method(self):
        """Clear users_db before each test."""
        users_db.clear()
    
    def test_register_new_user(self):
        """Test successful user registration."""
        result = register_user("testuser", "secure_password")
        assert result is True
        assert "testuser" in users_db
    
    def test_register_duplicate_user(self):
        """Test that duplicate usernames are rejected."""
        register_user("testuser", "password1")
        result = register_user("testuser", "password2")
        assert result is False
    
    def test_password_stored_hashed(self):
        """Verify password is stored as hash, not plaintext."""
        password = "secure_password"
        register_user("testuser", password)
        
        # Password should be hashed
        assert users_db["testuser"] != password
        # Should be a valid hash
        assert len(users_db["testuser"]) == 64


class TestUserLogin:
    """Test user authentication functionality."""
    
    def setup_method(self):
        """Clear users_db and register a test user."""
        users_db.clear()
        register_user("testuser", "correct_password")
    
    def test_login_success(self):
        """Test successful login with correct credentials."""
        result = login_user("testuser", "correct_password")
        assert result is True
    
    def test_login_wrong_password(self):
        """Test login fails with wrong password."""
        result = login_user("testuser", "wrong_password")
        assert result is False
    
    def test_login_nonexistent_user(self):
        """Test login fails for non-existent user."""
        result = login_user("nonexistent", "any_password")
        assert result is False
