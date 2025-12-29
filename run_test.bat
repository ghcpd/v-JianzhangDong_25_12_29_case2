@echo off
REM run_test.bat - Test script for Windows

echo Running tests on Windows...

REM Activate virtual environment if it exists
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
)

REM Set test environment variable
set TEST_PASSWORD=test_secure_password

REM Run pytest
echo Running pytest...
pytest -v app/

if errorlevel 1 (
    echo Tests failed!
    exit /b 1
) else (
    echo Tests completed successfully!
    exit /b 0
)
