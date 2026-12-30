# MICS-I version 004.1 - theorem register

Origin: INT = arithmetic of labels; TRF = general theorem transferred to labels; GEN = general statement about configurations;
EXT = extension of the label construction. Proved = proof in the record. Computed = exact or numerical computation over a stated finite set.

| No. | Statement | Origin | Status |
|---|---|---|---|
| Thm. 2.1 | w is some w_n iff positive coordinates even and B(w) = A(w) + 1; n = A(w) | INT | Proved; checked on 1502 labels |
| Prop. 2.2 | Labels over the first primes: 1, 4, 10, 23, 40, 68, 108, 167; 1502 within the 10^13 smooth-pair bound for primes <= 47 | INT | Computed |
| Lem. 2.3 | A label with a prime outside P(A) raises the rank by one | INT | Proved |
| Prop. 2.4 | Relations: prod r_{n_i}^{a_i} = 1, sum a_i = 0; incidence obstruction | INT | Proved |
| Thm. 3.1 | Four planar points: closed form for q*; bounded iff parallelogram; collinear triple gives curvature 1/4 | GEN | Proved; checked |
| Cor. 3.2 | Sign types; q* <= 5/4 for type (3,1); formulas for type (2,2) | GEN | Proved |
| Cor. 3.4 | Four-label alphabet of rank two is bounded iff r_x r_y = r_z r_w | TRF | Proved |
| Prop. 3.5 | Five confirmed solutions with labels <= 15000; all bounded of rank two | INT | Computed |
| Prop. 4.1 | Rank two over primes <= 29: 41 maximal dependent planes, exact thresholds, k | INT | Computed |
| Thm. 5.1 | Alphabets of every rank >= 3 with q* = 3/2 and k = 1, 2, 3 | TRF | Proved from the pyramid law of version 003.1 |
| Prop. 5.2 | k = r in a pyramid iff q_b = r/2 and k_b = r - 1 | TRF | Proved |
| Prop. 5.3 | Rank three over primes <= 13: 1843 alphabets; k = 1, 2, 3 in 1153, 638, 52 | INT | Computed |
| Thm. 6.1 | q* >= 1 + 1/(2 Delta), Delta <= r^(r/2) (3 log2(N+1))^r | TRF | Proved |
| Prop. 7.1 | Inverse criterion for rational labels | EXT | Proved |
| Prop. 7.2 | Rational parallelograms: 21, 235, 3898, 14850 | EXT | Computed |

## Open

1. Infinitely many integer parallelograms?
2. Five-label planes among integer labels; type (3,1) is excluded by v001.1 convex-position theorem.
3. The order of min(q* - 1) over alphabets with largest label N, between (log N)^(-r) and the records.
4. k >= 4 among alphabets (pyramids need a rank-three base with q* = 2, k = 3).
5. Bounded curvature in dependent rank >= 3 among integer labels.
6. Scalar and Ricci thresholds in rank >= 3.

## v004.1 exact recomputations
- Rank-four sample: 300/300 classified, prior 206 reproduced, q in [91/90,7/4], 44 thresholds; k=1,2,3 in 231,61,8 cases.
- Exact critical-pair routine independent of triangulation; all 41 rank-two and six rank-three representative pairs verified.
- Census completeness of stored maximal flats and original full checks NOT_RERUN.
