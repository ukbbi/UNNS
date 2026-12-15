@echo off
cd /d "%~dp0"
python scripts\run_axa7.py
if errorlevel 1 goto end
python scripts\verify_axa7.py
:end
pause
