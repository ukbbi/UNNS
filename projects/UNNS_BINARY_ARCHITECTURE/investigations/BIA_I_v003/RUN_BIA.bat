@echo off
cd /d "%~dp0"
python scripts\run_bia3.py
if errorlevel 1 goto end
python scripts\verify_bia3.py
:end
pause
