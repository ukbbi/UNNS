# BIA-I v008 — Theorem and evidence register

**Binary generative information and exact endpoint asymptotics**

Setting as in v005 to v007. A history of 2^k of length ℓ is a sequence of steps
x ← x(d−1)/d^2 (d ≥ 2, d^2 | x), determined by its labels d_1, …, d_ℓ. Notation:

- A_{k,ℓ}: number of histories by length.
- r = k − 2ℓ: defect.
- ε(d) = log2(d^2/(4(d−1))): excess cost.
- J: number of labels d ≠ 2.
- Δ(d) = v3(d−1) − 2v3(d): change of the 3-adic valuation under step d.
- b = (1/3 − ε(3))/2.
- g(d) = ε(d) − 1/3 − bΔ(d): slack (v007 BIA-50). g(3) = g(4) = 0, and g(d) > 0 otherwise.
- P_r(ℓ) = A_{2ℓ+r,ℓ}: the fixed-defect polynomial (v007 BIA-54).
- FC(r) = C(3r, r)/(2r+1): Fuss–Catalan numbers.
- s(α): depth spectrum (v006 BIA-44).
- Ψ(θ): pressure (v006 BIA-40).

Two constants appear throughout:

    κ = 2^{−2/3} + 2^{1/3} = 3·2^{−2/3} = 1.889881574842…,   κ^3 = 27/4,
    γ = 3 log2(25/16) = 6 log2 5 − 12 = 1.931568569…

Numbering continues from v007 (BIA-48 to BIA-57). v001 to v007 are frozen.
- All eight proposals of the UNNS Research Collective review of v007 are adopted.
- Four are sharpened:
  - BIA-60: o(η) becomes O(η^γ).
  - BIA-61: an explicit two-sided law with remainder O((4/5)^θ).
  - BIA-63: 1 − O(1/ℓ) becomes 1 − O(ℓ^{−3}), with exact constants.
  - BIA-65: a conditional code is constructed, and label content is measured.

---

## BIA-58 — Saturated histories and the all-word Fuss–Catalan lower bound

**Status: PROVED.**

(a) **Characterisation.** Let r ≥ 1. A history of 2^{2ℓ+r} of length ℓ has J = 3r
exactly when all three of the following hold (n_d counts the labels equal to d in
the part of the word considered):
- its labels lie in {2, 3, 4}, with 2r fours and r threes;
- every suffix (read from the end) has n_4 ≤ 2·n_3;
- every suffix has 2·n_2 + 4·n_4 − n_3 ≥ 0.

Such histories end at 1. S_r(ℓ) denotes their number.

Proof.
1. By v007 BIA-50(c), J = 3r forces labels in {2, 3, 4}, final state 1, and a ballot
   word of 2r fours and r threes. So every state is 2^a 3^b.
2. **3-adic condition.** Step 4 adds one to the 3-adic exponent and step 3 removes
   two. The exponent starts at 0 and must stay ≥ 0; a step 3 needs exponent ≥ 2
   before it. Both are the prefix condition n_4 ≥ 2·n_3, which, given the totals, is
   the suffix condition n_4 ≤ 2·n_3.
3. **2-adic condition.** The 2-adic exponent before step i equals the consumption
   of the suffix starting at i, with weights 2, 4, −1 for d = 2, 4, 3. A step d = 2
   or 4 needs exponent ≥ 2 or ≥ 4 before it. A step 3 needs an integral result.
   Together these say exactly that every suffix has nonnegative consumption.

(b) **Lower bound.** For ℓ ≥ 3r + ⌈r/2⌉,

    A_{2ℓ+r,ℓ} ≥ S_r(ℓ) ≥ FC(r) · C(ℓ − ⌈r/2⌉, 3r).

Proof. Make the last ⌈r/2⌉ steps d = 2. Place any of the FC(r) ballot words, in
order, in any 3r of the first ℓ − ⌈r/2⌉ positions; put d = 2 elsewhere.
- Every suffix that reaches into the free part contains all reserved twos. Its
  consumption is at least 2⌈r/2⌉ − n_3 ≥ r − r = 0.
