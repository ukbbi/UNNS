# AXA-I v009 — Release notes

Authorship: UNNS Research Collective. Date: 2026-12-14. Frozen predecessors: v001 to v008 (unchanged).

## What this release does

Consolidates the two independent reviews of v008 into one release ("Universal representation under arithmetic completion"):

1. **The dyadic architecture (T61 to T65).** Multiplier surjectivity by Hensel's lemma; weak connectivity for every $`k\ge2`$ by two independent proofs; the universal left-cancellative representation is $`\mathbb Q_2^\times/(\mathbb Q_2^\times)^k`$, with no continuity assumption; this group is finite, of order $`k\gcd(2,k)2^{v_2(k)}`$; the integer group maps onto it, never injectively.
2. **Collapse at zero (T66).** Admitting the zero state and the singular labels makes every left-cancellative representation trivial.
3. **A correction (T60).** The v008 sentence that the integer and Gaussian groups are abstractly isomorphic is withdrawn: they are isomorphic iff $`8\nmid k`$, the same boundary as the integer-sector embedding of T59(c).

## Verification

- Generator `scripts/run_axa9.py` (about 2 s) writes `results/summary.json` and the CSV tables.
- Independent verifier `scripts/verify_axa9.py` (about 2 s; own coordinates $`(v_2\bmod k,\ \text{sign},\ 5\text{-exponent})`$ for the power classes, own Hensel lifting, own presented-group reduction): **12/12 PASS**, including V0 (frozen manifests v002 to v008 byte-identical when the sibling releases are present).
- Inherited and NOT_RERUN: IAS-I v002 T1 as a theorem; the positive-integer step of T58 ($`c=0`$); BIA-08 and BIA-14 (read only).

## Honest scope

- T62 for $`k=2`$ is BIA-14; T62 for $`k\ge3`$ is, by keyword-level search, not stated earlier. Novelty is not assessed.
- The dyadic carrier is uncountable, so there is no window computation for universality; the evidence consists of the proofs and of independent finite checks of each ingredient (Hensel bijectivity, constructive routes, group structure, kernel criterion).
- Only left-cancellative representations of the full completed relation are treated (T66); partial-action monoids of the completed relation remain open (O40).
- Statements of the reviews that were not re-derived here are listed in CORRECTIONS.md and not registered.

## Suggested next step

AXA-I v010: the general principle (AXA-O38) — isolate which hypotheses make the universal cancellative representation the group of $`k`$-th-power classes, using the three proved instances (integers, Gaussian integers, 2-adic integers), and test it on $`\mathbb Z_p`$ ($`p`$ odd) and on a second imaginary quadratic ring (AXA-O39).
