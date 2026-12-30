# MICS-I version 012: Multidimensional Intrinsic Geometric Synthesis

Author: UNNS Research Collective.

Contents
- `mics_i_v012.pdf`, `mics_i_v012.tex` (+ `mics_i_v012_p34.tex`, `_p5.tex`, `_p6.tex`, `app_*.tex`): the record (32 pages).
- `THEOREM_REGISTER.md`, `data/register_v012.json`: cross-version register (124 items).
- `code/verify_v012.py`: fail-closed verifier. `code/` holds all modules, `data/` the stored runs, `figures/` the figures.
- `PROVENANCE.md`: sha-256 of the 18 frozen archives and of the frozen evaluator.
- `CHANGES_FROM_v011.md`, `ASSESSMENT_v012.md`, `VERIFICATION_v012.md`, `SHA256SUMS.txt`.

Dependencies (the verifier stops with FAIL if one is missing): python >= 3.9, sympy, numpy, scipy, mpmath, matplotlib. LaTeX (pdflatex) is needed only to rebuild the PDF.

Run: `cd code && python3 verify_v012.py` (about one minute). Rebuild the register: `python3 code/build_register.py` (after a first `pdflatex` pass). Long exact runs of this and earlier versions are not repeated: they are read from `data/` and recorded as NOT_RERUN.

Nothing in this package has been uploaded anywhere; uploads are performed by the author.