- Suffixes inside the reserved block consist of twos only.
- The suffix 3-adic condition holds because the word is a ballot word.

By (a) every such word is a history, and different choices give different words.

(c) **Spectrum.** For rational α = 1/2 − η with 7/16 ≤ α < 1/2,

    s(α) ≥ (α − η) H2( 6η/(α − η) ) + 2η log2(27/4).

Proof. Take k = nq and ℓ = np. Then r/k → 2η and (ℓ − ⌈r/2⌉)/k → α − η. Also
(1/r) log2 FC(r) → 3 H2(1/3) = log2(27/4). The range condition 6η ≤ α − η is
α ≥ 7/16.

**Checks.**
- V2: the 1,331 saturating histories with k ≤ 24 are exactly those described
  in (a). In addition, 6,864 words in {2,3,4}^ℓ (r ≤ 3, ℓ ≤ 10) are admissible exactly
  when the suffix conditions hold.
- V3: (b) holds for r ≤ 4 and ℓ ≤ 110. The 915 reserved placements built for
  r ≤ 3 all reach 1.
- For r ≤ 2 the bound is exact: S_1(ℓ) = C(ℓ−1, 3) and S_2(ℓ) = 3C(ℓ−1, 6). S_3 and S_4
  are in results/saturated_polynomials.csv.

## BIA-59 — Prime-resource weighted upper bound

**Status: PROVED.**

(a) For u ≥ 0 and c ≥ 1 put

    W(u, c) = Σ_{d≥3} (4(d−1)/d^2)^u · c^{Δ(d)},

which is finite when u − log3 c > 1. Then for all k and ℓ,

    A_{k,ℓ} ≤ 2^{ur} (1 + W(u, c))^ℓ,      r = k − 2ℓ.

Proof.
1. Fix a history. Then Σ ε(d_i) = r − log2 x_ℓ (v007 BIA-48), and Σ Δ(d_i) = v3(x_ℓ) ≥ 0.
2. Since (4(d−1)/d^2)^u = 2^{−u ε(d)}, the product of the weights
   (4(d_i−1)/d_i^2)^u c^{Δ(d_i)} along the history equals
   2^{−ur} x_ℓ^u c^{v3(x_ℓ)} ≥ 2^{−ur}.
3. Summing over all words of length ℓ (label 2 has weight 1) gives (1 + W)^ℓ ≥ A_{k,ℓ} 2^{−ur}.

The weight c must be at least 1, because a history need not end at 1. The review's
form, a^{ΣΔ} with a = 2^{1/3} and slack weights 2^{−ug}, is this bound with
c = 2^{1/3 + ub}.

(b) **Spectrum and pressure.** For rational α = 1/2 − η, for θ ≥ 0, and for every
admissible (u, c):

    s(α) ≤ 2ηu + α log2(1 + W(u, c)),
    Ψ(θ) ≤ θ/2 + ½ log2(1 + W(θ/2, c)).

Proof. The first follows directly from (a). For the second, use r ≥ 0:

    Z_k(θ) 2^{−θk/2} = Σ_ℓ A_{k,ℓ} 2^{−θr/2} ≤ Σ_{ℓ ≤ k/2} (1 + W(θ/2, c))^ℓ.

(c) **Label efficiencies.** Put c(u) = (2·(32/27)^u)^{1/3}, which equals 2^{1/3+ub}.
Then

    W(u, c(u)) = Σ_{d≥3} 2^{Δ(d)/3} ρ_d^u,    ρ_d = (4(d−1)/d^2)·(32/27)^{Δ(d)/3}.

The efficiencies are:
- ρ_3 = ρ_4 = 2^{−1/3}, the defect cycle of v007 BIA-49;
- ρ_5 = 16/25;
- ρ_d < 16/25 for every other d.

Hence

    W(u, c(u)) = κ 2^{−u/3} + E(u),    0 ≤ E(u) ≤ E(u_0) (16/25)^{u−u_0}   (u ≥ u_0 = 3).

