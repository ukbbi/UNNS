# CURV-I v013 theorem register (continues from T81)

| ID | Statement | Status |
|---|---|---|
| T82 | $`\lvert E_La(x)-Ef_L(x)\rvert \le \sqrt{30/L}\,\lvert x\rvert\,\lVert a\rVert_\infty`$; $`\lVert E_La-Ef_L\rVert_{L^q(B_R)} \le \sqrt{30}\,\bigl(4\pi/(q+3)\bigr)^{1/q} R^{1+3/q} L^{-1/2}\lVert a\rVert_\infty`$ ($`q\ge 1`$); error $`O(1)`$ once $`L\ge R^{2+6/q}`$ | Proved from T79; coupled Monte Carlo checks (loose) |
| T83 | Two-way transfer: $`\mathrm{CR}_q(C) \Rightarrow \mathrm{UN}_q(C+c_q,\ 2+6/q)`$; $`\mathrm{UN}_q(A,\gamma)`$ for some $`\gamma \Rightarrow \mathrm{CR}_q(A)`$; full sphere from 8 reflected octants | Proved; smoothing error $`\sim L^{-1/2}`$ checked |
| T84 | $`\sqrt a+\sqrt b=\sqrt c+\sqrt d`$ iff $`\{a,b\}=\{c,d\}`$ or all nonzero terms are $`ms^2`$ (one squarefree $`m`$) with $`s_a+s_b=s_c+s_d`$ | Proved (linear independence of square roots); high-precision check $`a,b\le 250`$ |
| T85 | For generated frequencies: types TTS impossible, TTT with $`\Delta=0`$ is trivial; non-trivial exact resonances need $`\ge 2`$ type-S coordinates | Proved; exhaustive exact enumeration $`L\le 24`$: all non-trivial are SST |
| Data | Non-trivial exact resonances (ordered quadruples): $`L=8`$: 24, $`L=16`$: 144, $`L=32`$: 672, $`L=64`$: 2328, $`L=100`$: 5664; ratio to trivial $`6\cdot 10^{-3}`$ to $`1.1\cdot 10^{-4}`$; growth $`\sim L^{1.87}`$ vs $`L^4`$; generic real discretization: none | Computed (hash counts validated vs exact) |
| Caveats | Equivalence T83 uses no arithmetic of the frequencies; Items C (near-resonance bounds) and E (any $`q<4`$ estimate) not reached; literature table from Tao page and Wang-Wu arXiv:2411.08871; preprint claims of the sharp extension estimate are not examined | Stated |

Note: v001–v012 frozen.
