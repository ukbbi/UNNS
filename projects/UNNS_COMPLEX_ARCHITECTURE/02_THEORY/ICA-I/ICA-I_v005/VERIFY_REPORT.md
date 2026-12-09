# Verification report — ICA-I v005

Run: `python src/verify.py` (full), 34.4 s, 11 checks, 0 failed. Unit tests: 6 run, OK.

| check | status | detail |
|---|---|---|
| X01 v001-v004 checksums | PASS | 109 files |
| X02 T57 recurrence-core preservation | PASS | 893 edges from 55 states (norm <= 120); exceptions {}; triangular labels seen: 6 of 6 |
| X03 T58 transition law, T64 edge signatures | PASS | 1669 edges (norm <= 200); 6 signature classes among labels |re|,|im| <= 20; exceptions {} |
| X04 T59 certificate vs exhaustive labels | PASS | 20 odd cores (norm <= 50), 400 ordered pairs, 65 quotient edges; max candidates 8; exceptions {} |
| X05 T63 activation thresholds | PASS | 54 (edge, valuation) tests over 16 quotient edges (a norm <= 10, b norm <= 120); thresholds seen {0: 11, 1: 4, 2: 1}; exceptions 0 |
| X06 T60 paired histories give multiplication | PASS | pairs (x, ax) reachable from (1,a) by synchronised steps, norm(x) <= 60000: all (b, ab) with norm b <= 20 reached (336 tested, 0 missing, 0 edge-pair failures) |
| X07 T61 ingredients | PASS | 3718 distinct multipliers among 3719 labels; a multiplier has at most 2 labels and only the ratio 2 has two (N = +-i) |
| X08 T62 component-relative orientation | PASS | terminal states: 8 per component; triangular diameter among them = 3 (proposal bound 12); 48 random pairs in one component decided by halving + bounded L-path, 0 errors |
| X09 T65(a) triangular synchronisation | PASS | 104 triangular edges (x of norm <= 14), 10816 ordered pairs decided by class + oriented pair, exceptions {}; sheet relation = T52 (v004 X06-X07 NOT_RERUN) |
| X10 quotient reachability | PASS | G2 paths from 1 (norm <= 100000, 23636 states) reach every one of the 13 odd cores of norm <= 30, projected to Q |
| X11 reproducibility | PASS | quotient table digest d3abf84f10b4 (65 quotient edges) |

Frozen releases v001–v004 verified unchanged by checksum (X01). The orientation-sheet relation used in X09 is T52 (v004 X06–X07), NOT_RERUN here. Windows run (`RUN_VERIFY.bat`, acceptance) is to be performed on the user's machine.
