# MICS-I version 001.1: theorem register

Notation: step laws p_i proportional to k_i exp<theta,w_i> with positive weights k_i, points w_i of affine rank r,
curvature operator R, integrability threshold q*, blow-up exponent G*, relation a (sum a = 0, sum a w = 0).
"Proved" means a proof is given in the record. "Checked" names the item of `code/verify_mics_i_v001_1.py`.

| no. | statement | hypotheses | status | checked |
|---|---|---|---|---|
| 3.1 | a displacement point of an integer label is never a convex combination of others | positive integer labels | proved | V01 (finite set) |
| 3.2 | vertices only; no collinear triple or interior point; every relation has two entries of each sign | distinct integer labels | proved | V01 |
| 4.3 | \|R - 1/4\| <= C / lambda_{r-1}; component form 1/sqrt(lambda_i1 lambda_i2) | any finite configuration | proved | V02 (sampled) |
| 5.1 | integral of \|R\| is finite, so q* >= 1; same for exterior powers of the shape operator | any finite configuration (the case without relations is trivial) | proved (uses o-minimality) | none |
| 6.1 | exact component formula | one relation | proved | V03 |
| 6.2 | log-asymptotics; q* = min V/rho, G* = max 2 rho/delta | one relation | proved | V04, V05 |
| 6.3 | both exponents attained on two-level profiles | one relation | proved | V04 |
| 7.1 | G* = 2 max(1, S/tau) | rank >= 3, one relation on >= 4 labels | proved | V05, V09 |
| 7.2 | G* >= 2; equality iff both sign classes have <= 3 members | as 7.1 | proved | V05 |
| 8.1 | four-label lemma | >= 5 non-zero entries, sum 0 | proved | V06 (bounded ranges) |
| 8.2 | 1 < q* <= 3/2, or q* = 7/4 for a proportional to (2^k, (-1)^2k), k >= 2 | circuit, rank >= 3 | proved | V07, V07b |
| 8.3 | q* = 3/2 for (1^k, (-1)^k) | k >= 3 | proved | V07b |
| 8.4 | q* <= 1 + 3/(2(r+1)), equality at the barycentre | one positive entry, rank >= 3 | proved | V07, V07b |
| 8.5 | R = 1/4, or 1 < q* <= 7/4 and \|R\| not square integrable | rank >= 3, one relation | proved (uses the planar q* > 1) | V07 |
| 9.1 | polar duality (R - 1/4)(R* - 1/4) = 1/16 and volume bound for \|det A\| | circuit | proved | V10 |
| 9.2 | signature of R - 1/4 | one relation | proved (uses the signature law) | V10 |
| 10.1 | curvature operator and threshold of a join | affinely independent placement | proved | V10 |
| 10.3 | transfer law for the curvature tail; flat square base gives tail ~ pi^2 s^(-3/2)/12 | pyramid | proved | V12 |

Examples: 7.3 (G* = 5 for labels 3..8, V08, V09), 7.4 (closed form, V11), 8.6 and 10.2 (integer examples, V08).

## Facts taken from the monographs
Sphere isometry, finite volume, face distance, signature law, four-label classification, total curvature of planar
sectors, pyramidal compression, block universality, planar inverse-square bound, planar q* > 1.

## Open
1. Largest q* in rank three (bound 3/2; largest found 11/8).
2. Attainment of 3/2 for odd r >= 9 with r not 1 mod 3.
3. Exact growth law with two or more relations.
4. Whether G* is unbounded over integer alphabets of a fixed rank.
5. Which relation types integer labels realize.
