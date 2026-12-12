# BIA-I v005 release notes

Date: 2026-12-11. Status: locally validated research release (verifier 8/8 PASS
with --c3). Authorship: UNNS Research Collective. BIA-I v001 to v004 are frozen
and are corrected only through CORRECTIONS.md.

## Programme items (from the UNNS Research Collective review of v004)

| Item | Objective | Outcome |
|---|---|---|
| BIA-30 | Homogeneous concatenation | PROVED, for arbitrary integers x, $`y`$ (not only powers of two) |
| BIA-31 | Supermultiplicativity of maximum layers | PROVED; 213,808 layer inequalities checked on exact data |
| BIA-32 | Existence of the growth exponent | PROVED (Fekete); closes the existence part of BIA-O8 |
| BIA-33 | Variational characterisation | PROVED: $`\lambda = \sup P_{k}^{1/k}`$; also $`\lambda \ge \sup_{B} \beta^{*}(B)`$ |
| BIA-34 | Existence of the entropy rate | PROVED; $`1.0772 \le h_{\mathrm{BIA}} \le 1.547`$, upper series bound now rigorous |
| BIA-35 | Polynomial ancestry recurrence | PROVED; exact layers for $`k \le 64`$ |
| BIA-36 | Distribution of depths | Longest histories classified; mean depth $`\approx 0.33k`$ observed |
| BIA-37 | Equality with the odd-core threshold | One inequality proved; equality open (BIA-O9) |
| BIA-38 | Improved bounds | $`\lambda \ge 2.11`$ certified (C3); upper bound unchanged |

## Points of precision relative to the review

- The concatenation inequality holds for arbitrary integers, not only powers of
  two.
- Only the maximum over splits $`\ell + r = n`$ is bounded below. Different splits can
  produce the same history, so the layer sequence is not bounded below by a
  convolution.
- $`\lambda = \sup P_{k}^{1/k}`$ is exact, but it is not an effective lower bound at accessible
  $`k (1.770 \text{ at } k = 64)`$. The certified bounds still come from the odd-core
  certificates.
- The review's lower bound 2.08 for $`\lambda`$ is raised to 2.11, so the entropy interval
  becomes $`[1.0772, 1.547]`$.
- The longest history of $`2^{k}`$ is unique only for even $`k`$. For odd $`k \ge 9`$ there are
  several $`(A_{9,4} = 2)`$.
- The realisation thresholds of the two length-3 closed walks are 6 and 8. The
  replacement check V6 uses walks of lengths 3 and 4, each at its exact threshold.

## Inherited material

v004 code (odd-core recursion, graph construction, gauge weights, certify.c) and
results are used unchanged.
