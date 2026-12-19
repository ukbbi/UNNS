# CURV-I v003 — Theorem register (continues v002, IDs T12–T20)

Authorship: UNNS Research Collective. Record: `curv_i_v003.tex` / `curv_i_v003.pdf`. Verification: `curv_i_v003_verify.py` → `curv_i_v003_verification.json` (20 checks, 0 failures). v001 and v002 unchanged.

| ID | Statement | Status |
|---|---|---|
| CURV-T21 | Generative reflection connection $`Q=I-2R`$: unitary involution, reversal-consistent, stepwise faithful in both directions | PROVED, VERIFIED ($`k=2,3,4`$; $`x\le 900`$) |
| CURV-T22 | Holonomy of any closed walk is diagonal: $`H e_N = (-1)^{a_N} e_N`$, $`a_N`$ = traversals of edges losing $`N`$; persistent core fixed | PROVED, VERIFIED (2 × 2 500 walks) |
| CURV-T23 | Square identity $`\left. H_\square \right\rvert_{E_x} = I - 2K^{*}K`$; $`\operatorname{rank}(I-H)=\operatorname{rank}K`$ | PROVED, VERIFIED (20 343 squares, $`k=2,\dots,8`$, $`x\le 600`$; 9 740 nontrivial) |
| CURV-T24 | Every stepwise-faithful unitary connection fixes the persistent core pointwise; lost directions go to unit vectors $`\perp E_y`$ | PROVED, VERIFIED |
| CURV-T25 | Sign freedom on concealed directions; all 8 patterns on $`(e_2,e_3,e_6)`$ at the square on 6; flat and reflection are members | PROVED, VERIFIED |
| CURV-T26 | Degree-$`k`$ loop algebra $`\cong (\mathrm{Div}(A_k(x)), \gcd)`$, $`A_k(x)=\prod_p p^{\lfloor v_p/(k-1)\rfloor}`$; $`\lvert L_k(x)\rvert=\prod_p \bigl(1+\lfloor v_p/(k-1)\rfloor\bigr)`$; proper divisors realized by non-degenerate squares | PROVED, VERIFIED ($`k=2,\dots,5`$) |
| CURV-T27 | Reversible edges $`\iff N=1`$ in every degree; rays $`m\cdot 2^{kj}`$, $`2^k\nmid m`$ | PROVED, VERIFIED |
| CURV-T28 | $`k=2`$ ray: $`L_2(m4^j) \cong \{0,\dots,2j+s\}\times \mathrm{Div}(u)`$, componentwise meet, size $`(2j+s+1)\,\tau(u)`$ | PROVED, VERIFIED |
| CURV-T17′ | Restates CURV-T17: flatness and loop reversibility are non-equivalent; realized combinations among non-degenerate squares are (flat, irreversible) and (non-flat, irreversible) only; Forman bound does not separate them | PROVED, VERIFIED ($`x\le 500`$) |

Scope note: T21–T23 are proved for any direction assignment with admissible/not-admissible membership (all degrees, rational architecture); finite verification covers integer labels, degrees 2–8.

Open: classification of all stepwise-faithful unitary connections up to gauge (including non-diagonal); cohomological interpretation of the sign cochains; higher cells; reconstruction from $`\{=,E\}`$; emergent metric.
