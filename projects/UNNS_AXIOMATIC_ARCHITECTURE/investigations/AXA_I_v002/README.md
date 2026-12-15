# AXA-I v002 — Structural neighbourhood expansion and intrinsic succession

Second release of UNNS_AXIOMATIC_ARCHITECTURE. AXA-I v001 showed that strictly growing outgoing degree sustains a successor carrier, but its hypothesis counts. v002 asks which purely relational mechanism sustains a Peano successor carrier, and whether the relational structure determines the continuation.

Answers:

- **Neighbourhood expansion** (AXA-T12). If a continuation transports outgoing neighbourhoods into the neighbourhood of its image (P), keeps distinct neighbours distinct (I) and leaves at least one new continuation (X), with finite neighbourhoods (F), then $`s(\Gamma^{+}(x))\subsetneq\Gamma^{+}(s(x))`$, the orbit is non-recurrent and is a copy of $`(\mathbb N,S,0)`$. No numerical degree appears in P, I, X.
- **The Substrate realizes it** (AXA-T13, AXA-T14). $`s(x)=4x`$ in quadratic nesting, and $`s_k(x)=2^{k}x`$ in every degree $`k\ge 2`$, satisfy P, I, X, F.
- **Relational compatibility selects the continuation** (AXA-T15). Any $`f`$ with $`E(x,f(x))`$ and $`E(x,y)\Rightarrow E(f(x),f(y))`$ equals $`x\mapsto 4x`$, relative to the inherited coincidence result (AXA-L01).
- **A uniform first-order definition** (AXA-T16): $`v=4x`$ iff $`\Sigma(x,v)`$, using only $`E`$ and equality.
- **Independence** (AXA-C02 to C05). Each of P, I, X, F can be removed separately with a recurrent countermodel.
- **Structural rhythm** (AXA-T08). Degrees along the label-$`1`$ trajectory in degree-$`k`$ nesting have increments $`C`$ or $`2C`$ with minimal period $`k-1`$; $`k`$, $`C`$ and the valuation class modulo $`k-1`$ are recoverable from them, although individual origins are not first-order identifiable for $`k\ge 3`$.
- **Degree ties** (AXA-T09, AXA-T10). Each label exponent $`j`$ gives at most one tie index $`n_j=((j-1)t_j+3)/(2(t_j-1))`$; for $`n\le 50`$ the ties occur only at $`n=3,6,12`$; ties with $`2^{j}+1`$ prime correspond to Fermat primes.
- **Obstruction** (AXA-T11). Strict global degree comparison is not first-order definable, relative to the inherited locality theorem.

Run with Python 3.10+ (standard library only):

    python scripts/run_axa2.py
    python scripts/verify_axa2.py

Or double-click RUN_AXA.bat on Windows.

## Files

- REGISTER.md: AXA-T08 to AXA-T16, AXA-L01, AXA-C02 to AXA-C05, open problems.
- CORRECTIONS.md: refinements to v001. SOURCE_PROVENANCE.md, RELEASE_NOTES.md, MANIFEST.json.
- scripts/axa2_common.py, run_axa2.py, verify_axa2.py.
- results/: rhythm.csv, tie_classification.csv, tie_census.csv, neighbourhood_expansion.csv, inherited_BIA_I_v004_power_history_totals.csv, summary.json, verification.json.
