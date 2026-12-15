@echo off
cd /d "%~dp0"
python scripts\run_axa2.py
if errorlevel 1 goto end
python scripts\verify_axa2.py
:end
pause
