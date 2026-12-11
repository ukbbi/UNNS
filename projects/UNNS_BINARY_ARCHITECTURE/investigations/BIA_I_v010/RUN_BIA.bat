@echo off
cd /d "%~dp0"
python scripts\run_bia10.py
if errorlevel 1 goto end
python scripts\verify_bia10.py
:end
pause
