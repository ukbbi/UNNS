# AXA-I v003 — Structural nature of the elementary algebraic axioms

Authorship: UNNS Research Collective.

Release of UNNS_AXIOMATIC_ARCHITECTURE that returns to the programme's governing question: are mathematical axioms fundamental assumptions, or necessary structural invariants of nesting, generation and recurrence? The test case is the cluster Identity, Associativity, Commutativity, Cancellation in quadratic nesting $`x\perp N=x(N+1)^2/N`$.

v001 and v002 are frozen and unchanged. The generalized successor reconstruction and the compatibility pruning of those releases are treated here as supporting investigations (successor axioms appear only as the control table AXA-T24).

## Principal results

- **Identity (T17).** $`r_N\ge4`$: no elementary step is an identity, $`\mathcal G_2`$ is acyclic; the empty route is the only identity.
- **Associativity (T18).** Holds for routes, multipliers and the action; fails for $`\perp`$ as a binary operation, with exact ratio $`[(N+1)(M+1)^2/(N(M+1)^2+M)]^2>1`$.
- **Commutativity (T19, T20).** Four levels: numerical (always), admissibility (iff $`v_p(N)+v_p(M)\le v_p(x)`$ for all $`p`$), generative (commuting squares), dynamical (finite/infinite dichotomy symmetric, round counts not). Number of commuting label pairs at $`x`$: $`\prod_p\binom{e_p+2}{2}`$.
- **Iteration (T21, T22).** Exact number of complete rounds of $`(N,M)`$; infinite iff $`r_Nr_M\in\mathbb Z`$; such pairs form exactly four Vieta chains from $`(1,1),(1,2),(2,3),(4,5)`$.
- **Cancellation (T23).** Holds for single steps and for multipliers; fails as determination of the route by its content: $`r_4r_{450}=r_{32}r_{81}`$, $`r_1r_{63}=r_3r_3r_7`$.
- **Successor axioms (T24).** On $`\mathbb Z_{>0}`$ the successor $`4x`$ gives a disjoint union of copies of $`\mathbb N`$ (density $`3/4`$ of origins); A3 holds only on the generated carrier.
- Atlas $`\mathfrak A_0`$ of validity domains and the representation-versus-Substrate reading are in REGISTER.md.

## Reproduce

```text
RUN_AXA.bat            (or: python scripts/run_axa3.py  then  python scripts/verify_axa3.py)
```

Generator about 20 seconds; independent verifier about 30 seconds; standard library only. Status: verifier 18/18 PASS.

## Contents

REGISTER.md · RELEASE_NOTES.md · SOURCE_PROVENANCE.md · MANIFEST.json · scripts/ · results/

Illustrative examples are methodology, not novelty claims; a source-level comparison is pending (AXA-O13).
