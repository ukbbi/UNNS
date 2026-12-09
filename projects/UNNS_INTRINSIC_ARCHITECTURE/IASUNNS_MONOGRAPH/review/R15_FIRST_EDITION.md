# R15 — Version 1.0, First Edition

UNNS Research Collective review, December 2026. Internal review, not an independent one.

## Localized corrections

| Place | Change |
|---|---|
| Section 30.2 | "labelled order of ancestry" became "bare relational order of ancestry"; the return of the collective evolution is stated as eventual, not necessarily from the initial state |
| Section 30.5 | the collective recurrence is described as eventual |
| Section 30.6, relational determination | unique determination of the coordinates is distinguished from their effective recovery under the conditions of the reconstruction theorems (Theorem 9.1, Corollary 9.3) |
| Section 30.6, existence without selection | "a distinguished successor" replaced by the statement that no rule of selection among the occurrences at a state is prescribed |
| Section 30.6, unity through exact correspondences | cites Corollary 16.2 (finite identification) |
| Section 30.6, closing synthesis | "governing aspects of intrinsic organization" |
| Figure 30.3 | caption simplified and the corresponding parts named |
| Section 30.7 | the opening sentence now includes the independently defined structures studied beside the nesting law: books, words and linear recursions |
| Section 30.8 of version 0.13 | moved to `research_directions/GENERAL_CHARACTERIZATION.md` with its references. Sections 30.9 and 30.10 are now 30.8 and 30.9; no reference was affected, since all cross references are by label |
| `registers/FIGURES.csv` | Figure 30.3 added (75 figures and 2 tables) |
| `registers/FOUNDATIONS_COVERAGE.*` | the place of H-01 to H-06 now reads "the continuing investigation"; the only change |
| `src/verify_011.py` to `verify_100.py` | docstrings and printed messages carry their own version numbers; each imports its own revision script |

## Checks

- `src/verify_100.py`: version 0.13 with the recorded changes is byte for byte version 1.0.
- All 354 formal blocks unchanged; 309 labels, none removed or renumbered.
- Scripts check_part1--8 and check_examples pass. The book builds to 179 pages.
- Every bibliography entry is cited.

## Record correction

The table heading of the version 0.13 section of `REVISIONS.md` carried a wrong version number; it now reads 0.12 and 0.13.
