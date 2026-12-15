# AXA-I v008 — Source provenance

Authorship: UNNS Research Collective.

## Frozen inputs (read only, not modified)

- AXA-I v001 to v007 (this repository). v007 was the subject of the two independent reviews consolidated here.
- IAS-I v002, `PROOFS.md`, Theorem T1 (connectivity of the integer architecture, every $`k\ge2`$): used as an inherited fact (INHERITED, NOT_RERUN as a theorem) in AXA-T53, T57 and T58. Its proof works in the quotient monoid with $`[N+1]^k=[N]^{k-1}`$; the Gaussian proof of AXA-T57 follows the same pattern and adds the unit and norm-induction steps.
- ICA-I v001, `02_THEORY/ICA-I/ICA-I_v001/proofs/P01_foundations.md`: definition of the architectures A to E; architecture D has states $`\mathbb Z[i]\setminus\{0\}`$, labels $`N\ne0,-1`$ and the admissibility condition used in AXA-T57 to T59. ICA-I T04 (THEOREMS.md) concerns architecture C (Gaussian states, positive integer labels) and is not used.

Source for reading these files: the pinned read-only local reference clone (commit 3a56310c76259ad6238a6b7dc52d05c22c772d57), used because GitHub access was obstructed.

## Provenance of the results

| Result | Origin |
|---|---|
| T50, T51, T52 (left cancellation failure, no zero), T54, T55 | proposed in the independent reviews; re-derived and verified here (the iff form of T50 and the "no zero" argument are written out in this release) |
| T53(a) | observation in the first review, confirmed (our v007 proof used left cancellation only) |
| T53(b) | corrected in both reviews; proof rewritten here; the free-product universal object is the first review's formulation |
| T56 (parametrization, boundary $`Q_0\le2`$) | proposed in the first review; re-derived and checked on the census |
| T57, T58 | proposed in the second review (proofs checked line by line; presented-group and window computations are ours) |
| T59(a),(b) | in the second review; **T59(c) (injectivity iff $`8\nmid k`$) is new in this release** and was derived during consolidation |

## What was and was not searched

- Keyword searches (power-free, torsion, universal group, group completion, $`\mathbb Z/k`$) over IAS-I v001 to v006, ANS-I v001 to v015 and IA-001 `PROOFS.md` files found no earlier statement of the results above. ANS-II uses "torsion" for torsion multipliers, a different notion.
- A search of the ICA-I THEOREMS and RESULTS files for "weak component" and "architecture D" found the architecture-C statement (T04) only; no connectivity or universal-representation statement for architecture D was found.
- These searches are keyword-level, not exhaustive; no external literature search was made. **Novelty of any result is not assessed.** Illustrative examples are methodology, not novelty claims.

## Record of a correction to an interim remark

During preparation an interim status message stated that weak connectivity of the full Gaussian architecture D already appears in ICA-I for quadratic cases. That statement had not been verified and, after the searches listed above, **is withdrawn**: only architecture C (T04) is covered there.

## Not run

The scripts attached to the reviews were not executed. All numerical evidence in this release comes from `scripts/run_axa8.py` and the independent `scripts/verify_axa8.py`.
