from typing import Optional

def read_file(path: str) -> Optional[str]:
    """Read file content with proper error handling."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File {path} not found")
        return None
    except PermissionError:
        print(f"Error: Permission denied reading {path}")
        return None
    except Exception as e:
        print(f"Error reading file {path}: {e}")
        return None

def write_file(path: str, content: str) -> bool:
    """Write content to file with proper error handling."""
    try:
        # Create directory if it doesn't exist
        import os
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    except PermissionError:
        print(f"Error: Permission denied writing to {path}")
        return False
    except Exception as e:
        print(f"Error writing to file {path}: {e}")
        return False
