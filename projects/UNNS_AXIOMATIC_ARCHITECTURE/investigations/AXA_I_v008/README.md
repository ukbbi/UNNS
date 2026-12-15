# AXA-I v008 — Axiomatic necessity and recurrence formation

Authorship: UNNS Research Collective.

v001 to v007 are frozen and unchanged. v008 asks what the axioms *force* on the binary nesting operation: what remains when only the presentation is imposed (the monoid $`U_k`$), what cancellation adds (the torsion group of v007), and whether the mechanism survives in the Gaussian architecture.

## Principal results

- **Universal monoid $`U_k`$ (T50 to T55).** A word is a singleton class iff all letters are $`k`$-th-power-free and no adjacent pair contracts. $`U_k`$ contains free submonoids of countably infinite rank, is non-commutative and not left cancellative for every $`k\ge2`$, has no zero, and sits strictly above $`U_k^{\mathrm{ab}}`$ and $`G_k`$. The routes $`(e_pe_q)^m`$ never recur in $`U_k`$; recurrence is created by cancellation.
- **Corrections and refinements (T53, T56).** Left cancellation suffices in v007's T46. The v007 two-sorted theorem is replaced by one with universal objects $`\mathbb Q^\times_{>0}`$, $`\mathbb Z\oplus\mathbb Q^\times_{>0}`$ and $`\mathbb Z*\mathbb Q^\times_{>0}`$. Every multiplier fibre in every degree is a finite union of product fibres; T44 rigidity holds for $`1<Q_0\le2`$.
- **Gaussian comparison (T57 to T59).** Architecture D is connected; its universal cancellative representation is $`K^\times/(K^\times)^k`$, $`K=\mathbb Q(i)`$, with unit sector $`\mathbb Z/\gcd(4,k)`$; the integer sector embeds iff $`8\nmid k`$.
- **Open:** right cancellation (O35), the dyadic architecture (O36), the Gaussian analogue of $`U_k`$ (O37).

## Reproduce

```text
RUN_AXA.bat            (or: python scripts/run_axa8.py  then  python scripts/verify_axa8.py)
```

Generator about 25 seconds; independent verifier about 45 seconds; standard library only. Status: verifier 17/17 PASS.

## Contents

REGISTER.md · CORRECTIONS.md · RELEASE_NOTES.md · SOURCE_PROVENANCE.md · MANIFEST.json · scripts/ · results/

Illustrative examples are methodology, not novelty claims; theorem identifiers are provisional (AXA-O13).
