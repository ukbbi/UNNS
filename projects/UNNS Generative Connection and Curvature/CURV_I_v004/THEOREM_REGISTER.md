# CURV-I v004 — Theorem register (continues v003, IDs T21–T28)

Authorship: UNNS Research Collective. Record: `curv_i_v004.tex` / `curv_i_v004.pdf`. Verification: `curv_i_v004_verify.py` → `curv_i_v004_verification.json` (24 checks, 0 failures). v001–v003 unchanged.

| ID | Statement | Status |
|---|---|---|
| CURV-T29 | Divisor basis $`B_x \leftrightarrow`$ monomial $`[x]`$ in $`\mathbb F_2[X_p]`$; edge sign vector $`\lambda(x,y)=[x]+[g]`$ | PROVED, VERIFIED (24 496 edges, $`x\le 3000`$) |
| CURV-T30 | Telescoped closed-walk holonomy $`H_\gamma = \sum_e [g_e]\,(1+[N_e+1])^2`$ | PROVED, VERIFIED (3 771 fundamental cycles) |
| CURV-T31 | Square holonomy $`S_t(N,M)=[t]\Bigl((1+[M])(1+[N+1])^2+(1+[N])(1+[M+1])^2\Bigr)`$ | PROVED, VERIFIED (29 425 pairs, $`x\le 1000`$) |
| CURV-T32 | $`I_{\mathrm{scale}} = u_2^2\,\mathfrak a`$ (scale squares $`N=1`$) | PROVED, VERIFIED (7 069 scale squares) |
| CURV-T33 | $`I_{\mathrm{scale}} \subsetneq I_{\mathrm{square}}`$: $`S_1(2,3)=u_3^3+u_2^5`$ | PROVED, VERIFIED |
| CURV-T34 | $`I_{\mathrm{square}} \subseteq \mathfrak a\mathfrak f \subseteq \mathfrak a^3`$ ($`\mathfrak f=(u_p^2)`$ Frobenius ideal) — sharpening of the bound $`I_{\mathrm{square}} \subseteq \mathfrak a^3`$ | PROVED, VERIFIED |
| CURV-T35 | Every closed-walk holonomy lies in $`\mathfrak f`$; $`H_\gamma \equiv \sum_p \Lambda_p u_p^2 \pmod{\mathfrak a\mathfrak f}`$, $`\Lambda_p=\sum_j v_p(N_j+1) \bmod 2`$ | PROVED, VERIFIED (3 771 cycles) |
| CURV-T36 | Witness $`16\to\cdots\to 6561`$: $`H_\gamma`$ polynomial, support $`\{32,64,216,486,648,1458\}`$, degree-2 part $`u_2^2`$; $`I_{\mathrm{square}} \subsetneq I_{\mathrm{loop}}`$; trivial on $`E_{16}`$ | PROVED, VERIFIED |
| CURV-T37 | $`\Lambda_p`$ are $`\mathbb F_2`$-cocycles on the square-filled complex, nonzero classes (witnesses for $`p\le 41`$), independent for $`p\le 41`$ | PROVED for nonvanishing/cocycle; independence VERIFIED (rank 13, graph $`\le 3\cdot 10^5`$) |

Conjectures (finite evidence only, primes 2, 3, $`m=9`$ truncation): C1 $`I_{\mathrm{square}} = \mathfrak a\mathfrak f`$; C2 $`I_{\mathrm{loop}} = \mathfrak f`$, so $`I_{\mathrm{loop}}/I_{\mathrm{square}} \cong \bigoplus_p \mathbb F_2`$. Open: $`\Lambda_p\ne 0`$ for every prime; rational labels and degree $`k\ge 3`$; full classification of $`I_{\mathrm{loop}}`$.

Scope: quadratic integer-label architecture only.
