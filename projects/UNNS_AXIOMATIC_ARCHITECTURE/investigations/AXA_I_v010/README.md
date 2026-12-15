# AXA-I v010 — General representation theory of binary nesting

Authorship: UNNS Research Collective.

v001 to v009 are frozen and unchanged. v010 isolates the mechanism behind the architecture-specific universal representations of v007 to v009 and extends it to every characteristic-zero local domain.

## Principal results

- **General theorem (T67).** The universal left-cancellative representation of binary nesting over a domain $`R`$ is the image of $`R\setminus\{0\}`$ in $`F^\times/J_R^k`$, $`J_R=\langle(N+1)/N\rangle`$; it is a group when $`F^\times/J_R`$ is torsion; the standard power-class group arises iff $`J_R^k=(F^\times)^k`$.
- **Exponent $`2k`$ (T68).** Signed integers: universal group $`\mathbb Z/2\oplus G_k`$; connected, associative and cancellative, but not of exponent $`k`$ when $`k`$ is odd.
- **Local universality (T69 to T71).** Every characteristic-zero local domain: connected, $`J_R=F^\times`$, universal group $`F^\times/(F^\times)^k`$. Local fields: exact group $`\mathbb Z/k\oplus\mathbb Z/\gcd(k,m)\oplus(\mathbb Z/p^a)^d`$ of order $`k\gcd(k,m)p^{ad}`$. Complete discrete valuation rings: any two nonzero states are joined by two steps (T70).
- **Visibility (T72).** $`\mathbb Q_2(i)`$ versus $`\mathbb Q_2(\sqrt2)`$: universal groups differ exactly when $`4\mid k`$.
- **Collapse (T73).** Full labelled relation of any commutative ring: universal associative monoid $`\{1,e\}`$; trivial under either cancellation law.
- **Corrections to the reviews:** the image monoid is a group only under a torsion hypothesis (T67); the signed-integer countermodel holds for odd $`k`$ only (T68).
- **Open:** O35, O37, O40 (partial-action monoids), O41 (group property, domains with $`J_R=F^\times`$), O42 (disconnected architectures), O43 (positive characteristic), O44 (global rings).

## Reproduce

```text
RUN_AXA.bat            (or: python scripts/run_axa10.py  then  python scripts/verify_axa10.py)
```

Generator about 6 seconds; independent verifier about 6 seconds; standard library only. Status: verifier 14/14 PASS.

## Contents

REGISTER.md · CORRECTIONS.md · RELEASE_NOTES.md · SOURCE_PROVENANCE.md · MANIFEST.json · scripts/ · results/

Illustrative examples are methodology, not novelty claims; theorem identifiers are provisional (AXA-O13).
