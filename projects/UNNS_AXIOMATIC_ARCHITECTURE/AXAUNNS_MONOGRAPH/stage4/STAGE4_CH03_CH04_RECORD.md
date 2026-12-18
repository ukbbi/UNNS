# Stage 4 record: Chapters 3 and 4 (version 0.4.0)

**UNNS Research Collective.** Supporting research record; it may use the research identifiers that the manuscript does not. It describes the writing of Chapters 3 and 4 as one unit and records what is, and is not, claimed.

## 1. Scope and method

Chapter 3 (The Elementary Laws of Generative Operations) and Chapter 4 (Persistence and Structural Decomposition) are written from the frozen registers v003 to v005 and their correction records. Proof order for Chapter 4 follows `stage3/CH04_PROOF_REVIEW.md`. No research release is created and no frozen source is changed. The editorial rule of `EDITORIAL_NOTES.md` Section 11 is applied: internal identifiers do not occur in the public text; the concordance (`MANUSCRIPT_CONCORDANCE.csv`) maps registered results to manuscript labels and numbers.

## 2. Registered results and their manuscript place

| Register | Manuscript place | Note |
|---|---|---|
| T18 | Chapter 3: composition associative (action strongly); failure of weak associativity for every k | domain corrected as in C-v004-02; formula of T27 item 2 proved for every k |
| T19, T20, T27 (3) | Chapter 3: commutation criterion, count, four levels | hypothesis that both labels are admissible is stated (C-v004-03) |
| T23, T27 (4) | Chapter 3: cancellation; what the multiplier forgets | determination, not cancellation, fails (C-v004-05); the single-multiplier statement uses the inherited atomicity theorem of Chapter 2 |
| T21 | Chapter 4, as a corollary of the repetition law | the crosswalk keeps the registered chapter assignment 3; following the proof review (two-label formula as a specialization, with a forward reference) the statement is placed after T28. Chapter 3 contains the repetition dichotomy and forward-references the exact count. |
| T28 | Chapter 4: repetition law; order dependence; pair repetition | round index t is distinct from the degree; domain of an integral pair N^(k-1) in every degree (C-v005-02), proved directly from the denominators |
| T29 | Chapter 4: threshold law | integral degrees 2..kappa (C-v005-01); degree one is an arithmetic extension |
| T22, T25 | Chapter 4: quadratic pairs | descent proved through the invariant K, not through a separate computation |
| T26 | Chapter 4: pairs by degree | finite bound table reproduced |
| T30 to T32 | Chapter 4: uniform thresholds, finite stable population, permanent stabilization | stated for each fixed length; K_l is a sufficient bound |
| T33, T34 | Chapter 4: twelve triples (derivation table), decomposition | indecomposability concerns positions, not factorization |
| T35 | Chapter 4: lower bounds | kappa_max(l); 5 <= kappa_max(3) <= 23 stated; sharpness open |
| T36 to T38 | not in these chapters | Chapter 5; Chapter 3 only states that cancellation at the level of partial transformations is treated there |
| T17, T24 | Chapters 1 and 2 | Chapter 3 adds one statement (no left or right identity of the nesting operation) |

## 3. Statements in the text that are not stated in a register

- No left identity and no right identity of the nesting operation (Chapter 3, three lines).
- Commutativity of the nesting operation is vacuous (the register's atlas entry), proved there.
- The multiplier relation r(2)^(k(k-1)) r(3)^(k^2) = r(1)^(k^2+2k-1) for every k, with different lengths of the two histories: the register gives it as an example in an open problem; the text states and proves it. Different lengths: the difference k^2-3k+1 is never zero.
- The two-argument proof of the stable bound is as in the register; the derivation of the invariant-preserving descent uses the symmetry of K.

## 4. Discrepancy found in a frozen register (not edited)

The register of the fifth investigation lists, among the stable pairs, the largest labels of the stable populations as attained by (1), (1,3), (2,4,15), (2,4,16,255), (2,4,16,256,65535). The pair (1,3) has amplification 8/3 and is not stable; the stable pairs are (1,1), (1,2), (2,3) (three, as counted in the register), and the largest label 3 is attained by (2,3). The text uses (2,3). The frozen register is not changed; the discrepancy is recorded here.

## 5. Finite checks (`scripts/chapters_3_4_checks.py`, evidence `stage4/evidence/chapters_3_4_checks.json`)

Exact integer or rational arithmetic; all assertions pass. Associator formula and domain (23,041 triples with both sides defined, k=2..5); commutation criterion and count (3,896 states, k=2..5); round examples; coincidences among pairs with labels up to 1000; multiplier relation k=2..12; repetition law on 9,000 random cases and the two-label specialization on 20,000; threshold law on 60,000 words (degrees 2..13); integral quadratic pairs below 3000 against the four chains, invariants and growth rates to 10^40; integral pairs by degree 3..8; cubic bound table; prefix inequalities of both uniform-bound arguments (44,990 words); thresholds table for l=1..8; stable populations l=1..5 (1, 3, 12, 83, 1323), brute-force check for l=3 (labels below 400); eleven initial pairs and thirteen candidates; decomposition counts at k=2..12 and 20; lower-bound witnesses; maximum finite threshold over triples with labels up to 400 (5, attained by (3,11,32) and (4,8,15)). These checks illustrate the statements; the proofs are in the text.

## 6. Not claimed

- No independent proof review of Chapters 3 and 4, and no assessment of novelty.
- The counts of stable words for l=4 and 5 are exact computations by the script of this release; they are data and are not used in a proof.
- Sharp values of kappa_max(l), l >= 3, and the classification of persistent triples at k=2 remain open and are stated beside the theorems.
