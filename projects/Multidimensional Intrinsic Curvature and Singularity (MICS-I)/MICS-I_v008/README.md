# MICS-I version 008

Perfect-power multiplier ratios and arithmetic obstructions to regular hexagons. Author: UNNS Research Collective. Date: 29 December 2026. Versions 007 and 007.1 remain as released.

## Contents
- `mics_i_v008.pdf`, `mics_i_v008.tex`: the record (figures in `figures/`).
- `CHANGES_FROM_v007.1.md`, `THEOREM_REGISTER.md`, `ASSESSMENT_v008.md`, `VERIFICATION.md`, `PROVENANCE.md`.
- `code/`: C++ and Python sources; `verify_v008.py` (fail-closed, about one minute).
- `data/`: odd-power pairs to 4e8 (`odd_pairs_4e8.csv`, raw list and log), partner searches (`partner_4e8.json`), results at 300,000, rational-label counts.
- `SHA256SUMS.txt`: `sha256sum -c SHA256SUMS.txt`.

## Main results
1. Power classes: r_y/r_x is an l-th power in Q iff the exponent vectors agree mod l; l=2 same squarefree part, l=3 same cube class of n(n+1).
2. Integral normal form of integer hexagons with t = P/Q > 1: contents g = Pc, h = (P+Q)c with g < h < 2g, so one segment has odd prime content; parity classes of the six labels.
3. Odd-power pairs to 4e8: 134 with l=3, one with l=5 (26487, 5619712), ratio (327/112)^5, none beyond.
4. Height-free partners: no asymmetric bounded integer hexagon with an odd-content segment of labels <= 4e8 (anchor labels A,B,E,F <= 4e8); symmetric case excluded to 3e5.
5. Rational labels m/n: 25,443 four-label relations (m <= 70) but no hexagon (asymmetric to m <= 160).
6. Simple regular polytopes: at least 20 vertices (r+17 in rank r), conditional on the stated finite exclusions; V = 20 would be six triangles and six heptagons.
