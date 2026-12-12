# BIA-I v003 — Finite refinement, ramification visibility and structural distinguishability

Third research release of UNNS_BINARY_ARCHITECTURE. v002 computed the completed
nesting relation $`\bar{E}_{O}`$ over every local field and found that its measure depends only
on the residue size $`q`$ and on $`e = v(2)`$. v003 asks what the finite refinements of $`\bar{E}_{O}`$
see, and what they miss.

Answers:

- The number of residue pairs of $`\bar{E}_{O}`$ modulo $`\pi^{n}`$ has an exact closed form $`A_{n}(q, e)`$
  (BIA-16 to BIA-18).
- Rings with the same $`(q, e)`$ are indistinguishable by counting at every depth
  (BIA-19).
- Ramification first becomes visible at depth $`4e_{1} + 1`$ (BIA-20).
- A pair (x, y) belongs to $`\bar{E}_{O}`$ exactly when $`y(y - 4x)`$ is a square in the field
  (BIA-21).
- Through this criterion the trace of the relation on the common coordinates $`\mathbb{Z}_{2}^{2}`$
  separates counting-equivalent rings: measure 4/9 for $`\mathbb{Z}_{2}[i]`$, 3/8 for $`\mathbb{Z}_{2}[\sqrt{2}]`$
  (BIA-22).

Run with Python $`3.10+`$ from this folder. run_bia3.py needs numpy and takes about
two minutes. The verifier uses the standard library only and reads the sibling
BIA_I_v001 and BIA_I_v002 folders.

    python scripts/run_bia3.py
    python scripts/verify_bia3.py

Or double-click RUN_BIA.bat on Windows.

## Fixed scope

- Map $`\Phi (m, N) = (mN, m(N+1)^{2})`$ on $`O \times O`$; $`\bar{E}_{O} = \Phi (O \times O)`$; $`e = v(2)`$.
- Direct enumeration of $`\Phi ((O/\pi^{n})^{2})`$ over Eisenstein bases for $`\mathbb{Z}_{2}, \mathbb{Z}_{2}[i]`$
  (basis 1, $`i - 1`$), $`\mathbb{Z}_{2}[\sqrt{2}], \mathbb{Z}_{2}[\sqrt[3]{2}], \mathbb{Z}_{2}[2^{1/4}], \mathbb{Z}_{3}, \mathbb{Z}_{3}[\sqrt{3}]`$ and $`\mathbb{Z}_{5}[\sqrt{5}]`$,
  and over the unramified basis for $`\mathbb{Z}_{3}[i]`$. Depths 4 to 13.
- Closed-form tables for $`(q, e) \in \{(2,1), (2,2), (2,3), (2,4), (3,0), (4,1)`$,
  (5,0), (9,0)} through depth 24.

## Files

- REGISTER.md — BIA-16 to BIA-22 with proofs; remark; open problems.
- CORRECTIONS.md — wording and notation corrections to v002.
- scripts/bia3_common.py — $`T_{j}, S_\ell , A_{n}`$; square classes; discriminant criterion.
- scripts/run_bia3.py — formula tables, visibility thresholds, $`\pi\text{-depth}`$
  enumerations, relational comparison, trace measures.
- scripts/verify_bia3.py — V1–V9.
- results/formula_counts.csv, results/ramification_visibility.csv,
  results/pi_depth_enumeration.csv, results/summary.json,
  results/verification.json.
- reports/RESULTS.md — tables.
- MANIFEST.json — SHA-256 of every file, with the v001 and v002 manifest hashes.
