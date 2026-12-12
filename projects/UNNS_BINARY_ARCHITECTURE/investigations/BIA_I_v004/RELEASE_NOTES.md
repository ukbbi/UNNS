# BIA-I v004 release notes

Date: 2026-12-11. Status: locally validated research release (verifier 9/9 PASS).
Authorship: UNNS Research Collective. BIA-I v001 to v003 are frozen and are
corrected only through CORRECTIONS.md.

## Programme items (from the UNNS Research Collective review of v003)

| Item | Objective | Outcome |
|---|---|---|
| BIA-23 | Binary–odd-core decomposition of backward nesting | PROVED; V1 on all $`x \le 40{,}000`$ |
| BIA-24 | Weighted odd-core transition graph | Constructed; review graph reproduced $`(7{,}596 / 52{,}440)`$; two larger graphs added |
| BIA-25 | Closed-walk realisation and ancestry inequality | PROVED, with explicit window $`k \ge D\cdot L`$ |
| BIA-26 | Finite supercritical certificate | Review certificate reproduced exactly $`(C0 = 1.051908605201\ldots )`$; two stronger certificates C1, C2 |
| BIA-27 | Divergence of $`H(2^{k})/2^{k}`$ | PROVED (computer-assisted); certified rate improved from 2.000008 to 2.08 |
| BIA-28 | Exact ancestry extension | Computed through $`2^{72}`$; the review's values for $`k = 50`$ to 60 reproduced |
| BIA-29 | Growth exponent | Bracket $`[2.08, 2.9221]`$ proved; existence and value open (BIA-O8) |

## Points of precision relative to the review

- The review's growth constant 2.000008 comes from bounding every walk cost by
  its worst case. A diagonal (Perron) gauge removes the underflow that defeats
  plain rounded-down iteration, and allows $`\beta`$ itself to be certified directly. This
  gives $`\beta = 201/100`$ on the same graph and $`\beta = 52/25`$ on the graph with cores up to
  $`4\cdot 10^{6}`$.
- A naive rounded-down iteration on the review's graph underflows to 0: the vector
  starts at $`2^{30}`$ and no gauge is used. The code listing in the review was cut off
  before its evaluation scheme, so C0 was recomputed in exact arithmetic instead.
- The new upper bound shows the exponent is finite and below 2.9221.
- Not adopted: the cross-programme correspondence table of the review, which this
  release does not test.

## Inherited material

v001 results and code are used unchanged. The verifier compares the totals with
v001 for $`k \le 48`$ and with the direct definition for $`k \le 32`$. The history
computation uses v001's factorisation routine.
