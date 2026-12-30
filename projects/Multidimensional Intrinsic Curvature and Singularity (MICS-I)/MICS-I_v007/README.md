# MICS-I version 007

Fixed-ratio integer orbits, integer parallelograms and regular rank-three polytopes.
Author: UNNS Research Collective. Date: 29 December 2026.

## Contents
- `mics_i_v007.pdf`, `mics_i_v007.tex`: the record (figures in `figures/`).
- `THEOREM_REGISTER.md`: results with origin codes (INT, TRF, GEN, EXT) and conjectures.
- `ASSESSMENT_v007.md`: the six-part assessment.
- `VERIFICATION.md`: checks run, results, and items not rerun.
- `PROVENANCE.md`: sha-256 of the frozen archives of versions 001 to 006.
- `code/`: scripts, C sources, logs and data. `code/verify_v007.py` reruns the verification (about 2.5 minutes with `--full`).
- `SHA256SUMS.txt`: checksums of every file in this folder; check with `sha256sum -c SHA256SUMS.txt`.

## Main results
1. Parametrization of every fixed-ratio integer orbit (Theorem 7.1); squarefree numerator gives an empty orbit.
2. Orbit sizes: complete scan of all reduced ratios with numerator up to 2e7 gives only sizes 0, 1, 2 (35,038,790 non-empty, 26 of size two).
3. Exact census of integer parallelograms with labels up to 30000: eight; nineteen known in total (largest label 2,430,726).
4. Rank-three alphabets containing a parallelogram, labels up to 30000: no extension to rank three except one exceptional flat with threshold 5/4.
5. The truncated tetrahedron is bounded (computed at two weight vectors): the twelve-vertex bound is attained geometrically; integer realization with affine-regular hexagons is excluded to 30000.
6. Census of lattice configurations in {0,1,2}^3 with at most six vertices.

Nothing in this version has been uploaded. Earlier versions are unchanged.
