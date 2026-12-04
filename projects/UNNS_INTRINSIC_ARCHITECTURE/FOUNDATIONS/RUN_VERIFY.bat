@echo off
cd /d "%~dp0"
where py >nul 2>&1
if errorlevel 1 (
  python tools\verify.py
) else (
  py -3 tools\verify.py
)
set "RC=%ERRORLEVEL%"
pause
exit /b %RC%
