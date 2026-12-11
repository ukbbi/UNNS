@echo off
cd /d "%~dp0"
python scripts\run_bia11.py
if errorlevel 1 goto end
python scripts\verify_bia11.py
python scripts\make_report.py
:end
pause
