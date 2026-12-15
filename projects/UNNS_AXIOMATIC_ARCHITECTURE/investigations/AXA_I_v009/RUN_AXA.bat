@echo off
cd /d "%~dp0"
python scripts\run_axa9.py
if errorlevel 1 goto end
python scripts\verify_axa9.py
:end
pause
