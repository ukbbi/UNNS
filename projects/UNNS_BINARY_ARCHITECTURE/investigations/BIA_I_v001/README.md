# BIA-I v001 — Binary nesting laws and the 2-adic completion of the nesting relation

First research release of UNNS_BINARY_ARCHITECTURE. It asks what the nesting
relation of the UNNS Substrate looks like when integers are read as binary words,
and what happens to it under binary (2-adic) completion.

Run with Python $`3.10+`$ (standard library only), from this folder:

    python scripts/run_bia.py
    python scripts/verify_bia.py

Or double-click RUN_BIA.bat on Windows. The verifier prints one PASS/FAIL line per
check and writes results/verification.json. Read REGISTER.md for the theorems and
reports/RESULTS.md for the tables.

## Fixed scope

- Unchanged nesting map $`T_{N}(s) = s(N+1)^{2}/N, N \mid s, s`$ and $`N`$ positive integers;
  edge relation $`E = \{(mN, m(N+1)^{2})\}`$.
- Binary laws (BIA-01 to BIA-03) are proved for all edges and checked on every
  edge with target $`\le 2^{20}`$.
- The binary completion is the closure of $`E`$ in $`\mathbb{Z}_{2} \times \mathbb{Z}_{2}`$ (BIA-04 to BIA-08).
  Its finite projections $`\bmod 2^{r}`$ are enumerated exhaustively for $`r \le 12`$.
- History counts follow the SIB-I convention: a history is a source together with
  a nonempty ordered label word.

## Files

- scripts/bia_common.py — exact helpers: valuations, $`\Phi`$, closure criterion,
  factorisation.
- scripts/run_bia.py — generates every table in results/.
- scripts/verify_bia.py — independent re-derivations (V1–V8).
- results/edge_valuation_histogram.csv — change in trailing zeros by label parity,
  all edges $`\le 2^{20}`$.
- results/power_fibres_binary.csv — binary words of every predecessor of $`2^{k}`$,
  $`k \le 64`$.
- results/power_history_totals.csv — exact $`H(2^{k}), k \le 48`$.
- results/reverse_separation.csv — squarefree integers of high popcount below $`2^{n}`$.
- results/residue_image_counts.csv — $`\vert \Phi ((Z/2^{r})^{2}) \vert , r \le 12`$.
- results/criterion_density_on_integer_representatives.csv — closure criterion on
  $`[0, 2^{r})^{2}`$.
- results/summary.json, results/verification.json.
- MANIFEST.json — SHA-256 of every file.
