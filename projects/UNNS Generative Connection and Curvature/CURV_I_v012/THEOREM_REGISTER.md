# CURV-I v012 theorem register (continues from T75 / v011 lemma)

| ID | Statement | Status |
|---|---|---|
| T76 | Elementary integer parallelograms $`r_{32}r_{81}=r_4r_{450}`$, $`r_{27}r_{176}=r_4r_{825}`$, $`r_{98}r_{162}=r_7r_{1792}`$ (third found by search); relation $`(-1,-1,1,1)`$, $`K=0`$ | Proved (exact arithmetic, T68); Christoffel $`\lvert K\rvert < 10^{-40}`$ |
| T76b | Search over all labels $`N\le 2600`$: exactly 3 parallelograms, 0 collinear triples $`r_c^2=r_ar_b`$; $`N\le 1000`$: no $`r_ar_br_c=r_d^3`$ | Bounded search, recorded; collinear and $`K>1/4`$ elementary classes remain open |
| T77 | Four-label parallelogram sector: endpoint multiplicity $`\binom{L}{u}\binom{L}{v}`$; product of two Bernoulli laws; isometric to open square $`(0,\pi)^2`$, completion closed square, area $`\pi^2`$ | Proved; all words $`L\le 6`$ for the 3 sets |
| T78 | $`r_{1/M}=r_M`$ and same admissibility (same move); labels $`a/b`$ with $`a,b>1`$ are genuinely new moves (erratum to v011 scope remark; v011 unchanged) | Proved |
| T79 | $`\mathbb E\bigl[\lvert\Phi(P)-\xi_k\rvert^2 \,\big\vert\, K=k\bigr] \le 30/L \le 32/L`$ for every $`k`$ (via $`(\sqrt a-\sqrt b)^2 \le (a-b)^2/b`$); the $`\lvert a-b\rvert`$ route gives only $`L^{-1/2}`$ | Proved; exact Beta moments $`L\le 400`$ and chain checks |
| T80 | Gaussian fourth-moment identity (exact) and energy bound $`\mathcal E_L(R) \le 2\sqrt e\; 8\pi^{3/2}\,(64/\pi)\,R^{-3}`$ for $`L\ge 1024R^2`$ | Proved; identity checked by quadrature; Monte Carlo transfer check |
| T81 | $`\lVert E_L a\rVert_{L^4(B_R)} \le C\lVert a\rVert_\infty`$, $`C^4 = 2e\,(2\pi)^3\, 2^{3/2}\, 64/\pi`$ ($`C\approx 16.7`$), $`L\ge 1024R^2`$; $`q\ge 4`$ by interpolation | Proved (Tomas-Stein argument + discretization transfer) |
| Caveats | Weights $`\omega_L`$ are the Jeffreys Dirichlet-multinomial law, NOT the nesting-word count (the word measure violates the estimate); $`L\ge 1024R^2`$ sufficient only; $`3<q<4`$ open (continuum Stein problem); exploratory probe beyond range not claimed | Stated |

Note: v001–v011 frozen.
