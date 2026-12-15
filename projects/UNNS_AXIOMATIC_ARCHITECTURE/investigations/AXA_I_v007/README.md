# AXA-I v007 — Axiomatic compatibility and emergent recurrence

Authorship: UNNS Research Collective.

v001 to v006 are frozen and unchanged. v007 resolves the remaining degree-by-degree gap of v006 and turns from the monoid of routes to the **binary nesting operation itself**.

## Principal results

- **Separation in every degree (T44, T45).** For $`k>h(A_0)`$ and $`1<Q_0<2`$ the multiplier fibre of a content is its product fibre ($`\prod N`$, $`\prod(N+1)`$ fixed). For $`(4,14,15)`$ and $`(5,7,24)`$ a finite certificate (94 multiplicative partitions) shows that the complete fibre is exactly these two contents for **every** $`k\ge2`$. With the disjoint domain spectra of v006 T43 this gives $`\ker\alpha_k\subsetneq\ker\pi_k`$ for all $`k\ge2`$: AXA-O28 is resolved.
- **Universal cancellative representation of the binary operation (T46).** A map $`f`$ from the positive integers into a cancellative monoid with $`f(x\perp_kN)=f(x)f(N)`$ is forced to be multiplicative, commutative and of exponent $`k`$; it factors uniquely through the prime-valuation map $`\eta_k:x\mapsto(v_p(x)\bmod k)_p\in\bigoplus_p\mathbb Z/k\mathbb Z`$.
- **Emergent recurrence (T47).** In the quotient forced by the axioms every label has order dividing $`k`$: the route $`N^k`$ returns the structural class but never the state.
- **Torsion-free obstruction (T48)** and **two-sorted contrast (T49):** with independent label and state maps the universal group is $`\mathbb Q^\times_{>0}`$ (torsion-free); torsion arises from identifying labels with states.
- **Corrections** to v006 wording are in CORRECTIONS.md.

## Reproduce

```text
RUN_AXA.bat            (or: python scripts/run_axa7.py  then  python scripts/verify_axa7.py)
```

Generator about 20 seconds; independent verifier about 15 seconds; standard library only. Status: verifier 12/12 PASS.

## Contents

REGISTER.md · CORRECTIONS.md · RELEASE_NOTES.md · SOURCE_PROVENANCE.md · MANIFEST.json · scripts/ · results/

Illustrative examples are methodology, not novelty claims; theorem identifiers are provisional (AXA-O13).
