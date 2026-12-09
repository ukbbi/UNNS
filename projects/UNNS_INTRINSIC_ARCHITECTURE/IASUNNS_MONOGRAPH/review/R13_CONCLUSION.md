# R13 — Conclusion of Chapter 30 (version 0.12)

UNNS Research Collective review, December 2026. Internal review, not an independent one.

## Principle

A research programme identifies questions to pursue; a monograph develops and synthesizes knowledge.

## Changes

- Section 30.9 is now "Structural existence and the limits of formal accessibility", a conclusion drawn from the rigidity and definability results. The sentence of the proposed text about classical results on set formation, cardinality, provability and truth was not included, in keeping with the principle of version 0.11.
- Section 30.10, formerly the catalogue of open questions, is now "The continuing investigation".
- The closing "Further mathematical directions" of Part VII, which referred to the catalogue, was removed.
- Specific problems are stated beside the mathematics from which they arise (`registers/OPEN_QUESTIONS.md`). No hypothesis of any statement was changed.
- Section 30.8 is unchanged.

## Checks

- `src/verify_012.py`: version 0.11 with the recorded changes is byte for byte version 0.12; none of the 354 formal blocks changed; all 306 labels keep their numbers.
- Scripts check_part1--8 and check_examples pass.