The constant: the d = 3 and d = 4 terms are 2^{−2/3}ρ_3^u and 2^{1/3}ρ_4^u, which sum
to κ 2^{−u/3}.

For the inequality on ρ_d:
- if Δ(d) ≤ 0, then ρ_d ≤ 4(d−1)/d^2 ≤ 16/25 for d ≥ 5, with equality only at d = 5;
- if Δ(d) ≥ 1, then d ≥ 7 and ρ_d ≤ 4 d^{−1+log3(32/27)/3}, which is 0.632 at d = 7 and
  decreasing (the exact value is ρ_7 = 0.518335).

The bound on E follows by taking out (ρ_d/ρ_5)^{u−u_0} ≤ 1 term by term. As the
review states, B(u) = 2^{u/3} W(u, c(u)) → κ = a^{−2} + a.

**Checks.**
- V1: ρ values; max ρ_d over 6 ≤ d ≤ 20,000 is 0.518335.
- V5:
  - the exact weight inequality with u = 2, c = 3/2 on every history with k ≤ 24;
  - A_{k,ℓ} ≤ 2^{ur}(1+W)^ℓ on all 1,089 nonzero entries of the frozen v005 table, for six
    values of u.
- W is bounded rigorously in 40-digit arithmetic: d ≤ 20,000 exactly, plus the tail
  4^u N^{1−u'}/(u'−1), with u' = u − log3 c.

## BIA-60 — Second-order law of the depth spectrum

**Status: PROVED** (resolves v007 BIA-O13). Put α = 1/2 − η and

    M(η) = α H2(6η/α) + 2η log2(27/4).

Then, as η ↓ 0,

    s(1/2 − η) = M(η) + O(η^γ),          γ = 6 log2 5 − 12 = 1.9316,
               = 6η log2(1/η) + (6 log2 e − 16) η + O(η^γ).

The second-order coefficient is 6 log2 e − 16 = −7.3438297547…

Proof.
1. **Lower bound.** Use BIA-58(c). For x/m ≤ 1/2,
   d/dm [m H2(x/m)] = −log2(1 − x/m) ≤ 2x/(m ln 2). Replacing α by α − η therefore
   costs at most 12η^2/((α−η) ln 2). So s ≥ M(η) − O(η^2).
2. **Upper bound.**
   - Use BIA-59(b),(c) with t = 6η/α and u chosen so that κ2^{−u/3} = t/(1−t).
   - With E = 0, the expression 2ηu + α log2(1 + κ2^{−u/3}) equals
     α[H2(t) + t log2 κ^3/3] = M(η); this choice of u is its minimiser.
   - The E term adds at most α E(u)/ln 2. Since 2^{−u} = (t/(κ(1−t)))^3, this is
     O((16/25)^u) = O(η^{3 log2(25/16)}) = O(η^γ).
3. **Expansion.** With p = 6η/α, M(η) is computed as follows:
   - −α p log2 p = 6η log2(1/η) − 6η log2 12 + O(η^2);
   - −α(1−p) log2(1−p) = 6η log2 e + O(η^2);
   - 2 log2(27/4) − 6 log2 12 = −12.

**Evidence.** results/endpoint_asymptotics.csv covers η = 2^{−5}, …, 2^{−30}:
- the rigorous bounds bracket M(η);
- (upper − M)/η^γ stays below 46.7 and tends to 25.63;
- (M − lower)/η^2 stays below 24.7 and tends to 17.31;
- at η = 2^{−30} both normalised bounds give (s − 6η log2(1/η))/η = −7.343830.

The remainder exponent γ comes from label 5, the most efficient label after 3 and 4.

**Explicit bounds** (results/endpoint_spectrum.csv). Every one of the 47 rationals
in [6/13, 1/2) with denominator ≤ 64 has a narrower interval than in v007:

