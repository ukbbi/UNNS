# CURV-I v006 — Theorem register (continues v005, IDs T38–T42)

Authorship: UNNS Research Collective. Record: `curv_i_v006.tex` / `curv_i_v006.pdf`. Verification: `curv_i_v006_verify.py` → `curv_i_v006_verification.json` (19 checks, 0 failures). v001–v005 unchanged.

| ID | Statement | Status |
|---|---|---|
| CURV-T43 | Gradient laws $`\nabla v_p = 2v_p(N+1)-v_p(N)`$, $`\nabla a_d = G_d - L_d`$; gauge decomposition $`\lambda = d_0[x] + \mu`$, $`\mu(e)=[g]\,(1+[N+1])^2 \in \mathfrak f`$ | PROVED, VERIFIED (24 496 / 5 482 edges) |
| CURV-T44 | Radical Parity: finite $`S \in \mathrm{Hol}`$ (sum of closed-walk supports) $`\iff`$ even count in every radical class; every single closed-walk support satisfies it; single-walk converse if the nesting graph is connected | PROVED (group form); VERIFIED (29 425 squares, 3 771 cycles, 6 000 random supports) |
| CURV-T45 | Prime-power parity: $`\Lambda_p \equiv \operatorname{card}\{p^{2j}\in S\} \pmod 2`$; $`S \in I_{\mathrm{square}} \iff`$ radical parity and $`\Lambda_p=0`$ for all $`p`$ | PROVED, VERIFIED |
| CURV-T46 | Finite observation: Hol projects onto all sign patterns on any finite set of non-unit labels; $`e_1`$ never flipped | PROVED (group form); component-of-1 evidence rank 49/49 (labels $`\le 50`$, $`x\le 150\,000`$) |
| CURV-T47 | Fixed space of Hol is $`\operatorname{span}\{e_1\}`$; if the nesting graph is connected, the only parallel sections are multiples of $`e_1`$ | PROVED (group form); connected case CONDITIONAL on connectivity (open) |
| CURV-T48 | Telescoping $`I_Q(d_Q^0 s,\gamma) = s(x_l) - Q_\gamma\, s(x_0)`$ | PROVED, VERIFIED (3 000 walks) |
| CURV-T49 | Curvature identity $`d_Q^1 d_Q^0 s = Q_{MN}(I-H_\square)\,s = 2\,Q_{MN} K^{*}K\, s`$ on $`E_x`$ | PROVED, VERIFIED (29 425 squares; 386 419 direction checks) |
| CURV-T50 | Connection Laplacian $`\Delta_Q=(d_Q^0)^{*} d_Q^0`$: PSD, kernel = parallel sections, splits into signed Laplacians per direction, kernel dimension = number of balanced directions; holonomy $`-1`$ on an $`n`$-cycle: $`\lambda_{\min} = 2-2\cos(\pi/n)`$ ($`2-\sqrt2`$ for the square at 6) | PROVED, VERIFIED (component of 1, $`x\le 600`$; cycles $`n=3,\dots,12`$) |

Erratum (v005, frozen, not edited): the reference "version 004, Theorem 6.1" for the moment classes in v005 Theorem 3.4 should read Theorem 7.1.

Open: connectivity of the infinite nesting graph; spectrum and gap of $`\Delta_Q`$ on the infinite graph; weighted Laplacians and divergence (FIELD-I resource flow); higher forms; rational labels, degrees $`k\ge 3`$.
