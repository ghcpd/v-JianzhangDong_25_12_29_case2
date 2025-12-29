@echo off
pytest -q
if %errorlevel%==0 (
  echo TEST PASSED
) else (
  echo TEST FAILED
)
exit /b %errorlevel%
