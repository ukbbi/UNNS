# AXA-I v004 — Comparative axiomatic regimes of positive-integer nesting

Authorship: UNNS Research Collective.

v001 to v003 are frozen and unchanged. v004 asks how the realizations of the elementary algebraic axioms (routes, multipliers, partial actions, binary operation; v003) change with the nesting degree $`k\ge2`$, and records refinements of v003 in CORRECTIONS.md.

## Principal results

- **Persistent two-label generation changes regime (T26).** The pairs $`(N,M)`$ with $`r^{(k)}_Nr^{(k)}_M\in\mathbb Z`$ form four infinite Vieta chains for $`k=2`$, exactly five pairs $`(1,1),(1,2),(2,3),(3,8),(8,27)`$ for $`k=3`$, exactly three $`(1,1),(1,2),(2,3)`$ for every $`k\ge4`$.
- **Conserved quantity (T25).** Integral pairs are the integer solutions of $`N^2+M^2+2N+2M+1=K\,NM`$; $`K\in\{3,4,6,7\}`$ is invariant along the four chains, the recurrence is linear, and the growth ratios are $`(K+\sqrt{K^2-4})/2`$.
- **Threshold law (T29).** The set of degrees $`k`$ at which a word has integral multiplier is an initial segment with an explicit valuation formula; words with $`\prod(1+1/N_i)\in\mathbb Z`$ are integral at every degree.
- **Arbitrary-word iteration law (T28).** Domain invariant $`D_w`$ and exact number of complete rounds for every word and degree; order dependence of admissibility explained.
- **Elementary laws for every $`k`$ (T27).** Exact associator ratio $`[(N+1)(M+1)^k/(N(M+1)^k+M^{k-1})]^k`$, commutation criterion $`(k-1)(a+b)\le e`$ and count $`\prod\binom{q_p+2}2`$, cancellation and strict growth; generalized atlas $`\mathfrak A_1`$.

## Reproduce

```text
RUN_AXA.bat            (or: python scripts/run_axa4.py  then  python scripts/verify_axa4.py)
```

Generator about 30 seconds; independent verifier about 15 seconds; standard library only. Status: verifier 27/27 PASS.

## Contents

REGISTER.md · CORRECTIONS.md · RELEASE_NOTES.md · SOURCE_PROVENANCE.md · MANIFEST.json · scripts/ · results/

Illustrative examples are methodology, not novelty claims; theorem identifiers are provisional (AXA-O13). The Gaussian and dyadic architectures are not treated here (AXA-O21, AXA-O22).
