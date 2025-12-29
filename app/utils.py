"""Small safe file helpers used by the project and tests."""
from __future__ import annotations

from typing import Optional


def read_file(path: str, encoding: str = "utf-8") -> str:
    """Read a file and return its content. Raises OSError on failure."""
    with open(path, "r", encoding=encoding) as f:
        return f.read()


def write_file(path: str, content: str, encoding: str = "utf-8") -> None:
    """Write content to path, replacing existing content."""
    with open(path, "w", encoding=encoding) as f:
        f.write(content)


def safe_read(path: str) -> Optional[str]:
    """Wrapper that returns None instead of raising for convenience in scripts/tests."""
    try:
        return read_file(path)
    except OSError:
        return None
