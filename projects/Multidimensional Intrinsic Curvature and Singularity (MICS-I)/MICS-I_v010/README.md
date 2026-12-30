# MICS-I version 010

Title: Generating geometry by nesting: block grammars, minimal block length and minimal starting state.
Author: UNNS Research Collective. Date: 29 December 2026.

Contents
- `mics_i_v010.pdf`, `mics_i_v010.tex`: the record (nine figures).
- `THEOREM_REGISTER.md`: results with origin codes (INT, TRF, GEN, EXT).
- `CHANGES_FROM_v0091.md`, `ASSESSMENT_v010.md`, `VERIFICATION_v010.md`, `PROVENANCE.md`, `SHA256SUMS.txt`.
- `code/`: exact checkers and the verifier `verify_v010.py` (about half a minute, fail-closed): `python3 code/verify_v010.py`.
- `data/`: stored results (read, not recomputed, by the verifier).
- `figures/`: figures 1-9.

Dependencies: python >= 3.9, sympy, numpy, scipy, matplotlib, mpmath (`pip install sympy numpy scipy matplotlib mpmath`). The verifier reports any missing package as a failure; it never skips a check.

Check after unpacking: `sha256sum -c SHA256SUMS.txt`.

Versions 001 to 009.1 are unchanged. Nothing from this version is pushed anywhere; uploads are performed by the author.
