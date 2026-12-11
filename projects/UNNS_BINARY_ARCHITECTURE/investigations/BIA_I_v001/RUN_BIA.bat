@echo off
cd /d "%~dp0"
python scripts\run_bia.py
if errorlevel 1 goto end
python scripts\verify_bia.py
:end
pause
