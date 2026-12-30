# Theorem register, MICS-I version 008.1

Origin codes: INT intrinsic, TRF transferred, GEN general specialized, EXT extension. Numbers refer to the record of version 008.1. Status separates proved results, finite exhaustive computations (scope stated) and conjectures.

| Item | Origin | Status | Statement |
|---|---|---|---|
| 8.1 | INT | proved | For prime l, r_y/r_x is an l-th power in Q iff w_x = w_y mod l iff l divides the content of w_y - w_x. |
| 8.2 | INT | proved | l=2: x, y have the same squarefree part. l=3: x(x+1)/(y(y+1)) is a rational cube; r_y/r_x = ((y+1)s/((x+1)t))^3 for x(x+1)=c s^3, y(y+1)=c t^3. |
| 8.3 | INT | proved; checked on all 135 pairs | For r_y/r_x = (m/n)^c in lowest terms: y < m^c and n^(2c) > alpha m^c (alpha = squarefree part of m^c). |
| 8.4 | INT/TRF | proved | Integral normal form of an asymmetric bounded integer hexagon: A, B=A+QU, C, D, E, F=A+PV with integral U, V; contents g=Pc, h=(P+Q)c, 2 <= g < h < 2g. |
| 8.5 | INT | proved; checked on 311 coprime random integral hexagons | Parity classes: three disjoint pairs of equal squarefree part among the six labels (edges if P or Q even, diagonals otherwise). |
| 8.6 | INT | proved | Odd content: one of the parallel segments (A,F), (B,E) has content divisible by an odd prime l (g, h cannot both be powers of 2). |
| 8.7 | INT | proved | Centrally symmetric case: each diagonal is twice a parallel edge; diagonals have even content, three disjoint pairs share the vector sum. |
| 8.8 | INT | finite exhaustive (labels <= 4e8) | Pairs with an odd-power ratio: 134 with l=3 (two of content 6), one with l=5, (26487, 5619712), r_y/r_x = (327/112)^5; none with l>=7. |
| 8.9 | INT | observation | Cube pairs grow roughly like N^(1/6) between 3e5 and 4e8 (empirical). |
| 8.10 | INT | proved (setting) | l=3 pairs = pairs of integral points on cubic twists X(X+1)=cS^3 with equal twist c. Siegel for fixed c. No finiteness claim. |
| 8.11 | INT | proved | Partner reduction: the second segment lies in a fixed-ratio orbit for g<h<2g (seed long) or g/2<h<g (seed diagonal); computable at any height. |
| 8.12 | INT | finite exhaustive | No asymmetric bounded integer hexagon has an odd-content segment with both labels <= 4e8 (in particular A,B,E,F <= 4e8). With the symmetric exclusion at 3e5: no bounded integer hexagon of any shape with all six labels <= 3e5. 416 searches, 23 partner pairs, 46 completions, 0 hexagons. |
| 8.13 | EXT | computation | Rational labels m/n: exponent vector 2fac(m+n)-fac(m)-fac(n); injective for m <= 160. 25,443 four-label relations with m <= 70. |
| 8.13a | EXT | finite exhaustive (exact) | No asymmetric and no symmetric bounded hexagon with rational labels m <= 160 (7806 labels); the missing labels are recovered by the exact global inverse and may have any height. |
| C8.14 | EXT | conjecture | No bounded hexagon with rational labels. If true, no bounded rational-realizable configuration has a convex two-face with exactly six vertices. |
| 8.15 | GEN | proved | Simple 3-polytope, face sizes 3 or >= 7, not a tetrahedron: triangles pairwise disjoint, V even, V >= 20; V = 20 forces six triangles and six heptagons with exactly two vertices on no triangle. |
| 8.16 | GEN/INT | conditional (quadrilateral census to 30000, pentagon irrationality, hexagon exclusions of 8.12) | Bounded integer alphabets of rank r >= 3, labels <= 30000, simple hull, more than r+1 vertices: at least r+17 vertices. |
| 8.17 | INT | proved | Segment matching: d(B,C)=d(A,F)+d(E,D) with contents divisible by P; d(A,D)=d(B,E)+d(F,C) with contents divisible by P+Q; r_A r_C r_E = r_B r_D r_F; one of P, P+Q has an odd prime divisor. |
| 8.18 | INT | finite exhaustive | Every asymmetric bounded integer hexagon has at least three labels above 4e8. |
| 8.19 | INT | finite exhaustive | Exactly two triples of disjoint odd-power pairs satisfy the long-edge relation; neither extends to a hexagon. |
| 8.20 | INT | proved; checked on 416 searches and a<=200 | Orbit of a/b from divisors e of ab with e<b in the square class of a: x=e(s-1)/(b-se), y=b(s-1)/(b-se), s=sqrt(a/e). |
| 8.21 | GEN | proved; exact computation | A simple polytope with face vector 3^6 7^6 exists (truncated cube, 20 vertices). |
| 8.22 | GEN | proved | Truncated parallelepipeds of that type have no heptagonal face with equal consecutive vertex triangles (not bounded). Other realizations are not excluded. |
