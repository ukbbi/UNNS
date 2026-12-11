@echo off
cd /d "%~dp0"
python scripts\run_bia9.py
if errorlevel 1 goto end
python scripts\verify_bia9.py
:end
pause
