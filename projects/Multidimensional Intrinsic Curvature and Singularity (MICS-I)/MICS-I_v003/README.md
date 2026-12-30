# Multidimensional Intrinsic Curvature and Singularity (MICS-I), version 003

Curvature integrability, concentration and metric blow-up.
UNNS Research Collective, 28 December 2026.

## Contents

- `mics_i_v003.tex`, `mics_i_v003.pdf` - research record
- `THEOREM_REGISTER.md` - statements, status and numbering
- `code/` - exact computations, checks and figure script
- `figures/` - the eleven figures (PDF)
- `SHA256SUMS.txt`

## Main results

- Tail law: for every singular configuration the volume of the set where the curvature exceeds T is
  (C + o(1)) T^(-q*) (log T)^(k-1), with k the dimension of the cone of critical directions and C given by
  convergent integrals.
- Critical and near-critical moments, the limit law of the large-curvature set, and distance laws.
- The same law for the Ricci and scalar curvatures. An example has a direction in which the curvature operator and
  the Ricci tensor blow up while the scalar curvature stays bounded.
- For integer points, q* >= 1 + 1/(2 Delta) with Delta the largest determinant of point differences; sharp in the
  plane and asymptotically optimal in every rank.
- A pyramid gains a logarithm exactly when the threshold of its base is (r1+1)/2.
- Smooth faces are regular in every codimension.

## Reproducing

Python 3 with `mpmath`, `numpy`, `scipy` and `matplotlib`. From `code/`:

    python3 verify_mics_i_v003.py       # main checks, about 13 minutes on two cores
    python3 alphabets_mics_i_v003.py    # thresholds and logarithmic powers of integer alphabets
    python3 crosscheck_mics_i_v003.py   # independent recomputation
    python3 search_rank_four.py         # logarithmic powers in rank four, about 5 minutes
    python3 make_figures.py             # figures

Build the record with `latexmk -pdf mics_i_v003.tex`.

## Earlier versions

Versions 001.1, 002 and 002.1 are unchanged. Their checks were not rerun for version 003: NOT_RERUN.
The modules `mics_core.py`, `mics2_core.py`, `numeric.py`, `labels.py`, `exponents.py` and `faces.py` are carried
over from version 002.1.
