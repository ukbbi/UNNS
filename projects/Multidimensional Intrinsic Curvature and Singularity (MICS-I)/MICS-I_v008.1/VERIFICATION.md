# Verification, MICS-I version 008.1

`python3 code/verify_v0081.py` (about one minute; python3 with sympy, g++). Fail-closed: a missing input, a failed check or an exception gives exit status 1. 50 checks:

- the 42 checks of version 008 with the changes listed in CHANGES_FROM_v008.md (full key set of the 416 searches generated from the 135 pairs; completions rebuilt from the labels in both orientations; coprime trials counted);
- the square-class orbit algorithm against the 416 stored orbits (687,152 divisors) and brute force (all 12,231 reduced ratios with a <= 200);
- exact rational-label search for m <= 30, 70, 160 (278, 1494, 7806 labels; 68, 597, 5565 candidates; no hexagon; sum classes with three pairs 0, 1, 13);
- matching identities on random integral hexagons in normal form;
- the polytope of type (3^6, 7^6) and the obstruction for truncated parallelepipeds;
- `oddpairs` rejects N >= 2^29.

Result in the release: see data/verify_v0081.log (PASSED 50, FAILED 0). Not rerun: the 4e8 enumeration (about 25 minutes, 6 GB; stored with its log), the product census at 30000, the orbit scan to 2e7, the grid censuses of version 007.1, `seedtriples.py` (about 2 minutes; log stored).
