# Multidimensional Intrinsic Curvature and Singularity (MICS-I), version 004.1

Intrinsic Nesting Realizability: arithmetic generation and the realizability of curvature regimes.
UNNS Research Collective, 29 December 2026.

## Contents

- `mics_i_v004_1.tex` - full corrected research record (LaTeX source)
- `corrections_v004_1.pdf` / `.tex` - standalone correction record
- `THEOREM_REGISTER.md` - statements, origin codes (INT, TRF, GEN, EXT) and status
- `ASSESSMENT_v004.md` - the proposed programme item by item: what is proved, computed, open
- `code/` - exact computations, censuses, checks, figure and table scripts, data files
- `figures/` - the eight figures (PDF)
- `SHA256SUMS.txt`

## Main results

- Image of n -> w_n, w_n = (2 v_p(n+1) - v_p(n))_p (the exponent vector of r_n = (n+1)^2/n): a vector is w_n for some n iff its
  positive coordinates are even and B = A + 1, where A = prod over w_p < 0 of p^(-w_p), B = prod over w_p > 0 of p^(w_p/2); then n = A.
- A label with a prime not met before raises the rank by one; fresh-prime pyramids give alphabets of every rank r >= 3 with
  q* = 3/2 and critical dimension k = 1, 2, 3.
- Four planar points: closed form for q* from the relation a; bounded curvature iff a ~ (1,1,-1,-1) (a parallelogram);
  three collinear points give constant curvature 1/4.
- Five confirmed integer alphabets with bounded curvature (candidate search up to 15000), e.g. {4,32,81,450}; with rational labels a/b their absolute counts grow
  (21, 235, 3898, 14850 for a,b <= 10, 20, 40, 60).
- Census: rank two over the primes <= 29 (41 alphabets, thresholds 43/38, 7/6, 5/4, 3/2, 2, 5/2); rank three over the primes <= 13
  (1843 alphabets, 62 thresholds, k = 3 occurs); a sample in rank four.
- q* - 1 >= (2 r^(r/2) (3 log2(N+1))^r)^(-1) for alphabets of rank r with labels at most N.

## Reproducing

Python 3 with `sympy`, `mpmath`, `numpy`, `scipy`, `matplotlib`. From `code/`:

    python3 lite_check_mics_i_v004.py         # standard library only, about 15 seconds
    python3 verify_v004_1.py                 # exact new checks; no mpmath or sympy
    python3 verify_mics_i_v004.py             # optional earlier checks (use --skip-rank3 to omit census)
    python3 par2.py 15000                     # integer parallelograms, about 2 minutes
    python3 par_rational.py 60                # rational parallelograms
    python3 families.py                       # pyramid ladders
    python3 census_flats.py 6 3               # rank three over the first 6 primes
    python3 classify.py flats_r3_p13.json 10  # critical pairs of those alphabets
    python3 make_tables_v004.py; python3 make_figures_v004.py

Build the revised full record with `latexmk -pdf mics_i_v004_1.tex`. If this package contains a separate correction PDF, it is a standalone companion to the revised LaTeX source, not a recompilation of the full source.

## Earlier versions

Versions 001.1, 002, 002.1, 003 and 003.1 are unchanged; their checks were not rerun for version 004.1: NOT_RERUN.
The modules `mics_core.py`, `mics2_core.py`, `numeric.py`, `labels.py`, `exponents.py`, `faces.py`, `tail.py` are based on
version 003.1. The tail module has been amended in 004.1 to use exact critical-pair extraction.

## Revision 004.1
See REVIEW_v004.md. Full earlier logs and data remain frozen. Exact new checks are in code/verify_v004_1.json. The corrected exact critical-pair method is independent of floating-point triangulation. The 47-prime count is bounded by 10^13; the five integer parallelograms are confirmed witnesses, exhaustive modular certification remains optional pending the full run. Unit weights are the default.
