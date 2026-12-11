@echo off
cd /d "%~dp0"
python scripts\run_bia7.py
if errorlevel 1 goto end
python scripts\verify_bia7.py
:end
pause
