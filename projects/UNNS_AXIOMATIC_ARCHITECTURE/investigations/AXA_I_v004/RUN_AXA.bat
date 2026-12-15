@echo off
cd /d "%~dp0"
python scripts\run_axa4.py
if errorlevel 1 goto end
python scripts\verify_axa4.py
:end
pause
