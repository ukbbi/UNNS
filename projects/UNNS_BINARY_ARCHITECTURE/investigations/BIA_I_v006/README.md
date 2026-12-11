# BIA-I v006 — Binary ancestry pressure and the generative information spectrum

Sixth research release of UNNS_BINARY_ARCHITECTURE. v005 proved that the ancestry
entropy rate h_BIA = log2 λ of the powers of two exists, with
1.0772 ≤ h_BIA ≤ 1.547. v006 asks how that entropy is distributed over history
depth.

Answers:

- Weighting histories of length ℓ by 2^{θℓ} gives a pressure
  Ψ(θ) = lim (1/k) log2 Z_k(θ). It exists for every θ, is convex, and equals h_BIA
  at θ = 0 (BIA-39 to BIA-41). Rigorous envelopes are tabulated on θ ∈ [−4, 4].
- At every weighting the depth L_k/k concentrates exponentially on the
  subdifferential of Ψ (BIA-42).
- For uniformly chosen histories, depths below 0.0103k or above 0.4336k have
  exponentially vanishing probability (BIA-43). This sharpens the interval
  (0.01, 0.45) proposed in the review.
- Each rational depth α has its own entropy rate s(α) (BIA-44). Ψ and s are Legendre
  transforms of each other, and h_BIA = sup_α s(α) (BIA-45).
- Shannon's chain rule splits log2 F(2^k) into first-step entropy and expected
  deeper entropy. At k = 64 the first step carries only 2.24 of the 55.10 bits
  (BIA-41 c).
- Open: whether the maximal-entropy depth is unique (BIA-46), and whether it equals
  1/3 with Gaussian fluctuations (BIA-47).

Run with Python 3.10+ from this folder (standard library; reads the sibling
BIA_I_v004 and BIA_I_v005 folders). Each script takes about a minute:

    python scripts/run_bia6.py
    python scripts/verify_bia6.py

Or double-click RUN_BIA.bat on Windows. No compiler or large memory is needed.

## Files

- REGISTER.md — BIA-39 to BIA-47 with proofs; open problems.
- CORRECTIONS.md — clarification on the v005 C3 description; refinements of the
  review's statements.
- scripts/bia6_common.py — weighted layers, rigorous σ bounds, spectrum envelope.
- scripts/run_bia6.py, scripts/verify_bia6.py — generator and checks V1–V9.
- results/pressure.csv, results/spectrum_bounds.csv,
  results/entropy_decomposition.csv, results/summary.json,
  results/verification.json.
- reports/RESULTS.md — tables.
- SOURCE_PROVENANCE.md — inputs and classical references.
- MANIFEST.json — SHA-256 of every file, with the v001 to v005 manifest hashes.
