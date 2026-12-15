@echo off
cd /d "%~dp0"
python scripts\run_axa11.py
if errorlevel 1 goto end
python scripts\verify_axa11.py
:end
pause
