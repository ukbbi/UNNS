# BIA-I v006 — Binary ancestry pressure and the generative information spectrum

Sixth research release of UNNS_BINARY_ARCHITECTURE. v005 proved that the ancestry
entropy rate $`h_{\mathrm{BIA}} = \log_{2} \lambda`$ of the powers of two exists, with
$`1.0772 \le h_{\mathrm{BIA}} \le 1.547`$. v006 asks how that entropy is distributed over history
depth.

Answers:

- Weighting histories of length $`\ell`$ by $`2^{\theta \ell}`$ gives a pressure
  $`\Psi (\theta ) = \lim (1/k) \log_{2} Z_{k}(\theta )`$. It exists for every $`\theta`$, is convex, and equals $`h_{\mathrm{BIA}}`$
  at $`\theta = 0`$ (BIA-39 to BIA-41). Rigorous envelopes are tabulated on $`\theta \in [-4, 4]`$.
- At every weighting the depth $`L_{k}/k`$ concentrates exponentially on the
  subdifferential of $`\Psi`$ (BIA-42).
- For uniformly chosen histories, depths below 0.0103k or above 0.4336k have
  exponentially vanishing probability (BIA-43). This sharpens the interval
  $`(0.01, 0.45)`$ proposed in the review.
- Each rational depth $`\alpha`$ has its own entropy rate $`s(\alpha )`$ (BIA-44). $`\Psi`$ and $`s`$ are Legendre
  transforms of each other, and $`h_{\mathrm{BIA}} = \sup_{\alpha} s(\alpha )`$ (BIA-45).
- Shannon's chain rule splits $`\log_{2} F(2^{k})`$ into first-step entropy and expected
  deeper entropy. At $`k = 64`$ the first step carries only 2.24 of the 55.10 bits
  (BIA-41 c).
- Open: whether the maximal-entropy depth is unique (BIA-46), and whether it equals
  1/3 with Gaussian fluctuations (BIA-47).

Run with Python $`3.10+`$ from this folder (standard library; reads the sibling
BIA_I_v004 and BIA_I_v005 folders). Each script takes about a minute:

    python scripts/run_bia6.py
    python scripts/verify_bia6.py

Or double-click RUN_BIA.bat on Windows. No compiler or large memory is needed.

## Files

- REGISTER.md — BIA-39 to BIA-47 with proofs; open problems.
- CORRECTIONS.md — clarification on the v005 C3 description; refinements of the
  review's statements.
- scripts/bia6_common.py — weighted layers, rigorous $`\sigma`$ bounds, spectrum envelope.
- scripts/run_bia6.py, scripts/verify_bia6.py — generator and checks V1–V9.
- results/pressure.csv, results/spectrum_bounds.csv,
  results/entropy_decomposition.csv, results/summary.json,
  results/verification.json.
- reports/RESULTS.md — tables.
- SOURCE_PROVENANCE.md — inputs and classical references.
- MANIFEST.json — SHA-256 of every file, with the v001 to v005 manifest hashes.
