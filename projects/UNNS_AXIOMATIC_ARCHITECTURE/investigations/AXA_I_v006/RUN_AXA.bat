@echo off
cd /d "%~dp0"
python scripts\run_axa6.py
if errorlevel 1 goto end
python scripts\verify_axa6.py
:end
pause
