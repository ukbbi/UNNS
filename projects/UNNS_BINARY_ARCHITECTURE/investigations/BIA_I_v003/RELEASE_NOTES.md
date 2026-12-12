# BIA-I v003 release notes

Date: 2026-12-11. Status: locally validated research release (verifier 9/9 PASS).
Authorship: UNNS Research Collective. BIA-I v001 and v002 are frozen and are
corrected only through CORRECTIONS.md.

## Programme items (from the UNNS Research Collective review of v002)

| Item | Objective | Outcome |
|---|---|---|
| BIA-16 | Primitive-direction decomposition of residue images | PROVED |
| BIA-17 | Exact finite reciprocal-label fibre classification | PROVED, fibre sizes $`q^{\lfloor \ell /2\rfloor}`$ and $`2q^{d}`$; tail law $`T_{j}`$ |
| BIA-18 | Universal finite residue-image counting theorem | PROVED; 51/51 v002 counts and 87/87 new $`\pi\text{-depth}`$ enumerations |
| BIA-19 | All-depth counting equivalence for equal $`(q, e)`$ | PROVED; closes v002 BIA-O5 |
| BIA-20 | Ramification visibility threshold | PROVED, $`n^{*} = 4e_{1} + 1`$, difference $`(q-1)q^{5e_{1}}/2`$ |
| BIA-21 | General dyadic admissibility criterion | PROVED in every $`O`$ as the discriminant-square theorem; closes v002 BIA-O3′ |
| BIA-22 | Counting equivalence versus relational distinguishability | PROVED, with exact trace measures 4/9 and 3/8 |

## Points of precision relative to the review

- BIA-21 is stated for every local field, not only the dyadic case: (x, y) is in
  $`\bar{E}_{O}`$ iff $`y(y - 4x)`$ is a square in $`K`$. The dyadic valuation classification of the
  review is a special form of it. The theorem also gives third and fourth
  derivations of the v002 measures (BIA-21 (d), (e)).
- BIA-22 turns the $`(1, 2)`$ witness into a quantitative separation. Over the common
  coordinates $`\mathbb{Z}_{2}^{2}`$ the completed relation has measure 4/9 for $`\mathbb{Z}_{2}[i]`$ and 3/8 for
  $`\mathbb{Z}_{2}[\sqrt{2}]`$. The trace determines the quadratic extension. Abstract relational
  isomorphism, forgetting the ring and the coordinates, remains open (BIA-O6).
- Added: in odd residue characteristic ramification is invisible to counting
  ($`\mathbb{Z}_{3}[\sqrt{3}]`$ has the counts of $`\mathbb{Z}_{3}`$) but not to the trace (measure 1/2 against 5/16).
- Added: sign reversal at the visibility threshold (BIA-20 remark) and the
  local–global remark on $`(6, 25)`$.

## Deferred

Ancestry asymptotics (BIA-O2) is the subject of the next release.

## Inherited material

v001 and v002 results and code are used unchanged. The verifier imports the v001
$`\mathbb{Z}_{2}`$ criterion and the v002 odd criterion as independent checks (V5). It also reads
the v002 enumeration table (V1).
