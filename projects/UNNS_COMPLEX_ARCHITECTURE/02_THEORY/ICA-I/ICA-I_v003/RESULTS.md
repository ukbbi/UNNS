# Results (ICA-I v003)

1. **Uniform arithmetic from the graph alone.** $4x$, $2x$, $-x$, $-2x$, $(1\pm i)x$, $\pm ix$, and the associate relation are first-order definable in the nesting graph $G_2$, and for every fixed $n$ the valuation class $v_{1+i}=n$ is first-order definable (T29–T35). Exact agreement on all 3,148 nonzero Gaussian integers of norm $\le1000$ and on $\pi^na$, $n\le14$.
2. **Dyadic components.** The triangular subgraph splits into isomorphic components, one per odd core up to units, each a four-state-per-level dyadic ladder with an explicit coordinate law (T36, T37). $\mathrm{Aut}(G_\triangle)$ is a wreath product over the components (E02).
3. **Where first-order logic stops.** Divisibility, multiplication, addition, uniform valuation comparison and same-component membership are not first-order definable in $G_2$ (T39–T42, E01), all from one far-tuple locality lemma (T38).
4. **Where it resumes.** Same-component membership is FO+TC, uniform valuation comparison FO+DTC (T43, T44).
5. **Corrections to v002**: K1–K3 (CORRECTIONS.md). The filtered rule of v002 is first ambiguous at $v=5$ (three candidates) and has four candidates from $v\ge6$.

Verification: `outputs/verify_full.json` (full), reference baseline 3,148 states reproduced.
