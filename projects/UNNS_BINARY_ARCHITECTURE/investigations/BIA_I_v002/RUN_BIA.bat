@echo off
cd /d "%~dp0"
python scripts\run_bia2.py
if errorlevel 1 goto end
python scripts\verify_bia2.py
:end
pause
