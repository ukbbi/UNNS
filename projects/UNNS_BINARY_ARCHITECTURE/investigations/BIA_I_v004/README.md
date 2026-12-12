# BIA-I v004 — Binary ancestry, odd-core dynamics and generative growth

Fourth research release of UNNS_BINARY_ARCHITECTURE. v001 counted the backward
nesting histories $`H(2^{k})`$ of the powers of two through $`k = 48`$ and left their
asymptotic law open (BIA-O2), with the working hypothesis $`H(2^{k}) \sim C\cdot 2^{k}`$. v004
settles the question.

Answers:

- Backward nesting splits exactly into binary depth and odd core (BIA-23). Depth
  is consumed by even roots $`d`$ and recovered by odd roots, and the odd-core
  transformations are independent of the depth.
- Closed odd-core walks at the core 1 realise genuine histories of $`2^{k}`$ (BIA-25).
  Finite weighted graphs certify that their population outgrows the depth they
  consume (BIA-26).
- Hence $`H(2^{k})/2^{k} \to \infty`$, and $`H(2^{k})`$ grows at least like $`2.08^{k}`$ (BIA-27,
  computer-assisted). The hypothesis $`H(2^{k}) \sim C\cdot 2^{k}`$ is false.
- The exact counts now reach $`k = 72`$ (BIA-28). The growth exponent lies in
  $`[2.08, 2.9221]`$ (BIA-29); its existence and value are open.

A number with a single nonzero binary digit therefore has a generative history
population that grows faster than the number itself. The excess comes from
excursions of the odd core away from 1 and back.

Run with Python $`3.10+`$ from this folder. run_bia4.py needs numpy and scipy and
takes about five minutes. The verifier uses the standard library, reads the
sibling BIA_I_v001 folder and takes about one minute. Certificate C2 is recomputed
when a $`C`$ compiler (gcc or cc) is available, and is otherwise reported as SKIPPED.

    python scripts/run_bia4.py
    python scripts/verify_bia4.py

Or double-click RUN_BIA.bat on Windows.

## Files

- REGISTER.md — BIA-23 to BIA-29 with proofs; open problem BIA-O8.
- CORRECTIONS.md — two wording corrections to v003.
- scripts/bia4_common.py — odd-core recursion, graph, exact and rounded-down
  walk sums, gauge weights, upper-bound series.
- scripts/certify.c — overflow-checked rounded-down iteration for C2.
- scripts/run_bia4.py — histories, graph census, certificates C0 to C2, upper
  bound.
- scripts/verify_bia4.py — V1–V9.
- results/power_history_totals.csv $`(k \le 72)`$, results/oddcore_graphs.csv,
  results/certificates.csv, results/gauge_B200001_beta201_100.txt.gz,
  results/gauge_B4000001_beta52_25.txt.gz (integer gauge vectors),
  results/summary.json, results/verification.json.
- reports/RESULTS.md — tables.
- MANIFEST.json — SHA-256 of every file, with the v001 to v003 manifest hashes.
