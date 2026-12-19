# CURV-I v001 — Theorem register

Authorship: UNNS Research Collective. Source record: `curv_i_v001.tex` / `curv_i_v001.pdf`.
Verification: `curv_i_v001_verify.py` → `curv_i_v001_verification.json` (35 checks, 0 failures).
Status key: PROVED = explicit proof in the record; VERIFIED = exhaustive/exact finite test of the stated domain, agreeing with the proof.

| ID | Statement | Status |
|---|---|---|
| CURV-T01 | $`r_k(1/N) = N^{k-2}\, r_k(N)`$; equality for all $`N`$ iff $`k = 2`$ | PROVED, VERIFIED ($`k\le 8`$, $`N\le 200`$) |
| CURV-T02 | $`F_k(t) = k\log\bigl(2\cosh(t/2)\bigr) - (k-2)\,t/2`$; symmetric kernel $`\bigl(\sqrt N+1/\sqrt N\bigr)^k`$ | PROVED, VERIFIED |
| CURV-T03 | $`r_2(N)=r_2(M) \iff N=M \text{ or } NM=1`$ (positive rationals) | PROVED, VERIFIED |
| CURV-T04 | $`I\circ T_N\circ I = T_N^{-1}`$ for $`I(x)=1/x`$ | PROVED, VERIFIED |
| CURV-T05 | $`D_Q(x) = (\tau(x^2)+1)/2`$; targets pairwise distinct; squarefree: $`(3^s+1)/2`$ | PROVED, VERIFIED ($`x\le 500`$) |
| CURV-T06 | $`\operatorname{rank}(I - P_{y\to x}P_{x\to y}) = n(x) - n(\gcd(x,y))`$; elementary: $`\tau(x)-\tau(x/N)`$, rational: $`(\tau(x^2)-\tau(q^2))/2`$ | PROVED, VERIFIED (24 496 + 3 785 edges) |
| CURV-T07 | $`\operatorname{rank} P_\gamma = n(g_\gamma)`$, $`g_\gamma`$ = gcd of path states; loops give diagonal idempotents | PROVED, VERIFIED (3 000 random paths) |
| CURV-T08 | $`\operatorname{rank} K_x(N,M) = n(g_{NM})+n(g_{MN}) - 2\,n\bigl(\gcd(g_{NM},g_{MN})\bigr)`$ | PROVED, VERIFIED (29 425 squares) |
| CURV-T09 | $`K_x(N,M)=0 \iff \gcd(N+1,M)=\gcd(M+1,N)=1`$; independent of $`x`$ | PROVED, VERIFIED (0 violations; 17 032 non-flat) |
| CURV-T10 | Rational: $`K=0 \iff \gcd(a+b,cd)=\gcd(c+d,ab)=1`$; reciprocal-exchange invariant | PROVED, VERIFIED (2 760 squares) |
| CURV-T11 | $`\deg_G(x)=\tau(x)+\operatorname{card}\{m\ge 2 : m^2\mid x\}`$; Forman–Ricci $`F\le -1`$ on every edge, equality at $`1\to 4`$ | PROVED, VERIFIED ($`y\le 3000`$) |
| CURV-R01 | Degree-$`k`$ diamond $`2^{k-1}\to 2^{2k-1}`$, $`3^k\to 6^k`$: rank 1 under admissibility ($`N^{k-1}`$ divides the state); rank $`k-1`$ under all-divisor directions | PROVED, VERIFIED ($`k\le 8`$) |

Definitions fixed in the record: direction weight $`w(N)=N`$ (integer), $`w([a/b])=ab`$ (rational); transport keeps a direction iff its weight divides the target state; $`n_{\mathbb Z}(g)=\tau(g)`$, $`n_{\mathbb Q}(g)=(\tau(g^2)+1)/2`$.

Open obligations: invertible extension of the transport (generative holonomy); reconstruction of the transport from $`\{=,E\}`$; behaviour across degrees and scale embeddings; emergent metrics.
