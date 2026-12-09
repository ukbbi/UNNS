# Provenance of ICA-I v004

UNNS Research Collective.

**Question.** After v003 showed that the nesting graph determines the arithmetic of 4x, 2x, -x, ±ix, (1±i)x and fixed valuation classes, but not divisibility, multiplication, addition or component membership in first-order logic, the open questions were: what is the full symmetry of a dyadic component, whether a complex orientation exists intrinsically, and where the logical boundary lies once finitely many elements are named.

**Inputs.** A proposal for v004 (component symmetry, parameter-robust locality, complex orientation, logical recovery, formula complexity), an assessment of v003 with documentation corrections, and a coordinated research specification fixing the numbering T45–T56, work packages WP01–WP12 (WP10 exploratory), acceptance items A1–A12, verification items X01–X12, the release layout, and the rule that statuses follow proof review. The documents are kept with the supplied project files; their content is summarised here and in `ICA-I_v004/THEOREMS.md`, `CORRECTIONS.md` and `DEPENDENCIES.md`.

**Specification followed.** Symmetry (T45–T47, T50); parameter-robust locality (T48, T49); orientation (T51–T54); deterministic recovery (T55); formula complexity (T56). Releases v001–v003 are marked Frozen; documentation corrections to v003 are recorded in v004 (K4–K8).

**Deviations from the proposal, recorded for the registry.**
- The finite-parameter locality argument uses a block form of the far-tuple lemma (T49a): the parameter block must not be moved by the conjugation, so the distance conditions are imposed on the parameters as well.
- Addition (T49c) is proved by treating the pair (y, x+y) as one block and varying the first summand between two states of equal type; the v003 counting proof is kept as an independent argument.
- The chain in T50 is a chain of groups acting on D; the two last groups are distinguished by structure (valuation levels are preserved), not by cardinality.
- Oriented quarter-turn recovery (T53) is stated for FO+TC; the FO+DTC question is recorded as OP19.
- Review discussion and status: `ICA-I_v004/review/REFEREE_NOTES.md`.
