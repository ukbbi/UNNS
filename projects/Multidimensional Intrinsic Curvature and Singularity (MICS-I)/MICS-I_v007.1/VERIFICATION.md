# Verification, MICS-I version 007.1

- `cd code && python3 verify_v0071.py` -> ALL PASS (11 s; `verify_v0071.json`, `verify_v0071.log`). Items: exact corner coefficients of W_{r,s} (r=2..5, s in {3/2,2,3,7/2,5}); symbolic equal-triangle identity for permutations of (s,1,0) (twice-area = 1-s) and for H_t; convexity of H_t; Groebner basis of the hexagon system contains y4\*y5\*(y4-y5); orbit height bound on 338,824 pairs; the two collision configurations (same determinant multiset, different faces and thresholds 7/6, 5/4); repaired census files (classes distinct, representatives valid, face profiles, thresholds retested on the first 15 classes).
- `python3 verify_v007.py --full` -> ALL PASS (138 s) from this package; its grid items belong to the superseded census.
- Exact census: `gridcensus.py k nparts procs` (k=4: 42 s, k=5: 306 s, k=6: 1092 s on two cores). Logs `run5.log`, `run6.log`; data `census_4.json`, `census_5.json`, `census_6.json`. Planar census: `hex2d.py 7` (log `hex7.log`).
- Reasoning checked by exact arithmetic or by hand in the record; hexagon normal form proved by hand and confirmed symbolically.
NOT_RERUN: full product enumeration at height 30000 (archived log, eight witnesses); the 64-member rank-four family; the 1502-label pool; earlier censuses.
The seven-vertex census was stopped unfinished (poly7_incomplete.log from version 007); no claim is made for seven or more vertices.
