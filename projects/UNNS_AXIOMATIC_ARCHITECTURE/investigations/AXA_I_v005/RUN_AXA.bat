@echo off
cd /d "%~dp0"
python scripts\run_axa5.py
if errorlevel 1 goto end
python scripts\verify_axa5.py
:end
pause
