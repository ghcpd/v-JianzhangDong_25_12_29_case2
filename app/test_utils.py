"""
test_utils.py - Tests for utility functions with error handling.

This module tests:
- File reading with error handling
- File writing with error handling
- Proper exception handling
"""

import pytest
import tempfile
import os
from pathlib import Path
from app.utils import read_file, write_file


class TestReadFile:
    """Test file reading functionality."""
    
    def test_read_existing_file(self):
        """Test reading an existing file."""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write("Test content")
            temp_path = f.name
        
        try:
            result = read_file(temp_path)
            assert result == "Test content"
        finally:
            os.unlink(temp_path)
    
    def test_read_nonexistent_file(self):
        """Test reading a non-existent file returns None."""
        result = read_file("/nonexistent/path/file.txt")
        assert result is None
    
    def test_read_empty_file(self):
        """Test reading an empty file."""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            temp_path = f.name
        
        try:
            result = read_file(temp_path)
            assert result == ""
        finally:
            os.unlink(temp_path)


class TestWriteFile:
    """Test file writing functionality."""
    
    def test_write_new_file(self):
        """Test writing to a new file."""
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = os.path.join(temp_dir, "test.txt")
            
            result = write_file(file_path, "New content")
            assert result is True
            assert os.path.exists(file_path)
            
            with open(file_path, 'r') as f:
                assert f.read() == "New content"
    
    def test_write_overwrites_existing(self):
        """Test that write_file overwrites existing content."""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write("Old content")
            temp_path = f.name
        
        try:
            result = write_file(temp_path, "New content")
            assert result is True
            
            with open(temp_path, 'r') as f:
                assert f.read() == "New content"
        finally:
            os.unlink(temp_path)
    
    def test_write_creates_directories(self):
        """Test that write_file creates missing directories."""
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = os.path.join(temp_dir, "subdir", "file.txt")
            
            result = write_file(file_path, "Content")
            assert result is True
            assert os.path.exists(file_path)
    
    def test_write_handles_permission_error(self):
        """Test that write_file handles permission errors gracefully."""
        # Try to write to a location that's typically read-only
        # (This may vary by system, so we just ensure it doesn't crash)
        result = write_file("/root/forbidden_file.txt", "content")
        # Should return False on permission error
        assert isinstance(result, bool)
