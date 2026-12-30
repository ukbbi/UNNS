# Verification, MICS-I version 008

`python3 code/verify_v008.py` (about one minute; needs python3 with sympy, and g++). It is fail-closed: missing inputs, any failed check or any exception give a nonzero exit status. 42 checks:

- inputs present; the 135 odd-power pairs (134 with l=3, one with l=5), each ratio verified exactly in rational arithmetic; the pair (26487, 5619712) with ratio (327/112)^5;
- the identity behind Corollary 8.2, cube classes and cubes of ratios on all l=3 pairs; squarefree classes for l=2 (3000 pairs);
- rerun of oddpairs.cpp to 3e6 against the stored list (67 pairs);
- Proposition 8.3 on all 135 pairs;
- 416 partner searches recomputed, all orbits exact, brute-force agreement for the 73 searches with numerator <= 3e6; every completion (46) fails;
- stored results at 300,000; symmetric search log;
- reduction against brute force (6 random synthetic sets here; 92 sets were run during development);
- normal-form algebra (integrality, contents, parity classes, equal consecutive triangles) on 400 random integral hexagons;
- counting argument (V = 18 and V = 20);
- rational labels with m <= 30; stored counts;
- s/(s-1) integrality.

Result of the run in the release: PASSED 42, FAILED 0, ALL PASS.

Not rerun in this version: the 4e8 enumeration (about 25 minutes, 6 GB; stored with its log), the product census at 30000, the orbit scan to 2e7, the grid censuses of version 007.1.
