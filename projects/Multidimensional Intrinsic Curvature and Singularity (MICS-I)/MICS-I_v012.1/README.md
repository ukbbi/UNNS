# MICS-I version 012.1: Exact intrinsic thresholds and geometric synthesis

Author: UNNS Research Collective.

Contents
- `mics_i_v0121.pdf`, `mics_i_v0121.tex` (+ `mics_i_v0121_p34.tex`, `_p5.tex`, `_p6.tex`, `app_*.tex`, `regstats.tex`, `tab_frozen.tex`): the record.
- `THEOREM_REGISTER.md`, `data/register_v0121.json`: cross-version register (138 rows); `data/label_audit.json`: label-versus-register audit (the list of missing labels is empty).
- `code/verify_v0121.py`: fail-closed verifier (104 checks). `code/` holds all modules, `data/` the stored runs, `figures/` the figures.
- `PROVENANCE.md`: sha-256 of the 19 frozen archives (versions 001 to 012) and of the frozen evaluator.
- `CHANGES_FROM_v012.md`, `REVIEW_CORRECTIONS_v0121.md` (the nine review items), `ASSESSMENT_v0121.md`, `VERIFICATION_v0121.md` (with `VERIFICATION_v0121.log`), `SHA256SUMS.txt`.

Dependencies (the verifier stops with FAIL if one is missing): python >= 3.9, sympy, numpy, scipy, mpmath, matplotlib. LaTeX (pdflatex) is needed only to rebuild the PDF.

Run: `cd code && python3 verify_v0121.py` (about two minutes; `--circuit` additionally repeats the frozen circuit evaluator on d=(2,3,6), about 80 seconds). Rebuild: `pdflatex mics_i_v0121.tex`, then `python3 code/build_register.py`, then `pdflatex` twice. Long exact runs of this and earlier versions are not repeated: they are read from `data/` and recorded as NOT_RERUN.

Nothing in this package has been uploaded anywhere; uploads are performed by the author.
