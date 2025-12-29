# utils.py
"""Small utilities with safe file IO."""
from __future__ import annotations

from typing import Optional


def read_file(path: str, encoding: str = "utf-8") -> Optional[str]:
    try:
        with open(path, "r", encoding=encoding) as f:
            return f.read()
    except FileNotFoundError:
        return None


def write_file(path: str, content: str, encoding: str = "utf-8") -> None:
    with open(path, "w", encoding=encoding) as f:
        f.write(content)
