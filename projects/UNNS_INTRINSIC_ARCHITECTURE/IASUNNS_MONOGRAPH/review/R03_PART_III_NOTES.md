# Reading notes on Part III and on the review of version 0.2

UNNS Research Collective review. 5 December 2026.

## Release statements

Read line by line while Part III was written: v003 T1, L1, T2, C2.1, G0, C9.5, C9.6, T6 (parts (i), (ii)), P9; v004 T2, C2.1, C2.3, P2.4, T7, P8, T9, C9.1, P10. **No gap was found.** P9 remains conditional on C_k, which is open for k ≥ 3.

Not covered by that reading: v002 P11 (short direct proof given in the text); v003 B1 (rests on a classical fact quoted without proof) and B2 (v002 P10); v002 P12, Conj. C, P13 (contained in v003 T1 and T2).

All states stay **PENDING**. This reading was made together with the writing; a separate reading remains to be done.

## Review of version 0.2: what was done

| Point | Action |
|---|---|
| Complexity classification concerns the computable infinitary hierarchy | stated in the principal results of the Introduction |
| Theorem 3.3: decidability of the four input relations | finite-search argument added at the start of the proof |
| Part I conclusion: analytic hypotheses | retained explicitly |
| Anchored reconstruction | Theorem 6.5 |
| Reconstruction in the limit | Theorem 6.6, with a table of computed estimates |
| Part III theme (existence, determination, logical access, effective recovery) | opening and conclusion of Part III; Theorem 9.1 |

## Allocation

v004 P2.5 (continuum many types for k = 2) uses v003 T4, which belongs to Part IV, although the dependency register does not list that edge. It is moved to Part IV. Part III has 25 statements.

## Sources of the text of Parts I and II

The LaTeX sources of version 0.2 were not in the workspace. Parts I and II were re-set from the version 0.2 PDF and the version 0.1 sources, and compared by text extraction. Differences of substance: the points in the table above, and the reconstruction section of Chapter 6, rewritten so that the finite reconstruction for k = 2 follows from Theorem 6.5.

## Computation

`../src/check_part3.py`: 53,582 finite checks, all passed (definability formulas for x ≤ 4000; coincidence theorem for x ≤ 6000; ball copying for k = 3, 4; edges of the figures). It also recomputes the estimates a_R and the radius bounds. These test finite instances and do not replace proofs. Release suites and the long searches for C_k: **NOT_RERUN**.
