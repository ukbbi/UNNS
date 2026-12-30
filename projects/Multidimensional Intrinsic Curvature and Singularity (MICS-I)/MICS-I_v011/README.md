# MICS-I version 011

Title: Composition, repetition and the intrinsic classification of regular and singular geometries.
Author: UNNS Research Collective. Date: 29 December 2026.

Contents
- `mics_i_v011.pdf`, `mics_i_v011.tex`, `tab_q.tex`: the record (ten figures).
- `THEOREM_REGISTER.md`: results with origin code, realization layer and weight scope.
- `CHANGES_FROM_v010.md`, `ASSESSMENT_v011.md`, `VERIFICATION_v011.md`, `PROVENANCE.md`, `SHA256SUMS.txt`.
- `code/`: exact checkers and the verifier `verify_v011.py` (about one minute, fail-closed): `python3 code/verify_v011.py`.
- `data/`: stored results and machine-readable examples (`examples_v011.json`).
- `figures/`: figures 1-10.

Dependency manifest: python >= 3.9, sympy, numpy, scipy, matplotlib, mpmath (`pip install sympy numpy scipy matplotlib mpmath`). The verifier reports a missing package as a failure and stops; it never skips a check.

Check after unpacking: `sha256sum -c SHA256SUMS.txt`.

Versions 001 to 010 are unchanged. Nothing from this version is pushed anywhere; uploads are performed by the author.
