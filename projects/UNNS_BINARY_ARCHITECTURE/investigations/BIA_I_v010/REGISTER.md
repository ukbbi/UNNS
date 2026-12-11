# BIA-I v010 — Theorem and evidence register

**Binary resource entropy and information composition**

Setting as in v005 to v009. A history of 2^k of length ℓ is a sequence of steps
x ← x(d−1)/d^2 (d ≥ 2, d^2 | x), determined by its labels d_1, …, d_ℓ. Notation:

- r = k − 2ℓ: defect; α = ℓ/k = 1/2 − η, so r = 2ηk.
- Δ_p(d) = v_p(d−1) − 2v_p(d), for p = 2, 3, 5: change of the p-adic valuation under step d.
- κ = 3·2^{−2/3}, κ^3 = 27/4; M(η) = α H2(6η/α) + 2η log2(27/4); s(α), Ψ(θ) as before.
- P_0(θ): the saturated pressure, the root of 2^{2P−θ} = 1 + κ2^{−P/3} (v009 BIA-70).
- ρ̃_d: coupled efficiencies of v009 BIA-67; β = (144/125)^{1/3}(32/27)^{2/9}; ρ* = 2^{−8/9}.
- The five-label system: labels 2, 3, 4, 5, 6.

New constants:

    γ  = 2^{5/9} = 1.469734492…        extra constant factor of the prime-5 weight
    κ_5 = 3·2^{−10/9} = γ^{−2} + 2^{−2/3} γ = 1.388812068…
    96/ln 2 = 138.498723925…           coefficient of η^{8/3} in s − M
    3/(2^{19/9} ln 2) = κ_5/(2 ln 2) = 1.001816141926…   coefficient of 2^{−4θ/9} in Ψ − P_0
    e_7 = 3 log2(1/ρ̃_7) = 2.844129…   exponent of the next correction

Numbering continues from v009 (BIA-66 to BIA-72). v001 to v009 are frozen.

All eight proposals of the UNNS Research Collective review of v009 are adopted. The
review states that its buffer argument and sharpened weight "require collective proof
review". This release supplies the proofs, with the following sharpenings:

- BIA-74: all three bounds are made explicit (Hoeffding for sampling without
  replacement, union over steps). The mean path of the binary coordinate is shown to stay
  above 17B.
- BIA-75: the exponent is exactly G, not only a lower bound, and the construction also
  gives new lower bounds on s in (7/18, 3/7], below the saturated range.
- BIA-76: the maximiser is unique; its relative correction is 1 + 70η/3 + O(η^{5/3}).
- BIA-77: an explicit remainder. The error of the leading law is O(η^{e_7}), e_7 = 2.8441.
- BIA-78: an explicit remainder, O(2^{−0.474θ}).
- BIA-79: stated with the coarse-content theorem and with data that do not yet show the
  expected decay of the tail share.
- BIA-80: formulated as an exact digit-level model, with a proved bound on its size.

---

## BIA-73 — Five-label resource conservation

**Status: PROVED** (exact deduction).

(a) The labels 2, 3, 4, 5, 6 change the valuations (v_2, v_3, v_5) of the state by

| d | Δ_2 | Δ_3 | Δ_5 |
|---|---|---|---|
| 2 | −2 | 0 | 0 |
| 3 | +1 | −2 | 0 |
| 4 | −4 | +1 | 0 |
| 5 | +2 | 0 | −2 |
| 6 | −2 | −2 | +1 |

Label 6 consumes the prime 3 and creates the prime 5; label 5 consumes the prime 5 and
returns binary depth. All five labels keep the state in {2^a 3^b 5^c}, because d − 1 is
5-smooth.

(b) **Conservation.** A word with multiplicities (n_2, …, n_6) of length ℓ takes 2^k to 1
exactly when it is admissible and

    Σ n_d = ℓ,   Σ n_d Δ_3(d) = 0,   Σ n_d Δ_5(d) = 0,   Σ n_d Δ_2(d) = −k.

