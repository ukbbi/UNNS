# BIA-I v009 — Release notes

Release date 2026-12-11. UNNS Research Collective.

Status: locally validated research release, verifier 10/10 PASS.

New results:

- **BIA-66.** Multi-prime resource inequality, in counting and in
  generating-function form (proved).
- **BIA-67.** Coupled prime-3/prime-5 efficiency separation (proved).
  - The review's bound ≤ 3/5 is confirmed; its exact supremum is 0.558071, at d = 6.
  - The optimal weight β gives 2^{−8/9} for labels 5 and 6.
  - The 5-cycle is realised from 2^k for every k ≥ 20.
- **BIA-68.** Exact saturated-history spectrum on 3/7 < α < 1/2 (proved).
- **BIA-69.** s(1/2 − η) = 6η log2(1/η) + (6 log2 e − 16)η − (48/ln 2)η^2 + O(η^{8/3}).
  Narrower bounds at all 47 rationals (proved; resolves v008 O14 through the
  quadratic order).
- **BIA-70.** Ψ(θ) = θ/2 + (κ/(2 ln 2))2^{−θ/6} − (κ^2/(3 ln 2))2^{−θ/3} + O(2^{−4θ/9}),
  with P_0 ≤ Ψ ≤ P_0 + O(2^{−4θ/9}) (proved).
- **BIA-71.** Prime-cycle efficiency ladder (investigation).
- **BIA-72.** Content versus arrangement (open).

Checks V1–V10:

| check | subject |
|---|---|
| V1 | constants and exact cubed identities |
| V2 | the review's rational inequalities and the efficiency separation |
| V3 | multi-prime identities on all 112,351 histories with k ≤ 24 |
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
