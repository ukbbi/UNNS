# AXA-I v006 — Axiomatic congruences and structural independence

Authorship: UNNS Research Collective.

v001 to v005 are frozen and unchanged. v005 showed that cancellation is restored exactly by identifying routes with equal multiplier. v006 determines what **commutativity** forces on the same structure, and compares the two.

## Principal results

- **Exact universal commutative quotient (T39).** Over each multiplier $`\rho`$ the classes of $`\mathsf C_k`$ are the connected components of the graph on the finite set of contents with multiplier $`\rho`$, two contents being adjacent when some orderings have the same least admissible source.
- **Strict separation (T40, T41, T43).** At $`k=2`$, contents $`(3,3,8)`$ and $`(1,1,1,2)`$ (multiplier 288) are not identified by commutativity although cancellation identifies them. The pair $`(4,14,15)`$, $`(5,7,24)`$ is separated in the domain spectra for every degree and is a complete fibre for $`k\le20`$. Hence the congruence forced by commutativity is strictly contained in that forced by cancellation, and the universal commutative quotient is not cancellative.
- **Decidability (T42).** Equality in the universal commutative quotient is decidable (finite fibres, explicit bounds).
- **Census.** For $`k=2..6`$ all multipliers up to 40,000 were classified: 442, 121, 68, 55, 43 have disconnected fibres.
- **Provenance correction.** The composition law of v005 T36 is ANS-T47 in other coordinates (CORRECTIONS.md).

## Reproduce

```text
RUN_AXA.bat            (or: python scripts/run_axa6.py  then  python scripts/verify_axa6.py)
```

Generator about 95 seconds; independent verifier about 90 seconds; standard library only. Status: verifier 9/9 PASS.

## Contents

REGISTER.md · CORRECTIONS.md · RELEASE_NOTES.md · SOURCE_PROVENANCE.md · MANIFEST.json · scripts/ · results/

Illustrative examples are methodology, not novelty claims; theorem identifiers are provisional (AXA-O13).
