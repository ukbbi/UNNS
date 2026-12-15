@echo off
cd /d "%~dp0"
python scripts\run_axa1.py
if errorlevel 1 goto end
python scripts\verify_axa1.py
:end
pause
