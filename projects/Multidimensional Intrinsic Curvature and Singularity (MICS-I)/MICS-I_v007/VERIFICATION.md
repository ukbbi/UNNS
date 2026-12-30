# Verification, MICS-I version 007

Run: `cd code && python3 verify_v007.py --full` -> ALL PASS (145 s). Results in `code/verify_v007.json`.
Checks: parametrization vs direct root test (a<350); ten ratios + 4/3; 26 size-two orbits; 19 parallelograms; census control N=2000 and logs for 15000, 30000; quotient control N=3000 and log; truncated tetrahedron at two weight vectors; equal-area hexagons; prism, square pyramid, hexagonal prism; exceptional flat (5/4,1) and sub-alphabets (3/2,1); cuboctahedron and rhombic dodecahedron (3/2,1); grid census k=4,5,6.
Long runs (recorded in logs, sources in code/): orbit scan to 2e7 (4.5 min), product census N=15000 and 30000, quotient lines to 30000, k=7 grid census (stopped, incomplete: `poly7_incomplete.log`).
NOT_RERUN: the 64-member rank-four family and certificates of version 006, the 1502-label smooth pool, earlier rank-two and rank-three censuses, 75,000 quotient memberships (only one base repeated).
