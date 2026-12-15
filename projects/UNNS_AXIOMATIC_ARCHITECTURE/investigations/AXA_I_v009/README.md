# AXA-I v009 — Universal representation under arithmetic completion

Authorship: UNNS Research Collective.

v001 to v008 are frozen and unchanged. v009 asks whether the mechanism of v007 and v008 (cancellation forces power-class torsion) survives completion of the state space, and corrects one sentence of v008.

## Principal results

- **Dyadic connectivity (T61, T62).** The nonzero 2-adic architecture is weakly connected for every $`k\ge2`$: by a congruence argument ($`[u]^{2k-1}=1`$ for every unit) and, independently, by Hensel-constructed labels (multiplier surjectivity). The quadratic case is BIA-14.
- **Universal dyadic representation (T63, T64).** Every left-cancellative representation factors through $`\mathbb Q_2^\times/(\mathbb Q_2^\times)^k\cong\mathbb Z/k\oplus\mathbb Z/\gcd(2,k)\oplus\mathbb Z/2^{v_2(k)}`$, a **finite** group, with no continuity assumption.
- **Integer sector (T65).** $`G_k\to G_k^{(2)}`$ is onto and never injective; explicit kernel criterion; for odd $`k`$ only the valuation survives.
- **Collapse at zero (T66).** With the zero state and singular labels admitted, every left-cancellative representation is trivial.
- **Correction (T60).** $`G_k\cong G_k^{\mathrm G}`$ iff $`8\nmid k`$.
- **Open:** right cancellation (O35), Gaussian $`U_k`$ (O37), the general principle (O38), other completions (O39), the associative and partial-action structure of the dyadic and completed architectures (O40).

## Reproduce

```text
RUN_AXA.bat            (or: python scripts/run_axa9.py  then  python scripts/verify_axa9.py)
```

Generator about 2 seconds; independent verifier about 2 seconds; standard library only. Status: verifier 12/12 PASS.

## Contents

REGISTER.md · CORRECTIONS.md · RELEASE_NOTES.md · SOURCE_PROVENANCE.md · MANIFEST.json · scripts/ · results/

Illustrative examples are methodology, not novelty claims; theorem identifiers are provisional (AXA-O13).
