@echo off
cd /d "%~dp0"
python scripts\run_axa10.py
if errorlevel 1 goto end
python scripts\verify_axa10.py
:end
pause
