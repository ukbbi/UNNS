# CURV-I v014 theorem register (continues from T85)

| ID | Statement | Status |
|---|---|---|
| T86 | SSS resonances exist: $`L=32`$ example $`A=(4,4,24)`$, $`B=(16,16,0)`$, $`C=(1,25,6)`$, $`D=(25,1,6)`$; none for $`L<32`$; SSS at $`L=32,41,52,62,63,64`$ ($`L\le 64`$), 96 ordered at $`L=100`$; explicit family $`L=3c^2+\lvert u\rvert^2`$ of distinct points; $`(k,L)\to(tk,tL)`$ re-uses the same four frequencies (correction) | Proved (a), (c); exact enumeration (b), exact recount at $`L=64,100`$ |
| T87 | $`M_L(\delta) \le \min\bigl\{1,\ (512/3)\bigl(\delta+\sqrt{960/L}\bigr)^3\bigr\}`$; $`\mathcal E_L(R) \le (2048/3)\bigl[3\sqrt{\pi/2}\,R^{-3} + (960/L)^{3/2}\bigr]`$ | Proved from T79/T80; MC checks (bound loose) |
| T88 | Non-zero $`\sqrt a+\sqrt b-\sqrt c-\sqrt d`$ ($`a,b,c,d\le L`$) has modulus $`\ge 1/(864\,L^{7/2})`$; non-zero $`\Delta`$ has $`\lvert\Delta\rvert \ge 1/(432\,L^4)`$ | Proved (algebraic integer norm); checked against exact minima |
| T89 | $`A+B=C+D`$ on a sphere with $`\{A,B\}\ne\{C,D\}`$ $`\iff`$ $`A,C,B,D`$ is a non-degenerate inscribed rectangle ($`AB`$, $`CD`$ diameters of one circle) | Proved; 2208 enumerated resonances checked |
| T90 (data) | $`L=40`$: fraction of quadruples with $`0<\lvert\Delta\rvert\le\delta`$ is $`\approx 1.0\,\delta^3`$ for $`\delta\ge 0.05`$, $`\approx \delta^{2.07}`$ for $`0.0015\le\delta\le 0.0125`$; min gaps: coordinate slope $`-3.41`$ (bound $`-3.5`$), vector slope $`-3.8`$ (bound $`-4`$) | Computed, single $`L`$; not a theorem |
| Caveats | No estimate below $`q=4`$; T88 exponent not proved sharp; near-resonances below $`L^{-1/2}`$ not controlled; arXiv:2611.11060 not audited | Stated |

Note: v001–v013 frozen.
