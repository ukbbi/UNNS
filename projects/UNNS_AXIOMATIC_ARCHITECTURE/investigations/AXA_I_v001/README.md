# AXA-I v001 — Minimal relational foundations

First release of UNNS_AXIOMATIC_ARCHITECTURE. The question: under what conditions do axiomatic properties of arithmetic become necessary consequences of the intrinsic organization of a nesting architecture?

The primitive object is a directed graph $`\mathcal G=(V,E)`$ in the language $`\{=,E\}`$. The release identifies a structural mechanism, strict growth of outgoing degree along a continuation, from which successor injectivity and non-return to the origin follow, and measures how much of the arithmetic of the Substrate this mechanism carries.

Answers:

- **Non-recurrence from degree growth** (AXA-T02). Strictly increasing outgoing degree along an orbit forces the orbit to be a copy of $`(\mathbb N,S,0)`$. The condition is sufficient, not necessary.
- **Exact growth law** (AXA-T03). In quadratic nesting $`D(x)=\tau(x)`$ and $`D(4x)-D(x)=2\tau(m)`$ where $`m`$ is the odd part of $`x`$.
- **Connectivity carries arithmetic identity** (AXA-T04). On $`\{4^{n}\}`$, $`D(4^{n})=2n+1`$, so $`n=(D-1)/2`$ and $`D(S(x))=D(x)+2`$.
- **Connectivity does not select the successor** (AXA-C01). $`64`$ has the continuations $`256`$ and $`1156`$, both of degree $`9`$.
- **Degree growth survives in every degree $`k\ge 2`$, origin accessibility does not** (AXA-T05, AXA-T06).
- **Three coordinates of one progression** (AXA-T07): arithmetic $`n`$, connectivity $`2n+1`$, generative information $`2n\log_2\lambda+o(n)`$ on average.

Run with Python 3.10+ (standard library only):

    python scripts/run_axa1.py
    python scripts/verify_axa1.py

Or double-click RUN_AXA.bat on Windows.

## Files

- REGISTER.md: AXA-T01 to AXA-T07, AXA-C01, controls, open problems.
- SOURCE_PROVENANCE.md, RELEASE_NOTES.md, MANIFEST.json.
- scripts/axa1_common.py, run_axa1.py, verify_axa1.py.
- results/: degree_growth_by_k.csv, degree_ties.csv, carrier_populations.csv, information_increments.csv, unary_outdegree_states.csv, summary.json, verification.json.
