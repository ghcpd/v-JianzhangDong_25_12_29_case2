"""Auto test runner that detects the environment, runs the correct test script,
captures output, and writes a timestamped log including final TEST PASSED/FAILED.
"""
from __future__ import annotations

import os
import platform
import subprocess
from datetime import datetime
from pathlib import Path
import sys

LOG_PATH = Path("logs") / "test_run.log"


def detect_environment() -> str:
    if os.environ.get("IN_DOCKER") or Path("/.dockerenv").exists():
        return "docker"
    system = platform.system().lower()
    if system == "windows":
        return "windows"
    return "unix"


def run_tests_for_env(env: str, extra_args=None) -> int:
    extra_args = extra_args or []
    if env == "docker" or env == "unix":
        cmd = ["bash", "run_test.sh"] + extra_args
    else:
        cmd = ["cmd", "/c", "run_test.bat"] + extra_args

    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return proc.returncode, proc.stdout


def write_log(output: str, exit_code: int) -> None:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    ts = datetime.utcnow().isoformat() + "Z"
    status = "TEST PASSED" if exit_code == 0 else "TEST FAILED"
    with LOG_PATH.open("a", encoding="utf-8") as fh:
        fh.write(f"[{ts}] environment={detect_environment()}\n")
        fh.write(output)
        fh.write("\n")
        fh.write(f"[{ts}] {status} (exit_code={exit_code})\n")


def main(argv=None):
    env = detect_environment()
    exit_code, output = run_tests_for_env(env, extra_args=(argv or []))
    write_log(output, exit_code)
    print(output)
    print("TEST PASSED" if exit_code == 0 else "TEST FAILED")
    sys.exit(0 if exit_code == 0 else 1)


if __name__ == "__main__":
    main()
