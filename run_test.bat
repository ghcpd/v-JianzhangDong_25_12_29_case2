@echo off
REM Run tests on Windows
pytest -q
exit /b %errorlevel%
