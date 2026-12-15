@echo off
cd /d "%~dp0"
python scripts\run_axa3.py
if errorlevel 1 goto end
python scripts\verify_axa3.py
:end
pause
