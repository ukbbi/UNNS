# BIA-I v011 — Release notes

Release date 2026-12-12. UNNS Research Collective.

Status: locally validated research release, verifier 11/11 PASS.

New results:

- **BIA-81.** Universal exact state theorem for carry automata of $`b y = a x`$, a and $`b`$ coprime: $`a + b - 1`$ live states, all reachable
  (proved). Nesting step: $`d^{2} + d - 2`$ live states; residual machine $`t^{2} + d - 2`$.
- **BIA-82.** Reachability depth: layers increase, bound $`\lceil \log_{2} (ab)\rceil`$, exact depth equals the first-reach depth (proved; data $`d \le 200`$).
- **BIA-83.** Minimality of the carry automaton and of the residual machine (proved).
- **BIA-84.** The unrestricted nesting relation is not regular, already for powers of two; finite unions are regular (proved; union
  automata for $`N \le 40`$).
- **BIA-85.** Finite-resolution lower bound: at least $`J`$ states for correctness on words of length at most $`2J + 1`$ (proved).
- **BIA-86.** Growing-alphabet content suppression with explicit bound, $`H(C_{k}) = O(k \log \log k / \log k)`$ (proved).
- **BIA-87.** $`H(M_{k}) \le B_{k} + O(k \log \log k / \log k)`$ (proved).
- **BIA-88.** Large-label budget concentration: conditional theorem and data (open).
- **BIA-89.** Composition of nesting transducers: composition law and the invariant $`m_{j}^{2} \le 2^{k - a_j}`$ (proved); profile data
  (investigation).

Checks V1–V11:

| check | subject |
|---|---|
| V1 | state theorem for 359 coprime pairs and for $`d = 2..65`$ |
| V2 | reachability depth, $`d = 2..150`$, and 127 coprime pairs |
| V3 | minimality by table filling |
| V4 | nonregularity words, separation of prefixes |
| V5 | union automata |
| V6 | Lehmer's method, quadratic roots, failure exponent |
| V7 | magnitude budget identity on all histories, $`k \le 22`$ |
| V8 | growing-alphabet bound and cross-entropy bound |
| V9 | large-label budget data |
| V10 | composition law and invariant, all histories $`k \le 20`$ |
| V11 | summary consistency |

Corrections: three refinements to v010 (BIA-74 inequality, BIA-80(c) at $`d = 2`$, BIA-73(c) completeness) and the reading of BIA-79
(CORRECTIONS.md).

Frozen: v001 to v010 unchanged.
