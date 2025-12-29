#!/usr/bin/env python3
"""Auto-run tests for the current environment and save logs.

Detects Windows, Linux/macOS, or Docker and runs the appropriate test
script. Writes timestamped output to logs/test_run.log and prints a final
status line: TEST PASSED or TEST FAILED.
"""
from __future__ import annotations

import os
import platform
import subprocess
import sys
from datetime import datetime

LOG_PATH = os.path.join("logs", "test_run.log")


def detect_environment() -> str:
    if os.path.exists("/.dockerenv"):
        return "docker"
    system = platform.system().lower()
    if system == "windows":
        return "windows"
    return "unix"


def run_command(cmd: str) -> int:
    proc = subprocess.run(cmd, shell=True)
    return proc.returncode


def main() -> int:
    env = detect_environment()
    if env == "windows":
        cmd = "run_test.bat"
    else:
        cmd = "./run_test.sh"

    ts = datetime.utcnow().isoformat() + "Z"
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)

    with open(LOG_PATH, "a", encoding="utf-8") as fh:
        fh.write(f"[{ts}] Running tests (env={env})\n")
        rc = run_command(cmd)
        status = "TEST PASSED" if rc == 0 else "TEST FAILED"
        fh.write(status + "\n")

    print(status)
    return 0 if rc == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
