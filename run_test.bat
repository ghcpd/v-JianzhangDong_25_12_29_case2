@echo off
if not exist logs mkdir logs
python -m pytest %*
exit /B %ERRORLEVEL%
