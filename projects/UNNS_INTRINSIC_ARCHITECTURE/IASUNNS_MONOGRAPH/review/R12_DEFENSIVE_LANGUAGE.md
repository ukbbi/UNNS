# R12 — Removal of defensive and anticipatory exposition (version 0.11)

UNNS Research Collective review, December 2026. Internal review, not an independent one.

## Principle

State what the mathematics establishes: hypotheses determine scope, proofs establish validity, consequences communicate significance.

## Scope of the examination

Abstract, Introduction, the seven parts with all 30 chapters and part conclusions, captions, tables and bibliography. Prose outside proofs was read in full; proofs and figure sources were searched for the relevant wording.

## What was done

- Section 30.9, "Logical boundaries", deleted in its entirety.
- Statements of what is not claimed were removed, or restated as findings or open questions.
- Commentary on verification, review and development history was taken out of the text and is kept below.
- Section 30.8 now poses its seven items as questions ("Directions towards a general characterization").
- Sections 29.4 and 30.7 present the other studies and the empirical work in their own domains.
- Every change, with its text before and after: `R12_CHANGES.md`.

## Retained as mathematics

Theorem hypotheses (including the two analytic theorems assumed in Part I and the hypothesis C_k), counterexamples, impossibility theorems, obstructions, finite certificates identified as such, and open questions.

## Documentation moved out of the text

| Subject | Record |
|---|---|
| Return map of ADJ4 (Chapter 28) | computer-assisted; certificate cited from the source work and NOT_RERUN here |
| Four scale statements (Chapter 25) | finite certificates of the cited works, cited and NOT_RERUN here; the name "wormhole" used in those works carries no physical meaning |
| Finite searches for C_k, k = 3,4,5 (Chapter 7) | reported by the research record IAS-I v003; NOT_RERUN here |
| Orbit counts for the map D (Chapter 13) | finite observation; no statement depends on it |
| Conway refinement conjecture (Chapter 29) | the source reports a candidate proof whose independent specialist review is outstanding. The whole report was removed from the text, because stating it without that qualification would overstate it. No statement of the monograph used it |
| Yang--Mills study (Chapter 29) | the source claims no proof of a mass gap |
| Other physical and empirical studies (Chapters 29, 30) | no structure-preserving map from them to G_2 or U_2 is established |
| Standing of nesting as a foundational principle (Chapter 30) | an open question, stated as such in the text |
| Bibliography | the entries UNNS_IA_R ("Coordinated mathematical proof review", IAS-I/IAS-I_REVIEW) and UNNS_IA_S ("Preparation of the mathematical synthesis", IAS-I/IAS-I_SYNTHESIS) were not cited in the text and were removed; both are at commit d4c598b8f7c5 of the research repository. "Review baseline" removed from the first entry |

## Checks

- `src/verify_011.py`: the 0.10 manuscript with the recorded changes is byte for byte the 0.11 manuscript.
- Of 354 theorem, lemma, proposition, corollary, definition, proof, remark and example blocks, three differ, all remarks (Chapters 8, 9 and 13).
- All 306 labels keep their numbers.
- Scripts check_part1--8 and check_examples pass.

## Open from version 0.10

Literature search for prior and related results; one drawing style for all figures.