| α | v007 bounds | v008 bounds |
|---|---|---|
| 6/13 | [0.5095, 0.8509] | [0.6324, 0.7716] |
| 15/32 | [0.4922, 0.7714] | [0.6032, 0.6851] |
| 31/64 | [0.3433, 0.5058] | [0.4244, 0.4408] |
| 27/55 | [0.2470, 0.3416] | [0.2955, 0.3007] |
| 31/63 | [0.2257, 0.3083] | [0.2682, 0.2721] |

## BIA-61 — Exact pressure asymptotics

**Status: PROVED.**

(a) For θ ≥ 3, with z = κ 2^{−θ/6} and m = 1/2 − x/3,

    sup_{0<x≤3/8, x∈ℚ} [ m H2(x/m) + x log2 z ]  ≤  Ψ(θ) − θ/2  ≤  ½ log2(1 + W(θ/2, c(θ/2))).

(b) Consequently

    Ψ(θ) = θ/2 + ½ log2(1 + κ 2^{−θ/6}) + O((4/5)^θ),

    lim_{θ→+∞} 2^{θ/6} (Ψ(θ) − θ/2) = κ/(2 ln 2) = 6/(2^{8/3} ln 2) = 1.363261387946…

Proof.
1. **Lower bound.** Ψ(θ) ≥ s(α) + θα for rational α (v006 BIA-45). Insert BIA-58(c)
   with x = 6η; then α = 1/2 − x/6 and α − η = m.
2. At x = z/(2(1+z)), the expression with m replaced by 1/2 equals
   ½ [H2(p) + p log2 z] = ½ log2(1+z), where p = z/(1+z).
3. Replacing 1/2 by m costs O(x^2), and z^2 = O(2^{−θ/3}) = O((4/5)^θ).
4. **Upper bound.** Use BIA-59(b),(c):

       ½ log2(1 + κ2^{−θ/6} + E) ≤ ½ log2(1 + κ2^{−θ/6}) + E/(2 ln 2),

   with E(θ/2) = O((16/25)^{θ/2}) = O((4/5)^θ).

The review obtains the same constant by maximising its second-order spectrum over
η. Here the pressure bound follows directly from the weighted count.

**Explicit values** (results/pressure_bounds.csv). The normalised quantity
2^{θ/6}(Ψ − θ/2) lies in:

| θ | bounds |
|---|---|
| 10 | [0.9247, 1.3673] |
| 20 | [1.1818, 1.3367] |
| 40 | [1.342489, 1.360520] |
| 100 | [1.363241, 1.363264] |
| 200 | 1.363261388 to nine digits |

The v007 constants 0.245 and 2.398 bracket all of these. At θ = 3 and 4 the lower
bound slightly exceeds the v006 lower bound, e.g. Ψ(4) ≥ 2.445533 against 2.401351.

The factor ½ log2(1 + κ2^{−θ/6}) has a direct reading:
- each unit of defect lowers depth by 1/2 and admits three exceptional steps;
- these steps can be arranged in κ^3 = 27/4 ways per unit, asymptotically.

## BIA-62 — Vanishing relative information from coarse observations

**Status: PROVED** (deductive, as proposed).

Let W be uniform on the histories of 2^k. Let L be its depth, and D_1 its first
step (or "none" for the empty history). Then L ∈ {0, …, ⌊k/2⌋}, and D_1 ∈ {none} ∪
{2^j : 1 ≤ j ≤ k/2}. Since both are functions of W,

    I(W; L, D_1) = H(L, D_1) ≤ 2 log2(⌊k/2⌋ + 1),

while S(W) = log2 F(2^k) = k log2 λ + o(k), with λ ≥ 2.11 (v005). Hence
I(W; L, D_1)/S(W) → 0. The same holds for any observation taking at most poly(k)
values.

**Data** (results/coarse_observations.csv). The depth-resolved recursion recomputes
the v005 rows exactly (V10). At k = 64:

| quantity | bits |
|---|---|
| log2 F | 55.104191 |
| H(L) | 3.084203 |
| H(D_1) | 2.243580 |
| H(L, D_1) | 5.296463 (bound 10.088788) |

