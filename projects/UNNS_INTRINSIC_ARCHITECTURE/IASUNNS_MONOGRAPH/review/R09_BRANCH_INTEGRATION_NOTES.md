# Integration of the four research branches: notes on version 0.8

UNNS Research Collective review. Written 5 December 2026. Review state of every statement: **PENDING**.

These are notes on the integration and on its finite checks. They are not the coordinated review and assign no state. Sources are read at commit `7924109bb51c5d5b54c04fad12bbf84ebfc6fb4a`, read-only.

## What was done

| Request | Where |
|---|---|
| Theorem 28.4: minus sign in the discrepancy identity | corrected; identity checked numerically over 1999 steps |
| Mathematical Foundations | Theorems 26.5-26.7, Proposition 28.6, Theorem 28.7; square-root reduction after Theorem 26.1 |
| Generative Geometry | Proposition 26.4; relation of arithmetic and geometry in Section 26.1; factorization form in Chapter 30 |
| Complex Echoes and Admissibility | Section 26.8 (escape bound, projection and observation counterexamples), with no map to the step graph claimed |
| Regime Synthesis | Section 30.7: empirical investigations kept apart; no correspondence claimed |
| synthesis | Section 30.6 (invariant triangle, unit nesting, determination, existence without selection); Introduction |
| atlas and access records | `registers/ATLAS_ACCESS_MAP.csv`: 25 objects and 15 mechanisms |
| branch results with source, hypotheses, standing and treatment | `registers/BRANCH_INTEGRATION.csv` |
| statement numbering | all labels of version 0.7 keep their numbers (compared from the auxiliary files) |

## Extent of the reading

This bounds the extraction and is to be taken into account by the coordinated review.

- Mathematical Foundations: volume I read for the results listed; volume II read through its introduction and statement records, not proof by proof.
- Generative Geometry: the four manuscripts through their abstracts, statement lists and the passages used; not the individual releases.
- Complex Echoes: the synthesis manuscript in its first third and the repository overview; later sections through the overview only.
- Regime Synthesis: the two top-level documents in part; the manuscripts of the individual topic folders were not read.

## Checks

`src/check_part8.py`: common values of label sets; retention along the collective successor on 1881 rational states; the criterion G = 1 below 2000 and the three-step return for multiples of 4 below 40000; the two order counterexamples by exhaustive enumeration; the new occurrence used in Theorem 26.7; realization of the relation r1^7 = r2^2 r3^4; the escape bound; the sign identity. All earlier check scripts pass.

## Points for the coordinated review

1. Theorem 26.7 uses Dirichlet's theorem and a value-valued rule on all pairs; confirm the domain of "advanced along their labels".
2. Theorem 28.7: the collective successor is an adopted rule; the intermediate values are not claimed to be descendants.
3. Section 26.1: the statements cited from Generative Geometry I and III are not reproved.
4. Regime Synthesis, Foundations document, Section 3.1: the printed definition of the persistence set (pairs i < j with L_j - L_i > eps of an ordered sequence) leaves "inversions" empty unless a perturbed order is meant, which the passage does not define. The synthesis "Nature as Structural Motion", Section 3.1, describes the two sides of the inequality differently (invariant fraction and admissibility volume). The monograph therefore states no formula from these documents. The definition should be settled at source before any mathematical use.
5. The determinant, finite-grammar capacity and rotation-reduction proofs remain the first items of the coordinated review.

## Literature and novelty

Not assessed.
