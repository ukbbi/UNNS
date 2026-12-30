# Multidimensional Intrinsic Curvature and Singularity (MICS-I), version 003.1

Curvature integrability, concentration and metric blow-up: corrections to version 003.
UNNS Research Collective, 29 December 2026.

## Contents

- `mics_i_v003_1.tex`, `mics_i_v003_1.pdf` - research record (version 003 with the corrections listed below)
- `REVIEW_v003.md` - UNNS Research Collective review of version 003 and the decisions taken
- `THEOREM_REGISTER.md` - statements, status and numbering
- `code/` - exact computations, checks and figure script
- `figures/` - the eleven figures (PDF)
- `SHA256SUMS.txt`

## Main results

- Tail law: for every singular configuration the volume of the set where the curvature exceeds T is
  (C + o(1)) T^(-q*) (log T)^(k-1), with k the dimension of the cone of critical directions and C given by
  convergent integrals. The same form of law holds separately for the curvature operator, the Ricci tensor and the
  scalar curvature, each with its own exponent, multiplicity and constant. Whether q_S = q_Ric = q* always, and whether
  the multiplicities agree, is open.
- Critical and near-critical moments, the limit law of the large-curvature set (weak convergence), distance laws.
- An example has a direction in which the curvature operator and the Ricci tensor blow up while the scalar curvature
  stays bounded.
- For integer points, q* >= 1 + 1/(2 Delta) with Delta the largest determinant of point differences; sharp in the plane
  (Delta >= 2) and asymptotically optimal in every rank.
- A pyramid gains a logarithm exactly when the threshold of its base is (r1+1)/2.
- Smooth corners are regular (Theorem 7.1). The criterion is metric: it holds for the configuration
  {(0,0),(2,0),(0,2),(3,3)}, whose toric chart z^2 = x^3 y^3 is singular.

## Changes from version 003

1. The transverse integral of the flat-square pyramid is pi^2/8 (version 003 printed 3 pi^2/8); C = pi^2/12 unchanged.
2. The remark after Corollary 7.2 now reads: classical smoothness of the toric chart implies the criterion, the converse
   fails.
3. Corollary 4.2: the conditional density carries the factor a(s, beta); the unproved rate 1/log T is withdrawn.
4. The abstract separates the three observables.
5. Theorem 6.3 states its scope.
6. Scripts return a non-zero exit code on failure; k is also computed from exact rational ranks; a script using only the
   standard library verifies the curvature identities and Proposition 5.2 in exact rational arithmetic.

## Reproducing

Python 3 with `mpmath`, `numpy`, `scipy` and `matplotlib` (the lite check needs only the standard library). From `code/`:

    python3 lite_check_mics_i_v003_1.py   # standard library only, exact rational arithmetic, seconds
    python3 verify_mics_i_v003_1.py       # main checks, about 12 minutes on two cores
    python3 crosscheck_mics_i_v003.py     # independent recomputation
    python3 make_figures.py               # figures

Build the record with `latexmk -pdf mics_i_v003_1.tex`.

## Not rerun

`alphabets_mics_i_v003.py` and `search_rank_four.py` are carried over unchanged from version 003 together with their
outputs (`alphabets_mics_i_v003.json`, `search_rank_four.json`); they were not rerun: NOT_RERUN.
