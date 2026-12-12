# BIA-I v007 — Binary ancestry defects and endpoint information laws

Seventh research release of UNNS_BINARY_ARCHITECTURE. v006 described how ancestry
entropy is spread over history depth through a pressure $`\Psi (\theta )`$ and a depth spectrum
$`s(\alpha )`$. v007 explains the spectrum near maximal depth by an arithmetic mechanism:
the ancestry defect.

Answers:

- A history of $`2^{k}`$ of length $`\ell`$ has defect $`r = k - 2\ell`$. Steps other than $`d = 2`$ each
  spend part of this budget, the excess cost $`\varepsilon (d)`$ (BIA-48).
- The cycle $`(4, 4, 3)`$ spends exactly one unit of defect on three steps (BIA-49).
  No history does better: at most $`3r`$ steps differ from $`d = 2`$ (BIA-50).
- Maximal-depth counts are exact: $`A_{2\ell ,\ell} = 1`$ and $`A_{2\ell +1,\ell} = 1 + C(\ell -1, 3)`$. For
  example $`A_{63,31} = 4{,}061`$ (BIA-51).
- Near maximal depth, $`s(1/2 - \eta ) = 6\eta \log_{2} (1/\eta ) + O(\eta )`$, with explicit two-sided
  bounds. Hence $`\Psi (\theta ) = \theta /2 + \Theta (2^{-\theta /6})`$ (BIA-52, BIA-53).
- For each fixed defect $`r, A_{2\ell +r,\ell}`$ is a polynomial in $`\ell`$ of degree $`3r`$, with
  Fuss–Catalan leading coefficient. The polynomials for $`r \le 4`$ are given
  explicitly (BIA-54).
- Every history of x has an index in $`[0, F(x))`$, computable in both directions from
  the ancestry recurrence. A history of $`2^{64}`$ is recorded in 56 bits; observing its
  depth would reveal only 3.08 of those bits (BIA-57).
- Open: the shallow endpoint (BIA-55) and uniqueness of the typical depth (BIA-56).

Run with Python $`3.10+`$ from this folder (standard library; reads the sibling
BIA_I_v001, v004, v005 and v006 folders). The generator takes about 20 seconds and the
verifier about a minute:

    python scripts/run_bia7.py
    python scripts/verify_bia7.py

Or double-click RUN_BIA.bat on Windows.

## Files

- REGISTER.md — BIA-48 to BIA-57 with proofs; open problems.
- CORRECTIONS.md — the logical form of v006 BIA-46; status of v006 BIA-O11.
- scripts/bia7_common.py — excess costs, state steps, fixed-length counting,
  history code, rigorous $`C_{u}`$.
- scripts/run_bia7.py, scripts/verify_bia7.py — generator and checks V1–V10.
- results/max_depth_counts.csv $`(k \le 221)`$, results/fixed_defect_counts.csv
  $`(r \le 4, \ell \le 110)`$, results/fixed_defect_polynomials.csv,
  results/endpoint_spectrum.csv, results/pressure_asymptotics.csv,
  results/history_code_examples.csv, results/summary.json,
  results/verification.json.
- reports/RESULTS.md — tables.
- SOURCE_PROVENANCE.md — inputs and classical references.
- MANIFEST.json — SHA-256 of every file, with the v001 to v006 manifest hashes.