Solving the linear system, with r = k − 2ℓ and b = n_5,

    (n_2, n_3, n_4, n_5, n_6) = (ℓ − 3r + 5b, r − 4b, 2r − 4b, b, 2b).

Hence the multiplicities form a one-parameter family, with
max(0, (3r − ℓ)/5) ≤ b ≤ r/4. For b = 0 these are the saturated multiplicities
of v008 BIA-58 and v009 BIA-68.

Proof. The Δ_5 equation gives n_6 = 2n_5. The Δ_3 equation gives
−2n_3 + n_4 − 4n_5 = 0. The length equation and the Δ_2 equation then determine
the rest, since Σ n_d Δ_2(d) = −2ℓ − r. Conversely, these multiplicities satisfy all
four equations identically.

(c) **Remark: complete 5-smooth system.** A label d keeps the state 5-smooth for every
5-smooth state exactly when d and d − 1 are both 5-smooth. By Størmer's theorem the list is
finite; a search below 2·10^6 gives

    d ∈ {2, 3, 4, 5, 6, 9, 10, 16, 25, 81}.

The five new labels 9, 10, 16, 25, 81 have coupled efficiencies 0.3150, 0.3402, 0.2700,
0.1157 and 0.0338 (weights β), all far below ρ* = 0.5400. They contribute only at
higher order.

**Checks.** V2: the table; the identities for every admissible (k, ℓ, b) with k < 400; all
1,478 five-label histories of 2^k with k ≤ 24 ending at 1 have exactly these multiplicities;
the search in (c).

## BIA-74 — Multi-resource buffer realisation theorem

**Status: PROVED.**

Fix η and a feasible prime-5 density ξ, so that the five densities

    m_2 = α − 6η + 5ξ,  m_3 = 2η − 4ξ,  m_4 = 4η − 4ξ,  m_5 = ξ,  m_6 = 2ξ     (per unit k)

are all positive. Take k with n_d = m_d k integers, and let N(k) be the number of
admissible words with these multiplicities that take 2^k to 1. Then

    1/2 · L!/Π n'_d!   ≤   N(k)   ≤   ℓ!/Π n_d!      for k large,

where n' is n minus the reserved blocks below (so the left side is within a factor 2^{o(k)} of the
right side).

Proof. Put B = ⌈k^{2/3}⌉ and reserve two blocks.

- Front block X = 4^{6B} 6^{2B}. From 2^k it is admissible and leaves the state with
  valuations (k − 28B, 2B, 2B): the 4's give (k − 24B, 6B, 0), and each 6 consumes 3^2
  and 2^2 while creating a 5.
- Back block Y = 5^B 3^B 2^{10B}. From valuations (17B, 2B, 2B) it is admissible and ends at
  1: the 5's give (19B, 2B, 0), the 3's give (20B, 0, 0), the 2's give 0.

For large k every reserved count is at most the corresponding n_d, since all m_d > 0. The
remaining multiset n' has L = ℓ − 20B positions (the blocks use 8B and 12B), and the middle
word is a uniformly random arrangement of it.

The totals of Δ_3 and Δ_5 over the middle are exactly zero, because the whole word has
total zero and the blocks contribute +2B, −2B (for Δ_3) and +2B, −2B (for Δ_5). Let S_j
be the sum of Δ over the first j middle steps. Sampling without replacement and the
bounded ranges (3 for Δ_3 and Δ_5; 6 for Δ_2) give, by Hoeffding's inequality for sampling
without replacement (1963, Section 6),

    P(|S_j − j·mean| ≥ B) ≤ 2 exp(−2B^2/(9j))         for Δ_3, Δ_5,
    P(|S_j − j·mean| ≥ B) ≤ 2 exp(−B^2/(18j))         for Δ_2.

A union bound over j ≤ k and the three coordinates gives total failure probability at most
6k exp(−B^2/(18k)) = 6k exp(−k^{1/3}/18) → 0.

On the good event the walk never leaves the admissible region:

- v_3 and v_5 start at 2B with mean path 2B (the middle has mean zero), so they stay at
  least B ≥ 2;
