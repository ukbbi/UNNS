@echo off
cd /d "%~dp0"
where py >nul 2>&1
if errorlevel 1 (
  python src\run_all.py
) else (
  py -3 src\run_all.py
)
set "RC=%ERRORLEVEL%"
pause
exit /b %RC%
