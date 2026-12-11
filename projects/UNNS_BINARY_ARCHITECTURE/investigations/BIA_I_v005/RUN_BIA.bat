@echo off
cd /d "%~dp0"
python scripts\run_bia5.py
if errorlevel 1 goto end
python scripts\verify_bia5.py
:end
pause
