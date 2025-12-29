# Project

This repository contains a small application and automated test/run scripts.

## Generated files

- `run_test.sh` - Runs tests on Linux/macOS and prints TEST PASSED/TEST FAILED.
- `run_test.bat` - Runs tests on Windows and prints TEST PASSED/TEST FAILED.
- `auto_test.py` - Detects environment and runs the appropriate test script, logging output to `logs/test_run.log` with timestamps and final status.
- `setup.sh` - Sets up a Python virtual environment and installs requirements (Linux/macOS).
- `Dockerfile` - Simple image to run tests inside Docker.
- `requirements.txt` - Python dependencies (includes `pytest`).
- `tests/` - Pytest-based unit tests.
- `report.json` - Structured report of identified technical debt and fixes.

## Setup

Linux/macOS:

1. ./setup.sh
2. source .venv/bin/activate
3. ./run_test.sh

Windows:

1. python -m venv .venv
2. .\.venv\Scripts\activate
3. run_test.bat

Docker:

1. docker build -t app-test .
2. docker run --rm app-test

## Using `auto_test.py`

Run `python auto_test.py`. Logs are appended to `logs/test_run.log` with a timestamp and a final line `TEST PASSED` or `TEST FAILED`.

## Interpreting Logs

Open `logs/test_run.log` and check the last entry. Entries contain an ISO timestamp and either `TEST PASSED` or `TEST FAILED`.
