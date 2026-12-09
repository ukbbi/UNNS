# Verification report — ICA-I v004

Run: `python src/verify.py` (full), 62.5 s, 13 checks, 0 failed. Unit tests: 8 run, OK.

| check | status | detail |
|---|---|---|
| X01 v001-v003 checksums | PASS | 76 files |
| X02 levels definable inside the component | PASS | norm <= 1000 (420 orbit reps) and pi^n a, n <= 14; exceptions {} |
| X03 eight component automorphisms | PASS | R_t, S_t (t in Z/4) preserve the law to level 40 and the triangular edges of 4 real components to level 8 |
| X04 extension from level zero | PASS | 8 of 24 level-0 permutations extend; extension unique |
| X05 T51 no opposite multipliers | PASS | 623 labels (|re|,|im| <= 12), 388129 ordered pairs: no r_N + r_M = 0; NM | N+M only for M = uN; reduced cases 12, all with Re r > 0 |
| X06 no cross-orientation transitions | PASS | every successor lifts once, same orientation; 34032 lifted edges |
| X07 orientation transport | PASS | L-reachable pairs from (1,i), norm <= 100000: 23636, all orientation +; all 128 states of norm <= 40 reached |
| X08 oriented quarter-turn via TC | PASS | y = ix  iff  (x,y) in TC*(L) from (1,i); 256 pairs |
| X09 oriented (1+i)x and (1-i)x | PASS | relational P(x,.) plus J+ from X08; 68 states of norm <= 20 |
| X10 deterministic core extraction | PASS | halving descent to valuation <= 1, odd cores up to units; 260 states, 1500 random pairs |
| X11 composition and quantifier rank | PASS | qr(F_m) = 21 + ceil(log2 m) for m in [1, 2, 3, 4, 5, 8, 13, 16, 32, 64]; chain form 20 + m; qr(V_n) <= 23 + ceil(log2(n+1)); F_m = 2^m x checked m <= 10 |
| X12 independence and reproducibility | PASS | verifier graph equals the engine graph on norm <= 120 (successors and predecessors); L-reach digest 1b3514bcada6 |
| X13 conjugation swaps ix and -ix, fixes real x | PASS | automorphism of G2 on norm <= 300 |

Frozen releases v001–v003 verified unchanged by checksum (X01). Windows run (`RUN_VERIFY.bat`, acceptance A12) is to be performed on the user's machine.
