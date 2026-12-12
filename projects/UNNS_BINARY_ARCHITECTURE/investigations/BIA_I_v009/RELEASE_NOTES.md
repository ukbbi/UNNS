# BIA-I v009 — Release notes

Release date 2026-12-11. UNNS Research Collective.

Status: locally validated research release, verifier 10/10 PASS.

New results:

- **BIA-66.** Multi-prime resource inequality, in counting and in
  generating-function form (proved).
- **BIA-67.** Coupled prime-3/prime-5 efficiency separation (proved).
  - The review's bound $`\le 3/5`$ is confirmed; its exact supremum is 0.558071, at $`d = 6`$.
  - The optimal weight $`\beta`$ gives $`2^{-8/9}`$ for labels 5 and 6.
  - The 5-cycle is realised from $`2^{k}`$ for every $`k \ge 20`$.
- **BIA-68.** Exact saturated-history spectrum on $`3/7 < \alpha < 1/2`$ (proved).
- **BIA-69.** $`s(1/2 - \eta ) = 6\eta \log_{2} (1/\eta ) + (6 \log_{2} e - 16)\eta - (48/\ln 2)\eta^{2} + O(\eta^{8/3})`$.
  Narrower bounds at all 47 rationals (proved; resolves v008 O14 through the
  quadratic order).
- **BIA-70.** $`\Psi (\theta ) = \theta /2 + (\kappa /(2 \ln 2))2^{-\theta /6} - (\kappa^{2}/(3 \ln 2))2^{-\theta /3} + O(2^{-4\theta /9})`$,
  with $`P_{0} \le \Psi \le P_{0} + O(2^{-4\theta /9})`$ (proved).
- **BIA-71.** Prime-cycle efficiency ladder (investigation).
- **BIA-72.** Content versus arrangement (open).

Checks V1–V10:

| check | subject |
|---|---|
| V1 | constants and exact cubed identities |
| V2 | the review's rational inequalities and the efficiency separation |
| V3 | multi-prime identities on all 112,351 histories with $`k \le 24`$ |
| V4 | the coupled bound on the frozen table |
| V5 | saturated spectrum, the reserved-block construction and Hoeffding tails |
| V6 | endpoint bounds against v008 |
| V7 | the quadratic law |
| V8 | pressure bounds and the second coefficient |
| V9 | prime cycles, the 5-cycle realisation and the prime-7 level |
| V10 | summary consistency |

Corrections: v008 O14 status; v008 BIA-58(c) and BIA-60 remainders superseded;
v008 BIA-61 upper form not sharp at second order (CORRECTIONS.md).

Frozen: v001 to v008 unchanged.
