# AXA-I v002 — Corrections and clarifications to v001

AXA-I v001 is frozen and unchanged. The UNNS Research Collective review of v001 found no theorem-invalidating error and recorded the following localized refinements, which are applied here.

| v001 location | Refinement | Resolution in v002 |
|---|---|---|
| SOURCE_PROVENANCE | The intrinsic definition of the continuation $`s(x)=4x`$ is IAS-I v003 T2 | Cited as IAS-I v003 T2 in SOURCE_PROVENANCE.md of v002 |
| AXA-T02 | If the orbit is to be a graph path, $`E(x,s(x))`$ is required along the whole orbit, not only when $`D(x)\ge 1`$ | Stated in AXA-T12: with $`E(x,s(x))`$ on the orbit the orbit is a directed path. Non-recurrence itself needs no such hypothesis |
| AXA-T05 | Distinctness of elementary labels | Proved in AXA-T14: $`(N+1)^{k}/N^{k-1}`$ is in lowest terms with denominator $`N^{k-1}`$, so distinct labels give distinct multipliers. The multiplier is not monotone in $`N`$ for $`k\ge 3`$ ($`8`$ at $`N=1`$, $`27/4`$ at $`N=2`$ for $`k=3`$) |
| AXA-T06 | Density $`1/\zeta(k-1)`$ of $`(k-1)`$-th-power-free integers | Classical: with $`m=k-1\ge 2`$, the number of $`m`$-th-power-free integers up to $`X`$ is $`\sum_{d\ge 1}\mu(d)\lfloor X/d^{m}\rfloor=X/\zeta(m)+O(X^{1/m})`$ |
| AXA-C01 | The degree ties are sparse in the enumerated range only | Restated: ties are sparse for $`n\le 50`$ (AXA-T09); global sparsity is open (AXA-O08) |
| AXA-T07 | The ratio $`\log_2F(4^{n})/(D-1)`$ equals $`0.5`$ for $`1\le n\le 3`$; it is undefined at $`n=0`$ | Recorded here |
| AXA-O02 | Separate the established obstruction to parameter-free first-order identification of origins from recovery through stronger languages or alternative interpretations | Split in the open-problem table of the v002 register |
| History engine | Restrict `--kmax` to the validated range, or avoid the packed memoization key | v002 uses tuple keys $`(k,a)`$ with no range restriction; values for $`k\le 64`$ agree with the frozen Binary Architecture baseline (results/inherited_BIA_I_v004_power_history_totals.csv) and, for $`k\le 22`$, with an independent predecessor recursion |

Independent predecessor enumeration in v001 extends through $`n=11`$ ($`4^{11}`$), as recorded; the larger history populations (up to $`4^{32}`$) are reproduced by the generator and, in v002, additionally by the frozen baseline for $`k\le 64`$.
