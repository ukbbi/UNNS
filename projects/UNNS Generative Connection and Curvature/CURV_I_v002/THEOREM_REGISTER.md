# CURV-I v002 — Theorem register (continues v001, IDs T01–T11, R01)

Authorship: UNNS Research Collective. Record: `curv_i_v002.tex` / `curv_i_v002.pdf`. Verification: `curv_i_v002_verify.py` → `curv_i_v002_verification.json` (20 checks, 0 failures). v001 unchanged.

| ID | Statement | Status |
|---|---|---|
| CURV-T12 | Loop operators at $`x`$ are exactly $`\{\Pi_g : g \mid x\}`$, pairwise distinct, $`\tau(x)`$ of them; same in rational architecture | PROVED, VERIFIED |
| CURV-T13 | $`\Pi_g \Pi_h = \Pi_{\gcd(g,h)}`$; loop algebra $`\cong (\mathrm{Div}(x), \gcd)`$; $`\Pi_1`$ has rank 1 | PROVED, VERIFIED |
| CURV-T14 | Elementary edge reversible $`\iff N=1`$; reversible subgraph = rays $`m\cdot 4^j`$, $`4\nmid m`$; loop operator $`=I`$ iff $`x`$ divides every visited state | PROVED, VERIFIED ($`x\le 3000`$) |
| CURV-T15 | Loop operator of a square $`=\Pi_G`$, $`G`$ = gcd of its four states = meet of the two route operators; $`v_p(G)=v_p(x)+\min(0,u,v,u+v)`$; $`G<x`$ if $`N\ne M`$ | PROVED, VERIFIED (17 626 squares) |
| CURV-T16 | Square-realizable loop operators at $`x`$ = $`\{\Pi_g : g \mid x,\ g<x\}`$; explicit square $`x,\ 4x,\ g(N+1)^2,\ 4g(N+1)^2`$, flat iff $`N=x/g`$ odd; identity never realized by a non-degenerate square | PROVED, VERIFIED |
| CURV-T17 | Flatness, loop reversibility and Forman–Ricci curvature are independent ($`3\to 12`$, $`16\to 64`$ flat with loop $`\Pi_1`$) | PROVED, VERIFIED |
| CURV-T18 | No reversal-consistent invertible extension is endpoint-faithful | PROVED, VERIFIED (9 714 edges) |
| CURV-T19 | A stepwise-faithful invertible extension exists (flat, $`V=\operatorname{span}\{e_d\}`$); $`P_\gamma`$ = product of observation projections | PROVED, VERIFIED (3 000 paths) |
| CURV-T20 | Every invertible extension has infinite-dimensional fibres ($`\tau(4^j x)`$ unbounded on each component) | PROVED, VERIFIED ($`\tau(4^j)=2j+1`$) |

Open: canonical non-flat extension; transport along the 4-rays and 4-adic structure; behaviour across degrees and scale embeddings.
