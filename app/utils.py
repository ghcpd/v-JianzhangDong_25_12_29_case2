# utils.py
from typing import Optional
import logging

logger = logging.getLogger(__name__)

def read_file(path: str, encoding: str = "utf-8") -> Optional[str]:
    try:
        with open(path, "r", encoding=encoding) as f:
            return f.read()
    except Exception as e:
        logger.exception("Failed to read file %s: %s", path, e)
        return None

def write_file(path: str, content: str, encoding: str = "utf-8") -> bool:
    try:
        with open(path, "w", encoding=encoding) as f:
            f.write(content)
        return True
    except Exception as e:
        logger.exception("Failed to write file %s: %s", path, e)
        return False
