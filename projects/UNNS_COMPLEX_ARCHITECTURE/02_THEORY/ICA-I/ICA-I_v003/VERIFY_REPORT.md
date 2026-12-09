# Verification report — ICA-I v003

Run: `python src/verify.py` (full), 36.7 s, 10 checks, 0 failed.

| check | status | detail |
|---|---|---|
| X01 T23 classification | PASS | norm of N+1 at most 40, exact |
| X02 baseline cycle counts | PASS | 3148 states of norm <= 1000 (420 orbit representatives), D4-invariance checked unreduced to 120 |
| X03 T29-T35 relational formulas | PASS | orbit representatives, norm <= 1000, exceptions {} |
| X04 valuation stress | PASS | 75 states pi^n a, valuations up to 14 |
| X05 filtered-rule ambiguity (v002 T26) | PASS | states with second-vertex multiplicity 2 and c=9, by valuation: {0: 0, 1: 0, 2: 1, 3: 1, 4: 1, 5: 3, 6: 4, 7: 4, 8: 4, 9: 4} |
| X06 T36 cores preserved, T37 coordinate law | PASS | 6144 triangular edges, norm <= 600 |
| X07 triangular degrees by level | PASS | levels 0,1,2-3,>=4: {0: [(2, 3)], 1: [(4, 3)], 2: [(5, 4)], 3: [(5, 4)], 4: [(5, 5)]} |
| X08 C04 level-preserving automorphisms of the component | PASS | levels 0..7: 8 |
| X09 T44 comparison via descent | PASS | 1936 ordered pairs |
| X10 v001 and v002 checksums | PASS | 50 files |

Unit tests: `python tests/test_relational.py` — 6 tests, OK.

X10 verifies the checksums of the frozen releases v001 (33 files) and v002 (17 files); both intact.

Platform of this run: Linux. The Windows acceptance run (A12) is performed by `RUN_VERIFY.bat` on the target machine; no Windows-specific code is used (pure Python 3, standard library).

Scope note: formula agreement is verified on the stated finite domains; the theorems are proved in `proofs/`. Statements T38–T42, E01 are proofs, not computations.
