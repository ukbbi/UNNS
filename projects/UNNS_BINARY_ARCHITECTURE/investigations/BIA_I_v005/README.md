# BIA-I v005 — Binary ancestry entropy and the existence of generative growth rates

Fifth research release of UNNS_BINARY_ARCHITECTURE. v004 showed that the number
$`H(2^{k})`$ of backward nesting histories of $`2^{k}`$ grows faster than $`2^{k}`$, at a rate
between 2.08 and 2.9221, and left open whether a growth rate exists at all
(BIA-O8). v005 proves that it does.

Answers:

- Histories can be scaled and concatenated: $`A_{xy,\ell +r} \ge A_{x,\ell}\cdot A_{y,r}`$ for all
  integers x, $`y`$ (BIA-30). The largest ancestry layers of powers of two are
  therefore supermultiplicative (BIA-31).
- By Fekete's lemma the growth exponent $`\lambda = \lim H(2^{k})^{1/k}`$ exists, equals
  $`\sup_{k} P_{k}^{1/k}`$, and $`H(2^{k}) = \lambda^{k+o(k)}`$ (BIA-32, BIA-33).
- The binary ancestry entropy rate $`h_{\mathrm{BIA}} = \log_{2} \lambda`$ exists, with
  $`1.0772 \le h_{\mathrm{BIA}} \le 1.547`$ (BIA-34). The upper bound is now verified in rigorous
  decimal arithmetic.
- A larger certificate raises the lower bound to $`\lambda \ge 2.11`$ (BIA-38).
- The ancestry-length polynomials through $`k = 64`$ show histories concentrating near
  depth $`k/3`$ (BIA-35, BIA-36).

Run with Python $`3.10+`$ from this folder (standard library; reads the sibling
BIA_I_v001 and BIA_I_v004 folders). Both scripts take about a minute:

    python scripts/run_bia5.py
    python scripts/verify_bia5.py

Or double-click RUN_BIA.bat on Windows. The certificate C3 is recomputed only
with --c3 on either script. That needs numpy and scipy (run only), a $`C`$ compiler
and about 6 GB of memory.

## Files

- REGISTER.md — BIA-30 to BIA-38 with proofs; open problems BIA-O8 to BIA-O10.
- CORRECTIONS.md — verification record of v004 (V9 vacuous, V8 floating point).
- scripts/bia5_common.py — layer polynomials, concatenation tools, rigorous series
  bound, realisation thresholds.
- scripts/certify.c — the v004 overflow-checked rounded-down iteration.
- scripts/run_bia5.py, scripts/verify_bia5.py — generator and V1–V8.
- results/ancestry_polynomials.csv $`(A_{k,\ell}, k \le 64)`$, results/ancestry_layers.csv,
  results/gauge_B16000001_beta211_100.txt.gz, results/summary.json,
  results/verification.json.
- reports/RESULTS.md — tables.
- MANIFEST.json — SHA-256 of every file, with the v001 to v004 manifest hashes.
