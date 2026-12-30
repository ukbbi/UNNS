# MICS-I version 009.1

Title: Bounded curvature of simple polytopes in every rank: the exact criterion, unequal cuts, pyramids, and the twenty-vertex type.
Author: UNNS Research Collective. Date: 29 December 2026.

Targeted revision of version 009 (which is unchanged): corrections from the independent review, and new theorems.

Contents
- `mics_i_v0091.pdf`, `mics_i_v0091.tex`: the record (figures 1-10).
- `THEOREM_REGISTER.md`: results with origin codes (INT, TRF, GEN, EXT) and the concordance with version 009.
- `CHANGES_FROM_v009.md`, `ASSESSMENT_v0091.md`, `VERIFICATION_v0091.md`, `PROVENANCE.md`, `SHA256SUMS.txt`.
- `code/`: exact checkers and the verifier `verify_v0091.py` (about ten minutes, fail-closed; run `python3 code/verify_v0091.py` from any directory). New in this version: `nonexist20.py`, `unequalcuts.py`, `pyramid_check.py`, `firstlayer.py`, `totalcurv_check.py`, `build_figures_v0091.py`; `localize.py` corrected.
- `data/`: stored results.
- `figures/`: figures 1-10.

Check after unpacking: `sha256sum -c SHA256SUMS.txt`.

Version 009 and all earlier versions are unchanged. Nothing from this version is pushed anywhere; uploads are performed by the author.
