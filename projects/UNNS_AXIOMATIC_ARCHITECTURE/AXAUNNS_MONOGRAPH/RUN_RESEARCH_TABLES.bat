@echo off
setlocal
cd /d "%~dp0"
echo Research-table generators (supporting records only; no manuscript file is written)
for %%S in (build_tables build_dependency_graph apply_stage4_records build_assignment_review build_correction_audit check_notation_sources review_supplement_a review_supplement_b chapter16_certificates) do (
  echo python scripts\%%S.py
  python scripts\%%S.py || goto :fail
)
python scripts\make_manifest.py || goto :fail
python scripts\verify_workspace.py || goto :fail
echo All checks passed.
exit /b 0
:fail
echo FAILED
exit /b 1
