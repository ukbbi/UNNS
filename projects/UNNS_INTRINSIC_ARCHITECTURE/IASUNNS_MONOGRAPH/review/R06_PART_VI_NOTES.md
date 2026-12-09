# Reading notes on Part VI and on the review of version 0.5

UNNS Research Collective review. December 2026.

## Release statements

Read while Part VI was written: v005 T8, P9; v006 P1, T2, T3, T4, C2.1, C3.1, L5, L6, T7, T8, L9, T10, C10.1, T11, C11.1, C11.2, C11.3, C11.4, F12. **No gap was found.**

Differences of presentation from the releases:

- v005 T8: the limit graph is written G_k^Q.
- v006 T2: the proof is written out directly; the release takes it as the case L = {1} of the argument of T3.
- v006 C11.4: the use of v002 T4 is written out.
- v006 F12: given as a finite certificate in a remark, with the release table as a figure.
- The observation that the maps of T2 preserve reachability is taken from the release's open problem OP27, and the computation for k = 3 from OP32.
- That the maps with d >= 5 change the label of the step from 1 to 4 is recorded in the release's connection record.

All states stay **PENDING**. This reading was made together with the writing; a separate reading remains to be done.

## Review of version 0.5: what was done

| Point | Action |
|---|---|
| Lemma 19.1 had lost the strength of the original | restated for injective relation-preserving maps, with the reflection argument |
| Average residual uncertainty (Chapter 17, conclusion of Part V) | wording: tends to zero as the observation radius increases |
| Chapter 18, convergent sequences | every convergent sequence is eventually constant |
| Chapter 19, lowering a definition to the first level | stated for x >= 2; the root is universally definable at the first level |
| Conclusion of Part V, states and limit structures | separate paragraph distinguishing states, limit identities and the rational scaling limit |
| Comparison of the two completions | Section 21.3, with Proposition 21.5 and a table |
| Multiplier relations and placement | Section 21.2: Proposition 21.2, Proposition 21.3, Corollary 21.4 |
| Separate coverage register for the foundational collection | registers/FOUNDATIONS_COVERAGE.md and .csv |
| Part VI: all 21 statements, with counterexamples, exclusions and conditions | Chapters 20-24; open questions left open |
| Nesting as a central theme | Introduction; Section 24.5; editorial/ARCHITECTURE.md |

## Fidelity to the originals

Prompted by the correction to Lemma 19.1, the other statements of Part V were compared again with the releases, including v004 C2.2. No further loss of hypothesis or conclusion was found. Two supporting remarks of the originals were restored in Chapter 19 (the countable conjunctions in the proof of v005 T3, and the use of connectivity and rigidity only in the first form of (i)).

**Parts I-IV have not been compared again with the originals for lost strength.** This comparison is outstanding and is distinct from the coverage count.

## Coverage

121 of 121 release statements are placed in the manuscript. This is statement coverage. It does not certify that every proof, qualification, example and supporting argument of the originals is reproduced, and it does not cover the foundational collection, which has its own register.

## Finite checks

src/check_part6.py: scaling as an induced embedding and the reachability pair of v005 P9; degrees along n!x; the integrality rule for edges and the behaviour of one stable distance; the leaf characterisation; the maps of v006 T2, T3, T4 on windows containing all neighbours; the exclusion of r_1 r_f = r_a r_e; connectivity of small states by labels at least 2; a scan of the equation of v006 T8; the identity (E1); the six-label factorisation of 4^7; the maps f_{c,d} and their composition law; the two computed figures, read from the manuscript source. All 148 decided cells of the exclusion table were confirmed by a second, independently written search. The two undecided pairs were not attempted. An altered fibre size, an altered radius and an altered undecided cell are each detected. Release test suites were not rerun (NOT_RERUN).

The checks work on finite ranges and do not replace the proofs.
