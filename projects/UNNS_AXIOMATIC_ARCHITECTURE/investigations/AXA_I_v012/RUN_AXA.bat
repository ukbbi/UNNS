@echo off
cd /d "%~dp0"
python scripts\run_axa12.py
if errorlevel 1 goto end
python scripts\verify_axa12.py
:end
pause
