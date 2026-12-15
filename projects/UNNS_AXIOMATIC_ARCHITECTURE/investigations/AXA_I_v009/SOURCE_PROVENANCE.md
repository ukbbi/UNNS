# AXA-I v009 — Source provenance

Authorship: UNNS Research Collective.

## Frozen inputs (read only, not modified)

- AXA-I v001 to v008 (this repository); v008 was the subject of the two independent reviews consolidated here.
- IAS-I v002, `PROOFS.md`, Theorem T1 (connectivity of the integer architecture): INHERITED, NOT_RERUN as a theorem; used only in the first proof of AXA-T62 (the second proof is independent of it) and, through T58, in the positive-integer step $`c=0`$ of AXA-T63.
- BIA-I v001, `REGISTER.md`, BIA-08 (collapse vertex: $`(0,y)`$ and $`(x,0)`$ belong to the completed relation for all $`x,y\in\mathbb Z_2`$): the geometric input of AXA-T66.
- BIA-I v002, `REGISTER.md`, BIA-14 (universal accessibility without the collapse vertex: any two nonzero states of $`\mathbb Z_2`$ are joined by a directed path of length two in the completed quadratic relation restricted to nonzero states). For $`k=2`$ this contains the weak connectivity of AXA-T62, which is therefore not claimed as new. BIA-15 (the Gaussian dyadic completion of the ICA-I relation) was read at the level of its statement and is not used.

Source for reading these files: the pinned read-only local reference clone (commit 3a56310c76259ad6238a6b7dc52d05c22c772d57), used for the BIA files in this session.

## Provenance of the results

| Result | Origin |
|---|---|
| T60 | proposed in both reviews; proof written out here (property (P) of 4-torsion; absorption for $`a\le2`$); the coincidence of boundaries with T59(c) was noted by both reviews |
| T61 | proposed in the first review (Hensel); re-derived here, with the derivative computed explicitly for both parities |
| T62 | Proof 1: the second review's congruence argument (re-derived; the identity $`[u]^{2k-1}=1`$ is derived in full here); Proof 2: the first review's constructive argument; $`k=2`$ is BIA-14 |
| T63 | proposed in both reviews; the common-source step and the annihilation of the units without continuity are written out here; the remark that continuity is a consequence is added here |
| T64 | both reviews; standard structure of $`\mathbb Q_2^\times`$ |
| T65 | both reviews; the kernel criterion is re-derived (and extended to even $`k`$ by the criterion on integer classes) here |
| T66 | proposed in the second review; the algebraic deduction from the collapse vertex |

## Classical results used without proof

Hensel's lemma; the structure $`\mathbb Z_2^\times\cong\{\pm1\}\times(1+4\mathbb Z_2)\cong\mathbb Z/2\times\mathbb Z_2`$; $`1+4\mathbb Z_2=5^{\mathbb Z_2}`$; Dirichlet's theorem on primes in arithmetic progressions (T65, infinitude of the kernel); unique factorization in $`\mathbb Z[i]`$ (T59, inherited). No external page was consulted in preparing this release (one review cites a web page for the structure of $`\mathbb Q_2^\times`$; the facts are standard and were verified here by brute force modulo $`2^{a+3}`$).

## What was and was not searched

- A keyword search of the BIA, IAS-I, ANS-I and ICA-I registers for "cancellative", "power class" and "k-th power" found no earlier statement of AXA-T61 to T66. The search is keyword-level, not exhaustive; no external literature search was made. **Novelty of any result is not assessed.** Illustrative examples are methodology, not novelty claims.
- The reviews' scripts and execution logs were not run; all numerical evidence is from `scripts/run_axa9.py` and the independent `scripts/verify_axa9.py`.
