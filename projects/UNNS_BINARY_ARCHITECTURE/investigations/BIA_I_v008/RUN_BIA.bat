@echo off
cd /d "%~dp0"
python scripts\run_bia8.py
if errorlevel 1 goto end
python scripts\verify_bia8.py
:end
pause