The ratio H(L, D_1)/log2 F falls from 0.806 at k = 8 to 0.096 at k = 64.

## BIA-63 — Saturated dominance at fixed defect, with a gap

**Status: PROVED.**

(a) **Gap.** For every history of 2^k with defect r ≥ 1, either J = 3r or J ≤ 3r − 3.

Proof.
1. By v007 BIA-50, J/3 + Σ g(d_i) + b·v3(x_ℓ) + log2 x_ℓ = r. Suppose J = 3r − j
   with j ∈ {1, 2}. Then the remaining terms sum to j/3 ≤ 2/3.
2. If x_ℓ ≥ 2, then log2 x_ℓ ≥ 1, which is too large. So x_ℓ = 1, and Σ g(d_i) = j/3.
3. **Slack values.**
   - g(5) = 0.310523 and g(7) = 0.614710.
   - g(6) = 0.678072, g(8) = 0.859312.
   - For 3 | d ≥ 9: g(d) ≥ ε(9) − 1/3 + 2b = 1.169925.
   - For 3 ∤ d ≥ 10: g(d) > (1 − b/log2 3) log2 d − 7/3 ≥ 0.81.
   - So only labels 3, 4, 5 and 7 have g ≤ 2/3.
4. The possible nonzero sums ≤ 2/3 are g(5), g(7) and 2g(5) = 0.621046. None equals
   1/3 or 2/3.

(b) **Next level.** Histories with J = 3r − 3 are exactly the saturated words of
defect r − 1 that end at 2 instead of 1.

Proof. Slack sums up to 1 from labels other than 3 and 4 never equal 1 exactly
(all sums of labels with g ≤ 1 are checked, V6). So x_ℓ = 2, all labels lie in
{2, 3, 4}, and Σ Δ = 0.

Hence, by the counting of v007 BIA-54, for every r ≥ 1:
- P_r − S_r has degree 3r − 3 and leading coefficient FC(r−1)/(3r−3)!;
- P(J = 3r) = 1 − O(ℓ^{−3}), more precisely

      lim_{ℓ→∞} ℓ^3 (1 − P(J = 3r)) = FC(r−1)(3r)! / (FC(r)(3r−3)!),

  which is 6, 40, 126 and 288 for r = 1 to 4.

The review's 1 − O(1/ℓ) is correct but not sharp.

(c) **Data** (results/fixed_defect_saturation.csv, results/saturated_polynomials.csv).
- For r ≤ 4, P_r − S_r has the degree and leading coefficient in (b) exactly (V6).
- P(J = 3r) ≥ 0.99 from ℓ = 11, 22, 34 and 46 for r = 1 to 4.
- At ℓ = 110, P(J = 12) = 0.999659 for r = 4.
- For small ℓ saturation does not dominate. At (k, ℓ) = (16, 7), the review's three
  histories 4434432, 4443432 and 4444332 are all the saturated ones, but they are
  only 3 of the A_{16,7} = 46 histories (V4).

## BIA-64 — Arrangement entropy at fixed defect

**Status: PROVED.** Let W be uniform on the histories of 2^{2ℓ+r} of length ℓ, and let
M be its label multiset. Then

    H(W) = log2 P_r(ℓ) = 3r log2 ℓ + log2 FC(r) − log2 (3r)! + O(1/ℓ),
    H(M) = O(ℓ^{−3} log ℓ),

so H(W | M) = H(W) − H(M) = H(W) − o(1). In this regime the label content is
asymptotically fixed, with 2s, 3s and 4s in multiplicities ℓ − 3r, r and 2r.
Essentially all the information lies in the arrangement.

Proof.
1. The first line is v007 BIA-54.
2. Labels are bounded (ε(d) ≤ r), and ℓ is fixed, so M takes at most N_r values,
   independent of ℓ.
3. With q = 1 − P(J = 3r) = O(ℓ^{−3}) (BIA-63), H(M) ≤ h2(q) + q log2 N_r.

**Data at ℓ = 110:**

