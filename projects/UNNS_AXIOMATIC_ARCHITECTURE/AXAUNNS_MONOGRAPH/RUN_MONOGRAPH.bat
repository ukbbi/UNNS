@echo off
setlocal
cd /d "%~dp0"
echo [1/4] Check the public manuscript sources
python scripts\check_manuscript.py || goto :fail
echo [2/4] Write manifest
python scripts\make_manifest.py || goto :fail
echo [3/4] Verify workspace
python scripts\verify_workspace.py || goto :fail
echo [4/4] Typeset (needs latexmk)
latexmk -pdf MONOGRAPH.tex || goto :fail
echo.
echo All checks passed.
exit /b 0
:fail
echo FAILED
exit /b 1
