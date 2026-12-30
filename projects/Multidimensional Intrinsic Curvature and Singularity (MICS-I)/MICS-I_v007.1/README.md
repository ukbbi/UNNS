# MICS-I version 007.1

Corrections and additions to version 007. Author: UNNS Research Collective. Date: 30 December 2026.
Version 007 remains as released (archive sha-256 534ba4fd4e50fe97229a0ca7a6e76a2d7eefdb3b555f7184c62bfc6af97bd340); this version supersedes its geometric section.

## Contents
- `mics_i_v007_1.pdf`, `mics_i_v007_1.tex`: the record (figures in `figures/`).
- `CHANGES_FROM_v007.md`: what was wrong in version 007 and what replaces it.
- `THEOREM_REGISTER.md`: results with origin codes (INT, TRF, GEN, EXT) and conjectures.
- `ASSESSMENT_v007_1.md`: the six-part assessment.
- `VERIFICATION.md`, `PROVENANCE.md`.
- `code/`: scripts, C sources, logs, data. `verify_v0071.py` checks the new items (11 s); `verify_v007.py --full` reruns the version 007 checks (2.5 minutes; its grid-census items concern the superseded census).
- `SHA256SUMS.txt`: `sha256sum -c SHA256SUMS.txt`.

## New or corrected results
1. Corollary 7.3: every integer orbit pair satisfies 1 <= x < y < a.
2. Proposition 7.4 and Corollary 7.5: orbit of size three is the same as an integer triangular prism with a common lateral ratio.
3. Theorem 7.14: planar normal form of bounded hexagons, H_t, t>0; Theorem 7.15: truncated simplices W_{r,s} (permutations of (s,1,0,...,0)) are bounded at every positive weight, every rank r>=2 and real s>1.
4. Table 8.3: exact census of regular-faced lattice configurations in {0,1,2}^3 with at most six vertices, up to affine equivalence: 1, 74, 462 classes; bounded only the tetrahedron and the triangular prism. Seven vertices not completed.
5. Proposition 7.18: centrally symmetric integer hexagons do not exist with labels <= 30000; the truncated simplex with s=3 (non-symmetric hexagons) is open for integer labels.

Nothing in this version has been uploaded. Earlier versions are unchanged.
