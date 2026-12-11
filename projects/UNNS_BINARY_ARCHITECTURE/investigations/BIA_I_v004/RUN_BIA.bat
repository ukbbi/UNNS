@echo off
cd /d "%~dp0"
python scripts\run_bia4.py
if errorlevel 1 goto end
python scripts\verify_bia4.py
:end
pause
