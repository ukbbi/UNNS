# BIA-I v009 — Theorem and evidence register

**Coupled prime resources and the higher-order information spectrum**

Setting as in v005 to v008. A history of 2^k of length ℓ is a sequence of steps
x ← x(d−1)/d^2 (d ≥ 2, d^2 | x), determined by its labels d_1, …, d_ℓ, ending at
x_ℓ. Notation:

- A_{k,ℓ}: number of histories by length; r = k − 2ℓ: defect.
- ε(d) = log2(d^2/(4(d−1))): excess cost.
- Δ_p(d) = v_p(d−1) − 2v_p(d): change of the p-adic valuation under step d, for an
  odd prime p. (v008 wrote Δ for Δ_3.)
- κ = 3·2^{−2/3}, κ^3 = 27/4; FC(r) = C(3r, r)/(2r+1).
- S_r(ℓ): number of saturated histories of 2^{2ℓ+r} of length ℓ (v008 BIA-58).
- M(η) = α H2(6η/α) + 2η log2(27/4), α = 1/2 − η.
- s(α): depth spectrum (v006 BIA-44); Ψ(θ): pressure (v006 BIA-40).

New constants:

    β  = (144/125)^{1/3} (32/27)^{2/9} = 1.088632000139…     (prime-5 weight per unit u)
    ρ* = 2^{−8/9} = 0.540029869446…                          (second efficiency level)
    −48/ln 2 = −69.249361962671…                             (quadratic coefficient)
    −κ^2/(3 ln 2) = −1.717601719182…                         (second pressure coefficient)

Numbering continues from v008 (BIA-58 to BIA-65). v001 to v008 are frozen.

All seven proposals of the UNNS Research Collective review of v008 are adopted.
Four are sharpened:

- BIA-67: the review's prime-5 weight 9/8 is replaced by the optimal weight β. The
  remainder exponent becomes 8/3 instead of 3 log2(5/3) = 2.2109.
- BIA-68: the saturated spectrum is proved on 3/7 < α < 1/2 instead of 4/9 < α < 1/2.
- BIA-69: the quadratic law holds with remainder O(η^{8/3}).
- BIA-70: the remainder is O(2^{−4θ/9}). This needs a generating-function form of
  the upper bound (BIA-66 b); the v008 form is not sharp at second order.

---

## BIA-66 — General multi-prime resource inequality

**Status: PROVED** (deductive, as proposed).

(a) Let 𝒫 be a finite set of odd primes, c_p ≥ 1 for p ∈ 𝒫, and u ≥ 0. Put

    W(u; c) = Σ_{d≥3} (4(d−1)/d^2)^u Π_{p∈𝒫} c_p^{Δ_p(d)}.

If u' = u − Σ_p log_p c_p > 1, then W is finite, and for all k and ℓ

    A_{k,ℓ} ≤ 2^{ur} (1 + W(u; c))^ℓ.

Proof.
1. The state starts at 2^k, so v_p(x_0) = 0. Each step changes v_p by Δ_p(d), so
   Σ_i Δ_p(d_i) = v_p(x_ℓ) ≥ 0.
2. Σ ε(d_i) = r − log2 x_ℓ (v007 BIA-48). Hence the product of the weights
   (4(d_i−1)/d_i^2)^u Π c_p^{Δ_p(d_i)} along a history equals
   2^{−ur} x_ℓ^u Π c_p^{v_p(x_ℓ)}, which is at least 2^{−ur}.
3. Label 2 has weight 1. Summing over all words of length ℓ gives
   (1 + W)^ℓ ≥ A_{k,ℓ} 2^{−ur}.
