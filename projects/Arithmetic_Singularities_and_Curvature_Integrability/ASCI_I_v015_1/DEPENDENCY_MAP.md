# ASCI-I — dependency and reference map (frozen at v015.1)

Graph: `dependency_map.dot` / `.png` / `.pdf` (clusters = research lines; dashed = conditional/open). Arrows read "is used by". The table is the authoritative form.

## 1. Internal dependencies (what each item uses)
| Item | Uses (internal) | Uses (external / inherited) |
|---|---|---|
| T06–T12 (circuit formula, q\*, bounded curvature) | T01–T05 | elementary integration |
| T13–T15 | T10, T11 | exhaustive integer enumeration (n=5,7,11) |
| T19–T24 | T13, T10 | exhaustive exact computation (Δ=120) |
| T25–T30 | T13, T19 | PARI (rank, torsion); Mazur, Kubert (Tate normal form) |
| T31–T39 | T25–T30 | Shioda–Schütt (Γ1(7) surface), Mazur; computer algebra |
| T36a (index = lcm of denominators of e<sub>i</sub>∧e<sub>j</sub>) | T27 | [M] Thm 14.6(iv) |
| T40–T48 (alphabets, B<sub>min</sub>=46, A<sub>B</sub>) | T36, T41a | exhaustive enumeration |
| T49–T52 | T45, Dirichlet–multinomial pmf | volumes of polytopes (Qhull, cdd exact) |
| T55 (\|Aut\|=1) | T27, T29 | — |
| T56 (recurrence ⇔ equal dets; positive ⇒ convex n≤8) | T13, T25 | — |
| T58′ (A<sub>B</sub><sup>(c)</sup>≤256B⁶/((u+g)(v+h))²) | T49 | lattice-point counting |
| T59, T72 (sieve, N<sub>q</sub>(T)≪T log T) | T27 | Hasse bound, large sieve (Gallagher), Barroero–Widmer |
| T60, T61, T73 | T49, T58′, T59, T72 | Gaussian/Poisson identity; discrepancy of ellipses |
| T62 (corner lower bound) | T41 | — |
| T69, T74 (fixed-class exponents, rank lemma 7r≥3m, m−r≤8) | T58′, T62 | linear algebra (decomposable tensors) |
| T75 (uniform bounds; global B⁻⁸ for α>11/14) | T58′, T72, T74 | AM–GM |
| T77–T80 | T01–T08 | exhaustive exact enumeration B≤26 |
| T81–T85 | T01–T12, Lemma d | [M] M101; Sylvester/Reed (E[area]=1/12) |
| T86–T90 | T82b, T83b | face/flag calculus (N1–N3), Dirichlet integrals |
| T91 (transfer) | T55, T56, T36a | edge lattice =ℤ² (803/803 X) |
| T92 (Hölder) | T91 | Hölder inequality |
| T93 | T91, T58′ | — |
| T94 (fixed class corner law) | T91, T92, T93 | restricted Hölder; dominated convergence; exponents consistent with T74 |
| T95 (rays) | T96d | — |
| T96a (ear area, width–area) | T91 | — |
| T96b (D=lcm) | T36a, T91 | linear algebra over F<sub>p</sub> |
| T96c (min triangle=D) | T91 | unimodality of linear functionals on convex polygons |
| T96d (row lemmas) | T56 (a<sub>i</sub>>0), T91 | — |
| T97a (class summability, α<11/21) | T92, T96d, T96b; class-from-pair determination (v010) | dyadic counting; divisor bound |
| T97b (reduction) | T94, T97a, T75 (large α bounds) | dominated convergence |
| T98 (Fatou) | T94 | — |
| Const 5.09e-5 | T97b, OP1; exact class sums (C code) | numerical truncation |

## 2. External references used
Hasse bound; Mazur's torsion theorem; Kubert (Tate normal form); Shioda, Schütt (K3, modular surface of Γ1(7)); additive/large sieve (Montgomery, Gallagher); Barroero–Widmer (lattice points in definable families); classical lattice-point discrepancy for ellipses; Sylvester/Reed (random triangle in a triangle, 1/12); Harel–Rabin (equal-area polygons, Amer. Math. Monthly 110(7), 2003; located by publisher record, not opened); Rabin (equal-area polygons); PARI/GP for elliptic-curve data; Qhull and cdd (polytope volumes); monograph [M] (frozen, read-only): Chapter 14, Thm 14.6(iv), M74 (collision lattice), M101. Exact bibliographic data for Rabin and some [M] result numbers were not re-verified beyond the earlier errata (v005.1, v007.1, v009.1).

## 3. Reference/supersession chain (which version to cite)
| Topic | Cite | Do not cite |
|---|---|---|
| uniform class bound | T58′ (v010) | T58 (v009) |
| C<sub>A</sub> lower bound | T60′ (v011 corrected) | v010 decimal |
| fixed-class exponent | T74 (≍), refined by T94 (v015.1) | T53, T69 for exponents |
| sieve | T72 (v011) | T67 (v010) |
| A<sub>B</sub> error | T73 (v011) | T68 (v010) |
| face counts | v014.2: 402 / 24 / 12 | v014.1: 339 / 87 |
| κ at α=⅓ | 4.5495 (v014.2) | 4.44 |
| T88 | v014.2 (s=S+min α) | v014 |
| class sum, global law | T97a, T97b, T98 (v015.1) | v015 T97 |
| D=lcm | T96b (v015.1) | v015 remark on cyclic quotient |

## 4. Open-problem dependencies
OP1 (mixed part) ⇒ global Jeffreys law (via T97b) ⇒ the constant 5.09e-5 once OP2 is settled. OP3 needs a new summability argument (the dyadic counting of T97a gives exactly 11/21). OP5 (H1, σ) is not used by any proved item.
