# CURV-I v009 theorem register (continues from T61)

| ID | Statement | Status |
|---|---|---|
| T62 | Labels $`\{1,2,3,8\}`$: $`r_1^4 r_8 = r_2^3 r_3^2 = 2592`$ (5 steps each); $`w`$-coordinates $`(0,0),(1,0),(0,1),(3,2)`$; source $`48^L`$ admits all words | Proved; checked |
| T63 | $`W_L(A,B)`$ = sum over $`j`$ of multinomials; $`(1/L)\log W_L \to`$ max-entropy $`h(z)`$; 87,380 histories, 459 fibres, 0 violations | Proved (Stirling bounds) + exhaustive check |
| T64 | Entropy-Hessian rule gives $`g_z = \mathrm{Cov}^{-1}`$, $`g_\theta = \operatorname{Hess}\log Z`$ = induced Fisher-Rao on surface $`p_1^4 p_8 = p_2^3 p_3^2`$; fibre direction Fisher-orthogonal | Proved; numerics ($`O(1/L)`$) |
| T65 | Step displacement covariance = Cov of fibre-mean composition exactly; $`\to \mathrm{Cov}_{p(\theta)}(w)`$ | Exact identity + convergence |
| T66 | $`K = \dfrac14 - \dfrac{6}{\det g \cdot \sum_i a_i^2/p_i} < \dfrac14`$; $`K=43/300`$ (centre), $`-7199/21904`$, zero curve | Exact symbolic identity; independent Gauss-equation check |
| O | Metric rule not derived from graph; no link to reflection connection; other relations; boundary behaviour ($`K`$ unbounded below numerically) | Open |

Note: v001–v008 frozen.