4. Finiteness: Π c_p^{Δ_p(d)} ≤ Π c_p^{v_p(d−1)} ≤ (d−1)^{Σ log_p c_p}, so the d-th
   term is at most 4^u d^{−u'}.

(b) **Generating-function form.** For P > 0, put Z_k(θ) = Σ_ℓ A_{k,ℓ} 2^{θℓ}. Then

    Σ_k 2^{−Pk} Z_k(θ) ≤ (1 − 2^{−P})^{−1} Σ_ℓ [2^{θ−2P} (1 + W(P; c))]^ℓ.

Hence Ψ(θ) ≤ P whenever 2^{θ−2P}(1 + W(P; c)) < 1.

Proof.
1. Write 2^{−Pk} = 2^{−2Pℓ} x_ℓ^{−P} Π(4(d_i−1)/d_i^2)^P.
2. By step 1 of (a), the product is at most Π w_P(d_i), where
   w_P(d) = (4(d−1)/d^2)^P Π c_p^{Δ_p(d)}.
3. Fix a word. Its admissible k are those for which x_ℓ = 2^k Π(d_i−1)/d_i^2 is an
   integer. Consecutive admissible k double x_ℓ, and x_ℓ ≥ 1, so
   Σ_k x_ℓ^{−P} ≤ 1/(1 − 2^{−P}).
4. Sum over words of length ℓ, then over ℓ.

This form is sharper than v008 BIA-59(b), which used ℓ ≤ k/2 term by term.

**Checks.**
- V3: for all 112,351 histories of 2^k with 1 ≤ k ≤ 24, checked exactly:
  - Π 4(d−1)/d^2 = x_ℓ 2^{−r};
  - Σ Δ_p = v_p(x_ℓ) for p = 3, 5, 7;
  - both per-history weight inequalities with u = P = 2 and c_3, c_5, c_7 = 3/2, 5/4, 7/6.
- V4: the bound on all 1,089 nonzero entries of the frozen v005 table, with the
  BIA-67 weights.

## BIA-67 — Coupled prime-3/prime-5 efficiency separation

**Status: PROVED.** The review's version is proved, and the optimal weighting is
determined.

Take c_3 = c_3(u) = 2^{1/3}(32/27)^{u/3} (v008) and c_5 = w^u with w ≥ 1. Then

    W(u; c) = Σ_{d≥3} 2^{Δ_3(d)/3} ρ̃_d(w)^u,    ρ̃_d(w) = (4(d−1)/d^2)(32/27)^{Δ_3(d)/3} w^{Δ_5(d)}.

ρ̃_3 = ρ̃_4 = 2^{−1/3} for every w, and their terms sum to κ 2^{−u/3}.

(a) **Review weight w = 9/8.**
- The review's argument is correct and verified in exact rationals (V2):
  - (32/27)^4 < 3 and (9/8)^12 < 5, so a = log3(32/27)/3 + log5(9/8) < 1/6;
  - ρ̃_d ≤ 4(d−1)^{1+a}/d^2 < 4·10^{−5/6} < 3/5 for d ≥ 10;
  - d = 5, …, 9 are checked by cubing.
- Hence sup_{d≥5} ρ̃_d ≤ 3/5 < 2^{−2/3}.
- The exact supremum is smaller. It is attained at d = 6:
  ρ̃_6(9/8) = (5/8)(27/32)^{2/3} = 0.5580707, then ρ̃_7 = 0.5183350 and
  ρ̃_5 = 0.5056790.

(b) **Optimal weight.**
- ρ̃_5(w) = (16/25) w^{−2} decreases in w, and ρ̃_6(w) = (5/9)(27/32)^{2/3} w increases.
- They are equal exactly when w^3 = (144/125)(32/27)^{2/3}, that is w = β.
- At w = β:

      ρ̃_5 = ρ̃_6 = ρ* = 2^{−8/9},      since ρ̃_5^9 = (16/81)^3 (27/32)^4 = 2^{−8} exactly.

- For d ≥ 7, ρ̃_d < ρ*:
  - next are ρ̃_7 = (24/49)(32/27)^{1/3} = 0.518335 and ρ̃_8 = 7/16;
  - for d ≥ 10, ρ̃_d < 4·10^{a−1} = 0.5086, with a = log3(32/27)/3 + log5 β = 0.104315.
- So, with c_3 fixed as above, no choice of w makes sup_{d≥5} ρ̃_d smaller than ρ*,
  and w = β attains it.

(c) **Cycle reading.**
- 2^{−8/9} is the c_3-weighted efficiency of the 5-adic cycle {6, 6, 5}: two steps
  d = 6 create 5^2, and d = 5 consumes it. On the cycle the 5-weights cancel.
- The cycle is realised by histories:
  - the label multiset {4, 4, 4, 4, 6, 6, 5} takes 2^k to 2^{k−18} for every k ≥ 20, in
    exactly three orders, the first being (4, 4, 4, 4, 6, 6, 5);
  - it is inadmissible from 2^18 and 2^19;
  - the excess is 4 over 7 steps.
- Example from 2^20: 2^20 → 3^4·2^4 → 180 → 25 → 4.

(d) **Consequence.** Put E(u) = W(u; c_3(u), β^u) − κ2^{−u/3}. Then

    0 ≤ E(u) ≤ E(u_0) · 2^{−8(u−u_0)/9}     (u ≥ u_0 = 3).

This holds term by term, because ρ̃_d ≤ ρ* for d ≥ 5.

**Checks.**
- V1: β, the cubed identities, and ρ̃_5 = ρ̃_6 = ρ* to 45 digits.
- V2:
  - the review's inequalities in exact rationals;
  - the tail constant;
  - the direct maximum over 5 ≤ d ≤ 2,000.
- V9: the realisations.
- results/coupled_efficiencies.csv tabulates all three weightings. The suprema over
  5 ≤ d ≤ 20,000 are:

| weighting | supremum |
|---|---|
| v008 (prime 3 only) | 16/25 at d = 5 |
| 9/8 | 0.558071 at d = 6 |
| β | 0.540030 at d = 5 and d = 6 |

## BIA-68 — Exact saturated-history spectrum

**Status: PROVED.** The range is extended from the review's 4/9 < α to 3/7 < α.

Let α = p/q ∈ (3/7, 1/2) be rational, and take k = qn, ℓ = pn, r = k − 2ℓ. Then

    lim_{n→∞} (1/k) log2 S_r(ℓ) = M(1/2 − α).

Consequently s(α) ≥ M(1/2 − α) on (3/7, 1/2).

Proof.
1. **Upper bound.** Saturated histories are words with r labels 3, 2r labels 4, and 2
   elsewhere (v008 BIA-58). So S_r(ℓ) ≤ C(ℓ, 3r) C(3r, r). Since r/k → 2η and
   3r/ℓ → 6η/α, this gives the exponent M.
2. **Construction.** Put B = ⌈√ℓ⌉. Reserve the last B positions for label 2. Place r
   labels 3, 2r labels 4 and ℓ − B − 3r labels 2 uniformly at random in the first ℓ − B
   positions. Such a word is saturated if both of these hold:
   - (i) every suffix of its 3/4 subsequence has n_4 ≤ 2n_3;
   - (ii) every suffix has 2n_2 + 4n_4 − n_3 ≥ 0.
3. **Condition (i).** It holds with probability exactly 1/(2r+1), by the cycle lemma.
4. **Condition (ii).** Consider a suffix that reaches m free positions, with X labels 3
   among them.
   - Then 2n_2 + 4n_4 ≥ 2B + 2(m − X).
   - So (ii) can fail only if X > 2(m + B)/3.
   - X is hypergeometric with mean m·r/(ℓ − B) ≤ m/3, because 3r ≤ ℓ − B.
   - By Hoeffding's inequality for sampling without replacement, the probability is at
     most exp(−2(m + 2B)^2/(9m)) ≤ exp(−2m/9 − 8B/9).
   - Summing over m ≥ 1 gives at most 4.02 e^{−8B/9}.
5. **Combination.** Therefore

       S_r(ℓ) ≥ C(ℓ − B, 3r) C(3r, r) (1/(2r+1) − 5 e^{−8B/9}).

   The bracket is positive for large ℓ, and B = o(ℓ), so the exponent is again M.
6. **Range.** 3/7 < α is exactly 6η < α, i.e. 3r < ℓ asymptotically.
7. **Remark.** The review's version bounds the failure by 2^m(1/4)^{2m/3}. That bound
   is correct, but it needs α > 4/9.

**Evidence** (results/saturated_spectrum.csv). S_r(ℓ) is computed exactly by the
v008 suffix recursion along five rays. The values of (1/k) log2 S_r increase towards
M along every ray. At the largest computed point:

| α | n | (1/k) log2 S_r | M(η) | Hoeffding bound |
|---|---|---|---|---|
| 10/23 | 20 | 0.524197 | 0.563244 | 0.402294 |
| 4/9 | 40 | 0.622240 | 0.666667 | 0.549261 |
| 7/15 | 30 | 0.611370 | 0.643432 | 0.585030 |
| 15/32 | 10 | 0.585966 | 0.627314 | 0.556701 |
| 31/64 | 5 | 0.394929 | 0.429433 | 0.380946 |

**Observation** (not claimed). The ratio S_r(ℓ)/(FC(r) C(ℓ, 3r)) seems to tend to a
positive constant along each ray: 0.0804, 0.2217, 0.5601, 0.5908, 0.8053 at the last
computed points.

**Checks.**
- V5:
  - the reserved-block construction is enumerated exhaustively in five cases: the
    ballot share is exactly 1/(2r+1), failures lie within the Hoeffding sum, and the
    construction gives at most S_r(ℓ);
  - 310 exact hypergeometric tails are checked against the exponential bound;
  - the ray rows are recomputed.

## BIA-69 — Quadratic endpoint entropy law

**Status: PROVED.** The remainder is sharpened from O(η^{2.2109}) to O(η^{8/3}).

As η ↓ 0,

    s(1/2 − η) = M(η) + O(η^{8/3}),   0 ≤ s − M,
               = 6η log2(1/η) + (6 log2 e − 16) η − (48/ln 2) η^2 + O(η^{8/3}).

Proof.
1. **Lower bound.** s ≥ M by BIA-68.
2. **Upper bound.** Use BIA-66(a) with the weights of BIA-67. This gives
   s ≤ 2ηu + α log2(1 + κ2^{−u/3} + E(u)).
   - Take t = 6η/α and u = 3 log2(κ(1 − t)/t).
   - Without E, the expression equals M(η) (v008 BIA-60).
   - E adds at most αE(u)/ln 2 = O(2^{−8u/9}) = O(t^{8/3}) = O(η^{8/3}).
3. **Expansion.** Write h(x) = x log2 x. Then

       α H2(6η/α) = −h(6η) − h(1/2 − 7η) + h(1/2 − η).

   - With h'(1/2) = 1/ln 2 − 1 and h''(1/2) = 2/ln 2,
     −h(1/2 − 7η) + h(1/2 − η) = 6η(1/ln 2 − 1) + (1 − 49)η^2/ln 2 + O(η^3).
   - −h(6η) = 6η log2(1/η) − 6η log2 6.
   - Adding 2η log2(27/4), the linear coefficient is 6 log2 e − 16, and the quadratic
     coefficient is −48/ln 2.

**Evidence** (results/endpoint_asymptotics.csv, η = 2^{−5}, …, 2^{−30}).
- Normalise each bound as (bound − 6η log2(1/η) − (6 log2 e − 16)η)/η^2. At
  η = 2^{−30} this gives:
  - lower bound: −69.249362;
  - upper bound: −69.249203;
  - −48/ln 2 = −69.249362.
- (upper − M)/η^{8/3} decreases monotonically from 441.3 to 167.0.

**Explicit bounds** (results/endpoint_spectrum.csv). All 47 rationals with
denominator ≤ 64 improve:

| α | v008 bounds | v009 bounds |
|---|---|---|
| 6/13 | [0.632465, 0.771504] | [0.673452, 0.753309] |
| 15/32 | [0.603217, 0.685074] | [0.627313, 0.670068] |
| 31/64 | [0.424494, 0.440705] | [0.429432, 0.434744] |
| 27/55 | [0.295582, 0.300627] | [0.297142, 0.298215] |
| 31/63 | [0.268255, 0.272051] | [0.269430, 0.270153] |

This resolves v008 BIA-O14 through the quadratic order.

## BIA-70 — Two-term pressure correction

**Status: PROVED.** The remainder is O(2^{−4θ/9}), using the generating-function
upper bound.

(a) For θ > 0 let P_0(θ) be the root of

    2^{2P−θ} = 1 + κ 2^{−P/3}

(the saturated pressure). Then, for θ ≥ 3 (lower bounds rounded down and upper
bounds rounded up in the table below),

    P_0(θ) ≤ Ψ(θ) ≤ P_0(θ) + R(θ)/(2 ln 2),     R(θ) = E(P_0(θ)) = O(2^{−4θ/9}).

(b) Consequently

    Ψ(θ) = θ/2 + (κ/(2 ln 2)) 2^{−θ/6} − (κ^2/(3 ln 2)) 2^{−θ/3} + O(2^{−4θ/9})
         = θ/2 + 1.363261387946 · 2^{−θ/6} − 1.717601719182 · 2^{−θ/3} + O(2^{−4θ/9}).

Proof.
1. **Lower bound, inequality.** Ψ(θ) ≥ s(α) + θα ≥ M(1/2 − α) + θα on (3/7, 1/2),
   by v006 BIA-45 and BIA-68. By Gibbs' inequality,
   H2(t) + t log2(κ 2^{−u/3}) ≤ log2(1 + κ2^{−u/3}). Multiply by α, and recall
   2η log2(27/4) = αt log2 κ. This gives, for every u,

       M(η) ≤ 2ηu + α log2(1 + κ 2^{−u/3}).

2. **Lower bound, value of the supremum.** At u = P_0,
   2ηP_0 + α(θ + log2(1 + κ2^{−P_0/3})) = 2ηP_0 + 2αP_0 = P_0. So the bound in step 1
   gives sup_α (M + θα) ≤ P_0. Equality holds at t/(1 − t) = κ2^{−P_0/3}, i.e. at
   α* = 1/(2 + t/3) ∈ (3/7, 1/2). Rationals approach α*, so Ψ ≥ P_0.
3. **Upper bound.**
   - Apply BIA-66(b) with c_3(P) and β^P. For P ≥ P_0, each term of E(P) decreases
     in P, so E(P) ≤ R.
   - Put g(P) = 2^{2P−θ} − 1 − κ2^{−P/3}. Then g(P_0) = 0 and g'(P) ≥ 2 ln 2 for
     P ≥ P_0 ≥ θ/2.
   - So any P > P_0 + R/(2 ln 2) satisfies 2^{2P−θ} > 1 + κ2^{−P/3} + R, and hence
     Ψ ≤ P.
   - R = O(ρ*^{P_0}) = O(2^{−8P_0/9}) ≤ O(2^{−4θ/9}).
4. **Expansion.** Put P_0 = θ/2 + δ and z = κ2^{−θ/6}. Then
   2δ ln 2 = ln(1 + z 2^{−δ/3}) = z − (2/3)z^2 + O(z^3). So
   δ = z/(2 ln 2) − z^2/(3 ln 2) + O(2^{−θ/2}).

**Evidence** (results/pressure_bounds.csv). At θ = 3, …, 200 the computed bounds are:
- the rigorous lower bound, which equals P_0 up to rationalisation of α*;
- the rigorous upper bound, obtained by Decimal bisection and confirmed strictly.

| θ | Ψ lower | Ψ upper | width |
|---|---|---|---|
| 10 | 5.317601998 | 5.372208205 | 5.5e−2 |
| 20 | 10.120821381 | 10.123866610 | 3.0e−3 |
| 40 | 20.013255194 | 20.013262050 | 6.9e−6 |
| 100 | 50.000013104102461 | 50.000013104102516 | 5.4e−14 |
| 200 | 100.000000000125963 | 100.000000000125964 | 7.4e−26 |

- width · 2^{4θ/9} ≤ 1.55 for 20 ≤ θ ≤ 150.
- The second coefficient (Ψ − θ/2 − 1.363261 · 2^{−θ/6}) 2^{θ/3} equals −1.717602 at
  θ = 200 for both bounds.
- Every interval lies inside the v008 interval.

**On the review's formulation.** The review states the expansion with remainder
O((3/5)^{θ/2}). That remainder is correct as an order, given BIA-67(a). But the
upper bound must be taken in the form of BIA-66(b). The v008 form
θ/2 + ½ log2(1 + W) expands as z/(2 ln 2) − z^2/(4 ln 2), so its second coefficient
is −κ^2/(4 ln 2), not −κ^2/(3 ln 2).

## BIA-71 — General prime-resource weighting hierarchy

**Status: INVESTIGATION** (exact facts are proved; the hierarchy as a whole is
conjectural).

1. **Cycles (p+1, p+1, p).**
   - Δ_p sums to zero on the cycle, and the change of Δ_3 is absorbed by the c_3
     weight. A prime q ≥ 5 other than p is moved exactly when q divides p − 1 or
     p + 1; it cannot divide both, so these changes never cancel. When no such q
     exists, the c_3-weighted efficiency is exactly a power of 2.
   - This happens exactly when p − 1 and p + 1 are both of the form 2^a 3^b.
   - For p = 3, 5, 7, 17 the efficiencies satisfy ρ^9 = 2^{−3}, 2^{−8}, 2^{−10}, 2^{−22}.
     These are orders 1, 8/3, 10/3 and 22/3 in units of 3 log2(1/ρ).
   - Integers n with n ± 1 both 3-smooth below 10^30 are 2, 3, 5, 7, 17. Størmer's
     theorem makes the list finite.
   - results/prime_cycles.csv covers all primes p ≤ 47.
2. **Third level.**
   - Add a prime-7 weight w_7 per unit u, with w_7^3 = (24/49)(32/27)^{1/3}/(7/16),
     i.e. w_7 = 1.0581425.
   - Then ρ̃_7 = ρ̃_8 = 2^{−10/9} = 0.4629374, the efficiency of the 7-cycle {8, 8, 7}.
   - The next label is d = 11, with ρ̃_11 = 0.3598783 (computed for 9 ≤ d ≤ 20,000).
3. **Ladder.** The efficiency levels are 2^{−1/3} (labels 3 and 4), 2^{−8/9} (labels 5
   and 6), 2^{−10/9} (labels 7 and 8), and then d = 11.
4. **Conjecture.** s − M has an asymptotic expansion whose successive corrections
   are governed by these levels: η^{8/3}, then η^{10/3}, up to logarithmic factors.

## BIA-72 — Full ancestry content versus arrangement

**Status: OPEN** (BIA-O15 restated; no new computation).

For the uniform law on the histories of 2^k:
- H(W) = log2 F(2^k) grows linearly in k (v005).
- H(M), the entropy of the label multiset, is recorded in v008 results/label_content.csv:

| k | 8 | 16 | 24 | 32 | 40 |
|---|---|---|---|---|---|
| H(M) | 3.5725 | 6.3519 | 8.9339 | 11.0329 | 12.9329 |
| H(M)/H(W) | 0.874 | 0.686 | 0.571 | 0.483 | 0.424 |

The increments of H(M) per 8 steps of k are 2.78, 2.58, 2.10 and 1.90. They are
decreasing, which is consistent with sublinear growth of H(M), but it is not
evidence of a limit. The question is whether lim H(M)/H(W) exists, and whether it is
0. It needs an analytic handle on the joint law of label counts, not larger
enumeration. Computing k = 48 exceeds the memory of the present method.

---

## Open problems

- **BIA-O8** (v004): the value of λ, 2.11 ≤ λ ≤ 2.9221.
- **BIA-O9** (v005): λ = sup_B β*(B)?
- **BIA-O11 / BIA-55** (v006, v007): the shallow endpoint of the spectrum.
- **BIA-56** (v007): unique typical depth.
- **BIA-O12** (v006): depth-weighted certificates.
- **BIA-O14** (v008): resolved through the quadratic order by BIA-69.
- **BIA-O15**: content share; see BIA-72.
- **BIA-O16** (v008): the fixed-defect generating function Σ_r P_r(ℓ) z^r.
- **BIA-O17. Order of the first correction.** Is s(1/2 − η) − M(η) ≍ η^{8/3}?
  - The 5-cycle is realisable (BIA-67 c). Inserting it into saturated words should
    give a matching lower bound of order η^{8/3}.
  - This needs a count of saturated words with one extra cycle, uniform in the
    defect.
- **BIA-O18. Saturated constant.** Does S_r(ℓ)/(FC(r) C(ℓ, 3r)) converge along rays?
  If so, to what (BIA-68 observation)?
- **BIA-O6, BIA-O7** (local fields): deferred.

BIA-66 to BIA-72 apply classical tools to the UNNS ancestry recurrence:
- weighted counting (Rankin's trick) with several primes;
- the cycle lemma;
- Hoeffding's inequality;
- Gibbs' inequality and Legendre duality;
- Størmer's theorem.

Their literature priority has not been investigated.
