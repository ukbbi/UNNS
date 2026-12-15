@echo off
cd /d "%~dp0"
python scripts\run_axa8.py
if errorlevel 1 goto end
python scripts\verify_axa8.py
:end
pause
