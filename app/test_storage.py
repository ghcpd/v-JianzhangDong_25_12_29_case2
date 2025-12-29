"""
test_storage.py - Tests for storage module improvements.

This module tests:
- User data storage
- Post data storage
- Data retrieval
"""

import pytest
from app.storage import (
    save_user,
    save_post,
    get_user,
    get_post,
    data_store
)


class TestUserStorage:
    """Test user data storage functionality."""
    
    def setup_method(self):
        """Clear data_store before each test."""
        data_store["users"].clear()
        data_store["posts"].clear()
    
    def test_save_user(self):
        """Test saving user data."""
        user_data = {"name": "John Doe", "email": "john@example.com"}
        save_user("user1", user_data)
        
        assert "user1" in data_store["users"]
        assert data_store["users"]["user1"] == user_data
    
    def test_get_user(self):
        """Test retrieving user data."""
        user_data = {"name": "Jane Doe", "email": "jane@example.com"}
        save_user("user2", user_data)
        
        result = get_user("user2")
        assert result == user_data
    
    def test_get_nonexistent_user(self):
        """Test retrieving non-existent user returns None."""
        result = get_user("nonexistent")
        assert result is None
    
    def test_update_user(self):
        """Test updating existing user data."""
        save_user("user3", {"name": "Old Name"})
        save_user("user3", {"name": "New Name"})
        
        result = get_user("user3")
        assert result["name"] == "New Name"


class TestPostStorage:
    """Test post data storage functionality."""
    
    def setup_method(self):
        """Clear data_store before each test."""
        data_store["users"].clear()
        data_store["posts"].clear()
    
    def test_save_post(self):
        """Test saving post data."""
        post_data = {"title": "Test Post", "content": "Content"}
        save_post(1, post_data)
        
        assert 1 in data_store["posts"]
        assert data_store["posts"][1] == post_data
    
    def test_get_post(self):
        """Test retrieving post data."""
        post_data = {"title": "Another Post", "content": "More content"}
        save_post(2, post_data)
        
        result = get_post(2)
        assert result == post_data
    
    def test_get_nonexistent_post(self):
        """Test retrieving non-existent post returns None."""
        result = get_post(999)
        assert result is None
    
    def test_post_dict_structure(self):
        """Test that posts are stored as dict (not list with dict)."""
        post_data = {"title": "Post", "content": "Content"}
        save_post(1, post_data)
        
        # Should be accessible via integer key, not list
        assert isinstance(data_store["posts"], dict)
        assert data_store["posts"][1] == post_data
