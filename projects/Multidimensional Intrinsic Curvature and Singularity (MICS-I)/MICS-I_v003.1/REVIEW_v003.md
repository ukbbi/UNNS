# UNNS Research Collective review of MICS-I version 003

Scope: statements, proofs and computations of version 003. Decision: the central results stand; version 003.1 corrects
four points and adds three computational improvements.

## Checks made

- 33 of 33 file checksums of the package.
- Four tail constants (pi^2/12, 1/9, 1/(81 sqrt 3), and the planar constant) recomputed independently.
- Separation of the scalar curvature from the operator and the Ricci tensor: thresholds 5/4, 5/4, 5/4 with exponents
  of growth 1, 1, 0.
- Sharp planar thresholds 5/4, 7/6, 13/12, 29/28, 99/98 for N = 3, 4, 7, 15, 50.

## Corrections

| Item | Finding | Decision |
|---|---|---|
| A | Example 3.5 and Figure 3: the transverse integral is pi^2/8, not 3 pi^2/8; C = (2/3)(pi^2/8) = pi^2/12 is correct | Corrected; the check script tests the integral (1.233700550136165) and the critical volume (1) |
| B | Remark after Corollary 7.2: "smooth corners = classical smoothness of the toric variety" is too strong. W = {(0,0),(2,0),(0,2),(3,3)} satisfies the criterion at the origin, while z^2 = x^3 y^3 is singular | Remark corrected; Theorem 7.1 unchanged; example added to the checks (rho < 0 on the normal cone of the origin, global q* = 2, k = 2) |
| C | Corollary 4.2: the conditional density is proportional to a(s, beta) e^(-Sigma); the rate O(1/log T) was not proved | Proof restated with the factor a(s, beta); the rate is withdrawn, convergence is weak |
| D | The abstract and README must say that the tail-law form holds separately for each observable; q_S = q_Ric = q* and equal multiplicities are open | Done |
| E | Theorem 6.3: scope (the denominator Delta - 1 vanishes at Delta = 1) | Statement now: Delta = 1 bounded; Delta >= 2 singular implies the bound; equality for every integer Delta >= 3 |

## Computation

- Critical dimension k is computed from exact rational ranks, not from floating-point Delaunay data.
- Scripts return a non-zero exit code on failure.
- A script using only the standard library verifies the Gauss equation, the Ricci and scalar excess for Proposition 5.2
  in exact rational arithmetic.
