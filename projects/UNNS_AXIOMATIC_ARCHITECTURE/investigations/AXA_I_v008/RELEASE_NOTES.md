# AXA-I v008 — Release notes

Authorship: UNNS Research Collective. Date: 2026-12-14. Frozen predecessors: v001 to v007 (unchanged).

## What this release does

Consolidates the two independent reviews of v007 into one release ("Axiomatic Necessity and Recurrence Formation / Comparative Universal Representations"):

1. **The universal monoid $`U_k`$** of the binary nesting operation (T50 to T55): singleton word classes, free submonoids of infinite rank, non-commutativity, failure of left cancellation, no zero, a strict hierarchy over its commutative quotient and over $`G_k`$, and a recurrence contrast. The torsion of v007 is a property of the cancellative quotient, not of the operation.
2. **Corrections** (T53): left cancellation suffices in T46; the two-sorted theorem of v007 (T49) is withdrawn and restated with the correct universal objects.
3. **Fibres in every degree** (T56): an exact finite parametrization; the rigidity interval of T44 extends to $`1<Q_0\le2`$.
4. **The Gaussian comparison** (T57 to T59): connectivity of architecture D, its universal cancellative representation $`K^\times/(K^\times)^k`$, the unit sector $`\mathbb Z/\gcd(4,k)`$, and a new injectivity criterion for the integer sector (injective iff $`8\nmid k`$).

## Verification

- Generator `scripts/run_axa8.py` (about 25 s) writes `results/summary.json` and the CSV tables.
- Independent verifier `scripts/verify_axa8.py` (about 45 s; own implementations of the word search, Gaussian arithmetic, presented-group reduction and window lattice): **17/17 PASS**, including V0 (frozen manifests v002 to v007 byte-identical when the sibling releases are present).
- Inherited and NOT_RERUN: IAS-I v002 T1 as a theorem; v007's T46 existence/window checks; the v007 verifier.

## Honest scope

- The Gaussian results concern architecture D as defined in ICA-I v001; the dyadic comparison is only a research question (AXA-O36).
- Window computations show consistency with the stated universal objects; the proofs are in REGISTER.md.
- Novelty is not assessed; a keyword-level provenance search found no earlier statements (SOURCE_PROVENANCE.md).

## Suggested next step

AXA-I v009: the dyadic architecture (AXA-O36) with the connectivity and universal-representation questions posed in the same form as T57 and T58; or the structure of $`U_k`$ beyond singleton classes (AXA-O32, O35).
