# Multidimensional Intrinsic Curvature and Singularity (MICS-I), version 002.1

Multiple arithmetic relations and stratified singularities. A clarification of version 002; changes are listed in
the record and in `REVIEW_v002.md`.
UNNS Research Collective, 28 December 2026.

## Contents

- `mics_i_v002_1.tex`, `mics_i_v002_1.pdf` - research record
- `THEOREM_REGISTER.md` - statements, status and numbering
- `REVIEW_v002.md` - review of version 002 and the changes made
- `code/` - exact computations, checks and figure script
- `figures/` - the ten figures (PDF)
- `SHA256SUMS.txt`

## Main results

- Curvature is a positive combination of the curvatures of the (r+2)-point subfamilies, and the integrability
  threshold of a configuration is at least the smallest threshold among them.
- A single further point, together with the most probable affine basis, bounds the curvature.
- Exact exponents for any number of relations; the critical integral diverges; q* > 1 in all cases.
- In rank three, configurations in convex position, hence all integer alphabets, satisfy the inverse-square bound.
  Rank four does not.
- With three or more relations the exponents can depend on the weights.

## Reproducing

Python 3 with `mpmath`, `numpy`, `scipy` and `matplotlib`. From `code/`:

    python3 verify_mics_i_v002.py        # checks of version 002, about 10 minutes on two cores
    python3 verify_mics_i_v002_1.py      # check of Remark 4.3
    python3 crosscheck_mics_i_v002.py    # independent recomputation of six thresholds
    python3 search_three_relations.py    # search for cancellation with three relations
    python3 make_figures.py              # figures

Build the record with `latexmk -pdf mics_i_v002_1.tex`.

## Checks not rerun

The scripts of version 002 and their outputs are carried over unchanged (`SHA256SUMS.txt` of this version gives the same
hashes). They were not rerun for version 002.1: NOT_RERUN. Only `verify_mics_i_v002_1.py` is new.