- v_2 starts at k − 28B, ends at 17B after the middle, and its mean path is the linear
  interpolation, hence at least 17B; so it stays at least 16B ≥ 4.

Then the back block, which only needs the final state (17B, 2B, 2B), is admissible. So at
least half of all arrangements of the middle give an admissible word taking 2^k to 1. The
upper bound is the multinomial count. ∎

**Evidence** (check V4).
- The two blocks are executed on integers for B = 1, …, 10: X Y from 2^{45B} ends at 1,
  and X leaves (17B, 2B, 2B) after the 28B shift.
- Simulation at k = 6000, α = 0.45, multiplicities (1200, 360, 960, 60, 120): 400 random
  middles give an admissible fraction 0.968 with reserve B = 30, against 0.000 without
  reserves.

## BIA-75 — Five-label multinomial entropy spectrum

**Status: PROVED.**

For rational α = 1/2 − η and rational ξ with all five densities positive, along k with
integer counts,

    lim (1/k) log2 N(k) = G_η(ξ) = α log2 α − Σ_{d=2}^{6} m_d log2 m_d.

Consequently for every rational α > 7/18

    s(α) ≥ sup_ξ G_η(ξ),     G_η(0) = M(η) for α > 3/7.

Proof. The upper bound is the multinomial estimate ℓ!/Π n_d! ≤ 2^{kG}. The lower bound is
BIA-74: the reserved blocks have length O(k^{2/3}), which changes each factorial by a factor
2^{O(k^{2/3} log k)} = 2^{o(k)}. The supremum over rationals ξ of a continuous function
equals the supremum over reals. Feasible ξ needs m_2 > 0 and m_4 > 0, i.e.
(6η − α)/5 < ξ < η/2, an interval that is non-empty exactly when α > 7/18. ∎

