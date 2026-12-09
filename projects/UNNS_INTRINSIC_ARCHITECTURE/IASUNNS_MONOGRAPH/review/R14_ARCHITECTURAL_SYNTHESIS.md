# R14 — Architectural consequences in Section 30.6 (version 0.13)

UNNS Research Collective review, December 2026. Internal review, not an independent one.

## Changes

- Section 30.6 ends with the subsection "Architectural consequences of the mathematical results": seven consequences (relational determination of identity; determination and accessibility; non-temporal nesting; rigidity and internal structural freedom; the algebra of structural copies; unity through exact correspondences; architecture and realization) and a closing synthesis.
- New Figure 30.3, "Four dimensions of the intrinsic architecture" (figs/dimensions.tex).
- Each consequence is tied to the theorems on which it rests: Theorems 5.4 and 7.1, Corollaries 5.5, 7.6 and 24.2, Theorem 9.1, Propositions 16.3 and 17.1, Theorem 22.2, Theorem 27.3.
- The three-tier ranking was not introduced. Complementary accessibility is kept as a research direction in `research_directions/COMPLEMENTARY_ACCESSIBILITY.md`, not in the text.
- Nothing was removed from version 0.12.

## Checks

- `src/verify_013.py`: version 0.12 with the recorded changes is byte for byte version 0.13; none of the 354 formal blocks changed; no label removed or renumbered (three added: the figure, a section label, a consequence label).
- Scripts check_part1--8 and check_examples pass. The book builds to 180 pages.
