# R01 and the first part of R02 — reading notes on the proofs used in Part I

UNNS Research Collective review. 4 December 2026.

Scope: the proofs of the 23 statements of v001 and of v002 T1, L2, L3, T4, C4.1, C4.2, T5, read line by line while Part I was written. **No gap was found.** The states below are proposals for decision; the registers of the reference collection and the crosswalk remain **PENDING**. This reading was made together with the writing; a separate reading remains to be done before states are assigned.

| Manuscript | Source | Proposed state | Note |
|---|---|---|---|
| 1.3 | v001 T1 | PROVED |  |
| 1.4 | v001 C1.1 | PROVED |  |
| 1.5 | v001 C1.2 | PROVED |  |
| 1.7 | v001 T2 | PROVED | first implication proved directly (the release cites IS Thm 42.6(ii)) |
| 1.8 | v001 C2.1 | PROVED | rests on v001 T2; the register's edge to v001 T4 comes from the text GIG-T4 and is not a dependency |
| 2.1 | v001 T3 | PROVED |  |
| 2.2 | v001 C3.1 | PROVED |  |
| 2.3 | v001 C3.2 | PROVED |  |
| 2.4 | v001 T5 | PROVED |  |
| 2.5 | v001 C5.1 | PROVED | identification with GIG pieces rests on the cited definition, not re-read here |
| 2.6 | v001 Lemma 4.1 | PROVED |  |
| 2.7 | v001 T4 | CONDITIONAL | conditional on ANS-I T14b with corollary and ANS-II ANS2-T02; these were not re-read here |
| 2.8 | v001 C4.1 | CONDITIONAL | conditional, as v001 T4 |
| 3.1 | v001 T6 | PROVED |  |
| 3.1 | v002 T1 | PROVED |  |
| 3.2 | v001 C6.1 | PROVED | cites decidability of multiplication (classical) |
| 3.3 | v001 T7 | PROVED | uses J. Robinson's definition of addition (classical); identity checked on a finite range |
| 3.4 | v001 C7.1 | PROVED | uses classical decidability and undecidability results |
| 3.5 | v001 C7.2 | PROVED |  |
| 3.6 | v001 C7.3 | PROVED |  |
| 3.7 | v001 C7.4 | PROVED |  |
| 3.8 | v001 T8 | PROVED |  |
| 3.9 | v001 C8.1 | CONDITIONAL (in part) | explanatory remark; the part on critical exponents inherits the condition of v001 T4 |
| 3.10 | v001 T9 | PROVED |  |
| 4.1 | v002 L2 | PROVED |  |
| 4.2 | v002 L3 | PROVED | estimate $y\le r_y\le 2^ky$ confirmed |
| 4.3 | v002 T4 | PROVED |  |
| 4.4 | v002 C4.1 | PROVED |  |
| 4.5 | v002 C4.2 | PROVED | uses Hermite's identity (classical) |
| 4.6 | v002 T5 | PROVED |  |

## Matters for the correction ledger

1. Dependency register: the edge `v001 C2.1 → v001 T4` is a parsing artefact of the citation `[GIG-T4]`. The actual dependency is v001 T2, which the register does not list.
2. Covering pairs: the statement that elementary steps are exactly the covering pairs is v001 C3.1 (resting on v001 T3). A source table that gives it as T3 alone should name C3.1.
3. Declared dependencies are incomplete in places; the crosswalk column `Dependencies used in manuscript proof` records the explicit references of the Part I proofs.

## Computation

`../src/check_part1.py` (finite instances of the explicit examples, of v002 L2, of the degree formula and of the numerical abscissae): all assertions hold. The release suites of v001 and v002 were not run again (**NOT_RERUN**; no release file changed).
