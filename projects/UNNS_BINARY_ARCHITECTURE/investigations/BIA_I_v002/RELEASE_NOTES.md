# BIA-I v002 release notes

Date: 2026-12-11. Status: locally validated research release (verifier 8/8 PASS).
Authorship: UNNS Research Collective. BIA-I v001 is frozen as the first mathematical
baseline and is corrected only through CORRECTIONS.md.

## Programme items (from the UNNS Research Collective review of v001)

| Item | Objective | Outcome |
|---|---|---|
| P1 | Jacobian image-measure formula | PROVED, BIA-11 |
| P2 | Odd-prime completed measures | PROVED, BIA-12, $`(q^{2}+1)/(2(q+1)^{2})`$, two derivations |
| P3 | Valuation classification, odd primes | PROVED for every $`O`$ with odd $`q`$, BIA-12; ramified dyadic case open (BIA-O3′) |
| P4 | Gaussian dyadic measure 205/576 | PROVED, BIA-13/BIA-15; residue counts reproduced and extended |
| P5 | Ramified and unramified local fields | PROVED, BIA-13: function of $`(q, e)`$, increasing in $`e`$ |
| P6 | Accessibility without the collapse vertex | PROVED, BIA-14, directed diameter exactly 2 in every $`O`$ |
| P7 | Label multiplicities and critical fibres | PROVED, BIA-10 |

## Points of precision relative to the review

- The Gaussian value 205/576 depends only on $`(q, e) = (2, 2)`$ and is shared by
  $`\mathbb{Z}_{2}[\sqrt{2}]`$. It separates ramification indices, not Gaussian from non-Gaussian
  arithmetic.
- The odd formula does not depend on ramification. The residue-characteristic-2
  formula does.
- Not adopted: the comparison table of global accessibility for positive-integer
  and Gaussian-integer nesting, which is outside the scope of this release.

## Inherited material

v001 results and code are used unchanged. The verifier imports v001's $`\mathbb{Z}_{2}`$ criterion
as an independent check (V8) and compares $`\mathbb{Z}_{2}`$ residue counts with v001's released
table (V6).
