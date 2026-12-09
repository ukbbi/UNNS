@echo off
cd /d "%~dp0"
python tests\test_relational.py
if errorlevel 1 goto :fail
python src\verify.py %*
if errorlevel 1 goto :fail
echo VERIFICATION PASSED
pause
exit /b 0
:fail
echo VERIFICATION FAILED
pause
exit /b 1
