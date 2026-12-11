# BIA-I v010 — Corrections

v001 to v009 are frozen. Nothing in them is changed by this release.

## 1. v009 BIA-O17: resolved

v009 asked whether s(1/2 − η) − M(η) is of exact order η^{8/3}, noting that the 5-cycle
{6, 6, 5} is realisable. BIA-77 shows that it is, with coefficient 96/ln 2:

    s(1/2 − η) = M(η) + (96/ln 2) η^{8/3} + O(η^{2.8441}).

The v009 statements BIA-69 (remainder O(η^{8/3})) and BIA-70 (remainder O(2^{−4θ/9}))
remain valid. BIA-77 and BIA-78 identify the leading term of each remainder.

## 2. v009 BIA-71: the conjectured order of the next correction

v009 BIA-71 conjectures that the corrections to s − M come in the orders η^{8/3}, then
η^{10/3}. This is not contradicted. The remainder proved here is O(η^{e_7}) with
e_7 = 3 log2(1/ρ̃_7) = 2.8441, only because the verified weights contain no prime-7 factor.
With that factor the same argument gives O(η^{10/3}) (BIA-77, remark). The exponent
2.8441 is the order of the bound, not of the true next term.

## 3. Review of v009: statements as adopted

- **Five-label table (section 2).** Correct. Also adopted: the complete 5-smooth label set is
  {2, 3, 4, 5, 6, 9, 10, 16, 25, 81} (BIA-73 c); the labels 9, 10, 16, 25, 81 have coupled
  efficiency at most 0.34.
- **Multiplicities and U (section 3).** Correct, and checked on all 1,478 five-label
  histories with k ≤ 24.
- **Buffer construction (section 4).** Correct as stated. The blocks 4^{6B}6^{2B} and
  5^B3^B2^{10B} and the reserves v_3 = v_5 = 2B are right. The failure bound is made
  explicit: at most 6k exp(−k^{1/3}/18) for B = ⌈k^{2/3}⌉. The binary coordinate has mean path
  at least 17B, so its fluctuation margin is 16B.
- **Optimal density (section 5).** Correct. The equation ξ^3 = m_3^4 m_4^4/(4 m_2^5), the
  limit ξ ~ 32η^{8/3} and the gain 96/ln 2 are confirmed. The review's table, at
  ξ = 32η^{8/3}, gives 141.59082 at η = 2^{−10}; at the exact maximiser the value is 141.62365.
  Both tend to 138.49872393.
- **Matching upper bound (section 6).** Correct. The constant γ = 2^{5/9} is the minimiser of
  γ^{−2} + 2^{−2/3}γ, giving κ_5 = 3·2^{−10/9}. The displayed intermediate bound has the
  prefactor α; the exact prefactor is α − 6η = α(1 − t), because the logarithm is expanded
  about 1 + κx. This changes the bound only by a relative O(η).
- **Pressure (section 7).** The coefficient 3/(2^{19/9} ln 2) = 1.001816141926 is confirmed.
  The remainder is stated here as O(2^{−0.474θ}), the order of the d = 7 term in the
  generating-function bound.
- **Section 9.** The expectation that H(M_k)/H(W_k) → 0 is not supported by the data of this
  release beyond the coarse part (BIA-79): the share of the tail content stays near 0.105
  for 8 ≤ k ≤ 40.
- **Section 10.** BIA-73 to BIA-78 are proved; BIA-79 and BIA-80 are investigations with
  one proved statement each.

The wording "the new results require collective proof review" in the review is answered by
the proofs in REGISTER.md and by the checks V1 to V12.

Thanks to the UNNS Research Collective review of v009 for the five-label programme.
