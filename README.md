# oswe-mini-m23a1s255 — Technical-debt fixes and repro

✅ What I changed
- Secured user passwords (bcrypt), added thread-safe in-memory storage.
- Reworked post APIs to use storage and raise proper errors for authorization.
- Added comprehensive unit tests (pytest) and cross-platform test runners.
- Added automation: `auto_test.py`, `run_test.sh`, `run_test.bat`, `setup.sh`.
- Added Dockerfile for reproducible runs and `report.json` documenting fixes.

Project layout (key files)

- `app/` — application package (refactored)
  - `user.py`, `post.py`, `storage.py`, `utils.py`, `main.py`
- `tests/` — pytest test-suite
- `report.json` — structured technical-debt report
- `run_test.sh`, `run_test.bat` — platform test runners
- `auto_test.py` — detects environment and runs appropriate test script; writes `logs/test_run.log`
- `Dockerfile`, `setup.sh` — environment replication

Quick start (Linux / macOS)

1. Create virtualenv and install deps:

   ./setup.sh

2. Run tests:

   ./run_test.sh

3. Run the automatic tester (detects environment):

   python auto_test.py


Quick start (Windows PowerShell)

1. Install dependencies (example):
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt

2. Run tests:
   .\run_test.bat

3. Run the automatic tester:
   python auto_test.py


Docker

- Build: docker build -t oswe-mini:latest .
- Run tests inside container (default): docker run --rm oswe-mini:latest

Logs

- `logs/test_run.log` contains timestamped test output and a final line with `TEST PASSED` or `TEST FAILED`.

How to use `auto_test.py`

- `python auto_test.py` — detects OS/Docker and runs the appropriate test script.
- Output is printed to stdout and appended to `logs/test_run.log` with an ISO timestamp and final status.

Notes & rationale

- The in-memory storage is still ephemeral (intended for this kata). For production, swap `default_storage` for a persistent implementation.
- Passwords are hashed with `passlib[bcrypt]` and no plaintext password is retained.

If you want, I can open a PR with these changes, add CI config (GitHub Actions), or help split the storage into a pluggable backend. 
