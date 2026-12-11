@echo off
cd /d "%~dp0"
python scripts\run_bia6.py
if errorlevel 1 goto end
python scripts\verify_bia6.py
:end
pause
