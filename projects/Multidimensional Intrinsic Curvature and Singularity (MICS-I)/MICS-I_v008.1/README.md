# MICS-I version 008.1

Perfect-power multiplier ratios, segment matching and arithmetic obstructions to regular hexagons. Author: UNNS Research Collective. Date: 29 December 2026. Corrections release for version 008, with supporting results; version 008 and earlier versions remain as released.

## Contents
- `mics_i_v0081.pdf`, `mics_i_v0081.tex`: the record (figures in `figures/`).
- `CHANGES_FROM_v008.md`, `THEOREM_REGISTER.md`, `ASSESSMENT_v0081.md`, `VERIFICATION.md`, `PROVENANCE.md`.
- `code/`: C++ and Python sources; `verify_v0081.py` (fail-closed, 50 checks, about one minute).
- `data/`: the stored results of version 008 (odd-power pairs to 4e8, partner searches, results at 300,000) and the logs of the new computations (`ratexact_*.json`, `seedtriples.log`, `polytope20.log`, `matching.log`).
- `SHA256SUMS.txt`: `sha256sum -c SHA256SUMS.txt`.

## Results added in this version
1. Segment matching (8.17): opposite vertices of an asymmetric bounded integer hexagon form two matchings of three disjoint segments with additive displacement vectors; contents divisible by P, respectively P+Q; one of them has an odd prime divisor.
2. Corollary 8.18: every asymmetric bounded integer hexagon has at least three labels above 4e8.
3. Proposition 8.19: among the 135 odd-power pairs exactly two triples satisfy the long-edge relation; neither extends to a hexagon.
4. Proposition 8.20: orbits of a fixed ratio from divisors of ab in a square class (54 times fewer divisors than the scan of version 007.1 on the 416 searches).
5. Propositions 8.21 and 8.22: a simple polytope of type (3^6, 7^6) exists (truncated cube); truncated parallelepipeds of that type have no heptagonal face with equal consecutive vertex triangles.
6. Proposition 8.13a: exact rational-label search, no hexagon with m <= 160 (asymmetric and symmetric), missing labels of any height.
7. Corrections to version 008: Conjecture 8.14 reworded, verifier regenerates the key set and rebuilds completions, trial counts, 2^29 guard.

The sequence of versions is unchanged: 009 higher-dimensional intrinsic regularity (next), 010 generative constructions, 011 intrinsic classification, 012 synthesis.
