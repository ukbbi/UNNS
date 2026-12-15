# AXA-I v005 — Axiomatic abstraction, stability and structural decomposition

Authorship: UNNS Research Collective.

v001 to v004 are frozen and unchanged. v005 asks which distinctions of a generative architecture a mathematical axiom needs, and how recurrence (nesting degree $`k\ge2`$) changes them.

## Principal results

- **Abstraction (T36 to T38).** Routes act on states by partial maps $`F_w`$ determined by a pair $`(D_w,\rho_w)`$ with an explicit composition law. Cancellation fails on both sides at the level of maps (witness: $`(1,2)`$ against $`(2,1)`$, every $`k\ge2`$). Identifying maps with equal multiplier gives the universal left-, right- and two-sided cancellative quotient, and a single prefix label $`L-1`$ or suffix label $`\rho L`$ achieves every equalization.
- **Uniform thresholds (T30 to T32).** For each word length $`\ell`$ there is an explicit degree $`K_\ell`$ ($`1,7,23,63,159,383,\dots`$) beyond which the set of words with integral multiplier is the finite stable set; stable words have bounded content.
- **Stable triples (T33, T34).** Exactly twelve stable triples; the number of those not decomposing through an integral subword is 2, 4, 5 at degrees $`2`$, $`3`$, $`\ge4`$.
- **Lower bounds (T35).** $`T_\ell\ge\ell`$; $`5\le T_3\le23`$ (exact $`T_3`$ open).

## Reproduce

```text
RUN_AXA.bat            (or: python scripts/run_axa5.py  then  python scripts/verify_axa5.py)
```

Generator about 10 seconds; independent verifier about 40 seconds; standard library only. Status: verifier 20/20 PASS.

## Contents

REGISTER.md · CORRECTIONS.md · RELEASE_NOTES.md · SOURCE_PROVENANCE.md · MANIFEST.json · scripts/ · results/

Illustrative examples are methodology, not novelty claims; theorem identifiers are provisional (AXA-O13). The Gaussian and dyadic architectures are not treated here (AXA-O21, AXA-O22, AXA-O27).