Properties.
- G is strictly concave in ξ, because the densities are affine in ξ and
  G'' = −(1/ln 2) Σ (m_d')^2/m_d < 0.
- For α ≤ 3/7 no b = 0 word exists, and the new bound is the only one of this type.

**Data** (results/five_label_spectrum.csv).

| α | sup_ξ G | M(η) | gain |
|---|---|---|---|
| 12/25 | 0.505680 | 0.499609 | 0.006071 |
| 6/13 | 0.718910 | 0.673453 | 0.045457 |
| 9/20 | 0.795140 | 0.688722 | 0.106418 |
| 4/9 | 0.819282 | 0.666667 | 0.152615 |
| 3/7 | 0.846596 | — | — |
| 2/5 | 0.719620 | — | — |
| 9/23 | 0.599337 | — | — |

At the five rationals above 3/7 the bound lies below the rigorous weighted upper bound of
v009 (check V12). Exact counts (results/five_label_counts.csv)
show the exponent approaching G from below: at α = 9/20, (1/k) log2 N is 0.6285, 0.6935,
0.7350 at k = 100, 200, 400, against G = 0.7951. At α = 2/5 the exact counts give
0.5742 at k = 200 against 0.7196.

## BIA-76 — Optimal prime-5 density law

**Status: PROVED.**

For each α the function G_η has a unique maximiser ξ*(η) on its feasible interval. It is the
unique root of

    ξ^3 = m_3^4 m_4^4 / (4 m_2^5),

with the densities evaluated at ξ. As η ↓ 0,

    ξ*(η) = 32 η^{8/3} (1 + 70η/3 + O(η^{5/3})).

Proof.
1. Differentiating, since Σ m_d' = 0,
   dG/dξ = −log2 [ m_2^5 · ξ · (2ξ)^2 / (m_3^4 m_4^4) ].
   The argument of the logarithm is increasing in ξ, so the derivative changes sign once,
   and G is maximal at the root of the displayed equation.
2. With m_2 → 1/2, m_3 → 2η, m_4 → 4η: ξ^3 ~ 4096η^8/(4/32) = 32768 η^8, so ξ ~ 32η^{8/3}.
3. The first correction comes from m_2 = (1/2)(1 − 14η + 10ξ), which contributes the factor
   (1 − 14η)^{−5/3} = 1 + 70η/3 + O(η^2) to ξ. The terms of m_3, m_4 contribute a relative
   O(ξ/η) = O(η^{5/3}). ∎

Interpretation: each prime-5 cycle removes four labels 3 and four labels 4 (each of density
proportional to η) and adds the three labels 5, 6, 6. Balancing the three new labels
against the eight removed ones gives ξ^3 ∝ η^8, hence the exponent 8/3.

**Evidence** (results/optimal_density.csv). The ratio ξ*/(32η^{8/3}) is 1.021918, 1.000022,
1.0000000217 at η = 2^{−10}, 2^{−20}, 2^{−30}; the prediction 1 + 70η/3 gives 1.022786,
1.0000222524, 1.0000000217. The stationarity equation holds to 60 digits (V6).

## BIA-77 — The exact η^{8/3} entropy contribution

**Status: PROVED.** This resolves v009 BIA-O17.

    s(1/2 − η) = M(η) + (96/ln 2) η^{8/3} + O(η^{e_7}),     e_7 = 3 log2(1/ρ̃_7) = 2.8441.

Hence

    s(1/2 − η) = 6η log2(1/η) + (6 log2 e − 16)η − (48/ln 2)η^2 + (96/ln 2)η^{8/3} + O(η^{2.8441}).

Proof.

**Lower bound.** By BIA-75, s ≥ G_η(ξ*). Put g(x) = G_η(x) − G_η(0). Then g'(x) =
−3 log2(x/ξ_c(x)), where ξ_c(x)^3 = m_3^4 m_4^4/(4 m_2^5) evaluated at x, and
ξ_c(x) = ξ_0 (1 + O(η) + O(x/η)) with ξ_0 = 32η^{8/3}. Integrating from 0 to ξ*,

    G_η(ξ*) − M(η) = (3 ξ*/ln 2)(1 + O(η)) = (96/ln 2) η^{8/3}(1 + O(η)),

since ∫_0^{ξ_0} −3 log2(x/ξ_0) dx = 3ξ_0/ln 2. The error is O(η^{11/3}).

**Upper bound.** Use the weight c_3(u) of v008 and c_5(u) = γβ^u with γ = 2^{5/9}, in
v009 BIA-66(a). Write x = 2^{−u/3}. The labels give

    W(u) = κ x + (γ^{−2} + 2^{−2/3}γ) ρ*^u + O(ρ̃_7^u)
         = κ x + κ_5 x^{8/3} + O(x^{e_7}).

The d = 5 term is γ^{−2}ρ*^u, the d = 6 term is 2^{−2/3}γ ρ*^u, and γ = 2^{5/9} is the
minimiser of γ^{−2} + 2^{−2/3}γ, with minimum 3·2^{−10/9} = κ_5. Every other label has
ρ̃_d ≤ ρ̃_7 = 0.5183, so the rest is O(ρ̃_7^u) = O(x^{e_7}).

By v009 BIA-66(a), for the optimal u of the saturated problem
(κx = t/(1 − t), t = 6η/α),

    s ≤ 2ηu + α log2(1 + κx + δ),    δ = κ_5 x^{8/3} + O(x^{e_7}).

Since log2(1 + a + δ) ≤ log2(1 + a) + δ/((1 + a) ln 2) and 1/(1 + a) = 1 − t,

    s ≤ M(η) + (α − 6η) δ / ln 2.

Using x = 6η/(κ(α − 6η)) = (12η/κ)(1 + O(η)),

    (α − 6η) κ_5 x^{8/3}/ln 2 = (κ_5/(2 ln 2)) (12/κ)^{8/3} η^{8/3} (1 + O(η)) = (96/ln 2) η^{8/3}(1 + O(η)),

because κ_5 (12/κ)^{8/3}/2 = 3·2^{−19/9}·2^{64/9} = 3·2^5 = 96 exactly.
The d = 7 term contributes O(η^{e_7}). ∎

Remark (not implemented in the verifier). With the prime-7 weight of v009 BIA-71, which
equalises labels 7 and 8 at 2^{−10/9}, the same argument bounds the upper error by
O(η^{10/3}), the exponent that v009 BIA-71 conjectured. The statement above uses only the
weights that are checked here.

**Evidence** (results/eta83_squeeze.csv, results/optimal_density.csv).

| η | lower (G − M)/η^{8/3} | rigorous upper (s_up − M)/η^{8/3} |
|---|---|---|
| 2^{−10} | 141.62365 | 194.87558 |
| 2^{−20} | 138.50181 | 153.40338 |
| 2^{−30} | 138.49873 | 142.85339 |
| 2^{−40} | 138.49872393 | 139.77146 |

Both columns decrease to 96/ln 2 = 138.49872393. The upper bound converges slowly because
its error is η^{e_7 − 8/3} = η^{0.1774} relative: ((upper − M)/η^{8/3} − 96/ln 2)/η^{e_7 − 8/3}
is 174.4837, 174.4267, 174.4229, 174.4228 at η = 2^{−20}, 2^{−25}, 2^{−35}, 2^{−40}, apparently
constant, as the proof predicts (the table shows it is bounded; its limit is not proved). The upper bound uses 60-digit arithmetic, with the tail of the series
bounded by an integral and a slack of 10^{−50}.

The coefficients of the expansion, as proposed in the review:

| term | coefficient | structural origin |
|---|---|---|
| η log2(1/η) | 6 | placement of the exceptional steps |
| η | 6 log2 e − 16 = −7.343830 | prime-3 resource |
| η^2 | −48/ln 2 = −69.249362 | finite density of the exceptional steps |
| η^{8/3} | 96/ln 2 = 138.498724 | the prime-5 cycle {6, 6, 5} |

## BIA-78 — Third pressure correction

**Status: PROVED.**

    Ψ(θ) − P_0(θ) = (κ_5/(2 ln 2)) 2^{−4θ/9} (1 + O(2^{−θ/6})) + O(2^{−0.474θ}),

so that

    Ψ(θ) = θ/2 + 1.363261387946·2^{−θ/6} − 1.717601719182·2^{−θ/3}
           + (3/(2^{19/9} ln 2)) 2^{−4θ/9} + O(2^{−0.474θ}),

with 3/(2^{19/9} ln 2) = 1.001816141926. The remainder exponent 0.474 is e_7/6, from the
label d = 7 (see the proof).

Proof.
1. **Upper bound.** By v009 BIA-66(b), Ψ(θ) ≤ P whenever
   2^{θ−2P}(1 + W(P)) < 1, with W built from c_3(P) and c_5(P) = γβ^P. As in BIA-77,
   W(P) = κ2^{−P/3} + κ_5 2^{−8P/9} + O(ρ̃_7^P). Let g(P) = 2^{2P−θ} − 1 − W(P). Then
   g(P_0) = −(κ_5 2^{−8P_0/9} + …) < 0 and g'(P) ≥ 2 ln 2 on [P_0, P_0 + 1]. So the root P_+
   of g satisfies P_+ − P_0 ≤ (κ_5 2^{−8P_0/9} + O(ρ̃_7^{P_0}))/(2 ln 2).
   With P_0 = θ/2 + O(2^{−θ/6}): 2^{−8P_0/9} = 2^{−4θ/9}(1 + O(2^{−θ/6})) and
   ρ̃_7^{P_0} = O(2^{−0.474θ}) since log2(1/ρ̃_7) = 0.94804 and P_0 ≈ θ/2.
2. **Lower bound.** Ψ(θ) ≥ s(α) + θα for rational α (v006 BIA-45). The function M + θα
   has its maximum P_0 at α* (v009 BIA-70), where η_0 = 2^{−8/3}2^{−θ/6}(1 + O(2^{−θ/6})).
   Near α* the gain of BIA-77 is (96/ln 2)η_0^{8/3}(1 + O(η_0)), continuous in η.
   Letting rational α → α*, the loss in M + θα vanishes quadratically, so
   Ψ(θ) ≥ P_0 + (96/ln 2) η_0^{8/3}(1 − o(1)). Evaluating,
   (96/ln 2)(2^{−8/3}2^{−θ/6})^{8/3} = (96/ln 2) 2^{−64/9} 2^{−4θ/9} = 3·2^{−19/9}/ln 2 · 2^{−4θ/9}.
3. **Expansion.** P_0 has the expansion of v009 BIA-70, and its remainder is of lower order than 2^{−4θ/9}. ∎

Remark. With the prime-7 weight of v009 BIA-71 (efficiency 2^{−10/9} for labels 7 and 8) the
upper-bound error improves to O(2^{−5θ/9}). This version is not implemented in the verifier;
the matching lower bound would need the count of words carrying the 7-cycle.

**Evidence** (results/pressure_third.csv). (Ψ − P_0)·2^{4θ/9} is bracketed by rigorous
bounds:

| θ | lower | upper |
|---|---|---|
| 20 | 0.72293 | 1.30879 |
| 40 | 0.97133 | 1.37173 |
| 60 | 0.99882 | 1.26497 |
| 80 | 1.00152 | 1.17790 |
| 100 | 1.00179 | 1.11879 |
| 120 | 1.00181 | 1.07945 |

The limit is 1.001816142. The lower values rely on BIA-74 (G is a proved lower bound for s);
the upper values are rigorous bounds from the generating-function form.

## BIA-79 — Full ancestry content entropy

**Status: INVESTIGATION**, with one proved statement (a).

For the uniform law on the histories of 2^k let M be the label multiset, W the history,
C = (n_2, n_3, n_4, n_5, n_6) the content of the five-label alphabet, and T = M given C the
content of labels d ≥ 7.

(a) **Proved.** For fixed m, the content of the labels 2, …, m satisfies

    H(C_m) ≤ (m − 1) log2(⌊k/2⌋ + 1),     so    H(C_m)/H(W) → 0.

Proof: each count n_d lies in [0, ℓ] with ℓ ≤ k/2, and H(W) = log2 F(2^k) grows linearly in
k, by the existence of the exponential growth rate (v005). ∎

Hence the content share of any fixed finite set of labels vanishes, and a positive limit of
H(M)/H(W) could only come from unboundedly many label types. A counting argument cannot
decide this: the number of label multisets grows exponentially, at rate 0.416 bits per
unit of k (13, 133, 1411, 14291, 143596 at k = 8, 16, 24, 32, 40).

(b) **Data** (results/content_by_class.csv, k = 4, …, 40).

| k | H(W) | H(M) | H(C) | H(M∣C) | H(M)/H(W) | H(C)/H(W) | H(M∣C)/H(W) |
|---|---|---|---|---|---|---|---|
| 8 | 4.087 | 3.572 | 3.131 | 0.442 | 0.8740 | 0.7659 | 0.1081 |
| 16 | 9.264 | 6.352 | 5.425 | 0.927 | 0.6856 | 0.5855 | 0.1001 |
| 24 | 15.639 | 8.934 | 7.290 | 1.644 | 0.5713 | 0.4662 | 0.1051 |
| 32 | 22.821 | 11.033 | 8.616 | 2.416 | 0.4835 | 0.3776 | 0.1059 |
| 40 | 30.487 | 12.933 | 9.673 | 3.259 | 0.4242 | 0.3173 | 0.1069 |

The fall of H(M)/H(W) is entirely due to the five-label content, as (a) predicts. The share
of the tail content H(M∣C)/H(W) stays between 0.100 and 0.108 for 8 ≤ k ≤ 40, with no visible
decay. The mean number of distinct labels in a history grows from 1.41 (k = 8) to 6.48 (k = 40);
the increments per 4 steps of k peak at 0.72 (k = 16) and then decrease to 0.53.

(c) **Reading.** The data are compatible with two scenarios: the tail share decays too
slowly to be seen below k = 40 (if the label frequencies fall like d^{−u} with u > 1, the
number of active types grows like a power of k below 1), or it converges to a positive
constant near 0.1. v008 BIA-O15 is therefore not settled, and the expectation that the
full share tends to 0 is unproven even heuristically at present. Deciding it requires a
concentration theorem for the label counts under the uniform law, which this release does
not supply.

## BIA-80 — Intrinsic binary information transformations

**Status: INVESTIGATION**, with exact results (a) and (b) proved and checked.

(a) **Digit-level model.** Write d = 2^a t with t odd, A = d − 1 and Q = t^2. The backward
step y = x(d−1)/d^2 is evaluated on the binary digits of x as follows.
1. Delete the 2a least significant digits. They must all be 0 (this is the 2-part of
   d^2 | x).
2. Read the remaining digits LSB-first and keep an integer residual R, starting at 0. For
   each input digit x_i form v = R + A x_i, emit the digit y_i = v mod 2, and set
   R ← (v − Q y_i)/2.
3. After the digits of x are exhausted, continue with input digit 0 until R = 0. The output
   is y if R returns to 0, and d^2 does not divide x otherwise.

The invariant is R_i = (A X_i − Q Y_i)/2^i with X_i, Y_i the low i digits. Since A and Q are
coprime, y is an integer exactly when Q divides the shifted x, and then the machine
terminates. So a step of the nesting grammar is a finite-state transducer on digits, and its
admissibility is the exact condition "R returns to 0".

(b) **Size.** The residual stays in the open interval (−Q, A): if −Q < R < A then
R' = (R + A x_i − Q y_i)/2 satisfies −Q < R' < A. Hence the machine has at most
t^2 + d − 2 states. Equality holds for 2 ≤ d ≤ 60 (observed: every integer of the interval is
reached from 0), e.g. 1 state for d = 2 (a pure shift by 2), 3 for d = 4, 10 for d = 3,
28 for d = 5, 13 for d = 6.

(c) **Recoverability.** The label is read off from the binary pair (x, y): d is the larger root
of y d^2 − x d + x = 0, d = (x + √(x(x − 4y)))/(2y). The other root is d/(d − 1) < 2. So the
sequence of binary states determines the labels, and the history entropy equals the entropy
of the state sequence.

**Checks** (V10). The transducer reproduces all 65,377 steps of every history with k ≤ 20;
the label is recovered from each pair; 5,900 random inputs are accepted exactly when d^2
divides x; the reachable residual set is the whole interval for d ≤ 60 (results/transducer_states.csv).

**Open.** Whether the label content and the arrangement can be read off the digit strings
themselves (for example, whether the 2-adic carry pattern of the transducer separates the
multiset from its order) is not addressed here.

---

## Open problems

- **BIA-O8** (v004): the value of λ, 2.11 ≤ λ ≤ 2.9221.
- **BIA-O9** (v005): λ = sup_B β*(B)?
- **BIA-O11 / BIA-55** (v006, v007): the shallow endpoint of the spectrum.
- **BIA-56** (v007): unique typical depth.
- **BIA-O12** (v006): depth-weighted certificates.
- **BIA-O15** (v008): content share; see BIA-79. Evidence now mixed.
- **BIA-O16** (v008): the fixed-defect generating function Σ_r P_r(ℓ) z^r.
- **BIA-O17** (v009): resolved by BIA-77.
- **BIA-O18** (v009): the limit of S_r(ℓ)/(FC(r) C(ℓ, 3r)) along rays.
- **BIA-O19. Next resource level.** The coefficient of η^{e_7} in s − M. The upper bound exceeds the
  leading term by about 174.42·η^{e_7} (numerically, BIA-77); the matching lower bound needs a
  count of words carrying the 7-cycle {8, 8, 7} on top of the five-label structure. The corresponding
  third-order system has 8 labels and three conserved primes.
- **BIA-O20. Tail content.** Does H(M∣C)/H(W) tend to a positive constant (BIA-79)?
- **BIA-O6, BIA-O7** (local fields): deferred.

BIA-73 to BIA-80 apply classical tools to the UNNS ancestry recurrence:
- multinomial entropy and Stirling bounds;
- Hoeffding's inequality for sampling without replacement;
- Rankin's weighted counting with several primes;
- Størmer's theorem on consecutive smooth numbers;
- finite-state transducers (Mealy machines).

Their literature priority has not been investigated.
