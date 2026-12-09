# Reading notes on Part V and on the review of version 0.4

UNNS Research Collective review. December 2026.

## Release statements

Read while Part V was written: v004 C2.2; v005 L1, T2, T3, T4, T5, P6, T7, C7.1, P10, T11, C11.1, T12, P13, P15, P16. **No gap was found.**

Differences of presentation from the releases:

- v004 C2.2: connectivity is stated for the assertion on the two regimes.
- v005 T3: the levels are defined over finitary quantifier-free formulas.
- v005 P6: the neighbour count is stated for every k after the proof.
- v005 C7.1: the radius for the finitary definition is taken from the computable bound of v004 P2.4, in place of the effective form of Gaifman's theorem.
- v005 P10: the self-embeddings are obtained from the ratio condition; the scale-copy theorem is cited.

All states stay **PENDING**. This reading was made together with the writing; a separate reading remains to be done.

## Quoted results not proved in the text

Montalban's theorem on Pi_2 Scott sentences; the definition of Scott complexity (Alvir, Greenberg, Harrison-Trainor, Turetsky); Sierpinski's characterization of the rationals; Brouwer's characterization of the Cantor set; preservation under embeddings; Gaifman locality. Bibliographic data of the new references (Montalban, Alvir et al., Sierpinski) were checked by web search; the statement of Montalban's theorem was seen in a published survey quotation. The cited theorems are otherwise still to be compared with their sources in the form used.

## Review of version 0.4: what was done

| Point | Action |
|---|---|
| Theorem 15.3: both directions | statement and proof extended |
| Dense, meagre and null set of exceptional words | Corollary 15.5 |
| Chapter 12, bounded movement | restricted to definable injective partial functions, with the constant map as the reason |
| Chapter 12, symmetry obstruction | parameter-free formulas, or symmetries fixing the parameters |
| Part IV conclusion | replaced by the formulation of the review |
| Equivalence of finite identification | Corollary 16.2 |
| Identity complexity, observation geometry, information retention, convergence | Chapters 19, 16, 17, 18 |
| Scott complexity and self-embeddings | Chapter 19, placed last as the approach to Part VI |
| Scope of "information geometry" | stated at the opening of Part V: ultrametric and completion, refinement, conditional entropy |

## Finite checks

src/check_part5.py: covers against the definition and the neighbour count; scaling as an induced embedding; the data of the three computed figures (separation tree, conditional entropy, radii along primes), read from the manuscript source and recomputed; ball reproduction and the necessary conditions of v005 T11; the divisibility fact of C11.1; the existential and universal descriptions on random digraphs; colour-refinement certificates that rooted automorphisms fix chosen states; the two defining properties of the state 1; the universal definitions in the one-sided Fibonacci word. An altered entropy value and an altered radius are each detected. Release test suites were not rerun (NOT_RERUN).