| r | H(W) bits | H(M) bits | multisets N_r |
|---|---|---|---|
| 1 | 17.6796 | 0.0001 | 2 |
| 2 | 32.5003 | 0.0006 | 4 |
| 3 | 45.5402 | 0.0019 | 7 |
| 4 | 57.2584 | 0.0045 | 16 |

## BIA-65 — Conditional history coding under observations

**Status: (a) PROVED (constructive); (b) INVESTIGATION.**

(a) **Code given depth.**
- **Ranking.** Rank the histories of x of length ℓ by first step d (increasing).
  Each branch is a block of A(x_d, ℓ−1) consecutive indices, recursively. This gives
  a bijection rank_len onto [0, A(x, ℓ)), with inverse unrank_len. Both are
  computed from the depth-resolved recurrence

      A(x, ℓ) = Σ_d A(x_d, ℓ−1).

- **Cost.** A decoder that already knows L needs ⌈log2 A(x, L)⌉ bits.
- **2^64.** This averages 52.480662 bits, against 56 bits for the unconditional
  code of v007 BIA-57. The ideal is H(W | L) = 52.019988.
- **Without side information.** If L must also be sent, the two-part code costs
  6 + 52.48 = 58.48 bits. Conditioning helps only when the observation is
  already known to the decoder.
- **Checks.** V11 checks the bijection for every k ≤ 18 and every ℓ, and 60 random
  round trips with 20 ≤ k ≤ 40. results/conditional_code.csv lists the
  per-depth code lengths at 2^64 and examples.

(b) **Label content versus arrangement for the full ancestry law.** For W uniform on
all histories of 2^k, the multiset M of labels splits S(W) into content H(M) and
arrangement H(W | M). Exact values (results/label_content.csv):

| k | multisets | H(W) | H(M) | H(M)/H(W) |
|---|---|---|---|---|
| 8 | 13 | 4.0875 | 3.5725 | 0.874 |
| 16 | 133 | 9.2644 | 6.3519 | 0.686 |
| 24 | 1,411 | 15.6386 | 8.9339 | 0.571 |
| 32 | 14,291 | 22.8207 | 11.0329 | 0.483 |
| 40 | 143,596 | 30.4867 | 12.9329 | 0.424 |

- At k = 40 the label content still carries 42% of the information.
- The share decreases monotonically from k = 6 (V12).
- The number of multisets grows exponentially, so whether H(M_k)/S(W_k) → 0 is
  open (BIA-O15).

---

## Open problems

- **BIA-O8** (v004): the value of λ, 2.11 ≤ λ ≤ 2.9221.
- **BIA-O9** (v005): λ = sup_B β*(B)?
- **BIA-O11 / BIA-55** (v006, v007): the shallow endpoint of the spectrum.
- **BIA-56** (v007): unique typical depth.
- **BIA-O12** (v006): depth-weighted certificates.
- **BIA-O13** (v007): resolved by BIA-60 and BIA-61.
- **BIA-O14. Next-order endpoint term.** BIA-60 bounds s − M(η) between −O(η^2) and
  O(η^γ); the η^γ comes from label 5. A step d = 5 needs 25 | state, and a factor 5
  is only created by steps such as d = 6, 11, 16. So γ is probably not the true
  order. A weight for the prime 5, analogous to c for the prime 3, should
  sharpen it: this is a coupled multi-prime resource problem.
- **BIA-O15. Content share.** Determine lim H(M_k)/log2 F(2^k) for the uniform
  ancestry law, if it exists. Values fall from 1 at k = 4 to 0.424 at k = 40.
- **BIA-O16** (from v007 O13). The fixed-defect generating function
  Σ_r P_r(ℓ) z^r. It is not needed for BIA-60 but remains of interest.
- **BIA-O6, BIA-O7** (local fields): deferred.

BIA-58 to BIA-65 apply classical tools to the UNNS ancestry recurrence:
- ballot words and Fuss–Catalan numbers (Raney's lemma);
- weighted counting (Rankin's trick);
- Legendre duality;
- enumerative coding.

Their literature priority has not been investigated.
