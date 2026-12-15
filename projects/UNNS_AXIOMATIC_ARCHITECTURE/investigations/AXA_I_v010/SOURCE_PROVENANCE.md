# AXA-I v010 — Source provenance

Authorship: UNNS Research Collective.

## Frozen inputs (read only, not modified)

- AXA-I v001 to v009 (this repository). v009 was the subject of the two independent reviews consolidated here.
- IAS-I v002, Theorem T1 (connectivity of the positive-integer architecture): INHERITED, NOT_RERUN as a theorem. Used for the seed $`[2]=0`$ in T69, for the connectivity of the positive part in T68 and, through T58, in the Gaussian consistency remark of T67.
- AXA-I v008 T58 (Gaussian universal representation) and v009 T63, T64 (dyadic): INHERITED; T67 to T71 recover them as special cases and use T58 for the deduction $`J_{\mathbb Z[i]}=F^\times`$.
- BIA-I v002, `REGISTER.md`, BIA-14 (universal accessibility of the completed quadratic relation between nonzero states, directed diameter 2): the case $`k=2`$ of T70 (not claimed as new).
- BIA-I v003, `REGISTER.md`, BIA-22 and BIA-O6 (relational distinguishability of $`\mathbb Z_2[i]`$ and $`\mathbb Z_2[\sqrt2]`$ with equal counting data; abstract isomorphism open): context for T72.

The BIA registers were read in the pinned read-only local reference clone (commit 3a56310c76259ad6238a6b7dc52d05c22c772d57).

## Provenance of the results

| Result | Origin |
|---|---|
| T67 | first review (general universal representation theorem); proof re-derived, the claim that the image monoid is always a group removed and replaced by the torsion hypothesis (CORRECTIONS.md item 1); the consistency deduction for $`\mathbb Z[i]`$ and the finite certificate are added here |
| T68 | first review (signed integers); re-derived; restricted to odd $`k`$ as a countermodel (CORRECTIONS.md item 3); window computations added here |
| T69 | first review (local domains); re-derived; the finite lattice certificate for the algebraic core is added here |
| T70 | second review (two-step accessibility); re-derived; independent finite checks (ramified rings, exhaustive onto-ness) added here |
| T71 | both reviews (identical formula in two notations); re-derived from T69 and a classical structure theorem; checked in 345 + 198 finite cases |
| T72 | second review; re-derived from T71; the relation to BIA-22 is stated here |
| T73 | first review (associative collapse) and second review (generalization of T66); re-derived; right cancellation noted |

## Classical results used without proof

Hensel's lemma; the structure of the multiplicative group of a local field, $`K^\times\cong\mathbb Z\times\mu(K)\times\mathbb Z_p^d`$ (not re-proved; the resulting formula is checked by brute force in finite quotients); the structure of the unit groups of the rings used in the finite checks. No external page was consulted in preparing this release. One review cites a web page for the structure theorem; we have not relied on it.

## What was and was not searched

- A keyword search of the BIA, INTRINSIC, COMPLEX registers (`REGISTER.md`) for "translation-ratio", "power-class", "power class" found no earlier statement of T67 to T73. The search is keyword-level and limited to those projects; no external literature search was made. **Novelty of any result is not assessed.** The group $`F^\times/(F^\times)^k`$ and the structure of local fields are classical; what is claimed is only the identification of these groups as universal objects of nesting, and the architecture-specific statements.
- Illustrative examples are methodology, not novelty claims.
