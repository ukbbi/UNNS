# BIA-I v006 — Theorem and evidence register

**Binary ancestry pressure and the generative information spectrum**

Setting as in v005. A_{k,ℓ} is the number of backward nesting histories of 2^k of
length exactly ℓ (0 ≤ ℓ ≤ ⌊k/2⌋), F_k = Σ_ℓ A_{k,ℓ} = 1 + H(2^k), and
h_BIA = log2 λ is the binary ancestry entropy rate of v005 BIA-34, with
log2(211/100) ≤ h_BIA ≤ 1.547. For s > 1 put

    σ(s) = Σ_{d≥2} ((d−1)/d^2)^s,

which is finite exactly when s > 1. Numbering continues from v005 (BIA-30 to
BIA-38). v001 to v005 are frozen. The exact layers A_{k,ℓ}, k ≤ 64, are read from
the frozen v005 table, whose hash V1 checks against the v005 manifest.

---

## BIA-39 — Depth-weighted ancestry partition function

**Status: DEFINITION.** For real θ,

    Z_k(θ) = Q_{2^k}(2^θ) = Σ_ℓ A_{k,ℓ} 2^{θℓ},      P_k(θ) = max_ℓ A_{k,ℓ} 2^{θℓ},

and the depth-weighted law of the history length L_k is
p_{k,θ}(ℓ) = A_{k,ℓ} 2^{θℓ} / Z_k(θ). Negative θ favours short histories, θ = 0 is
uniform counting (Z_k(0) = F_k, P_k(0) = P_k), and positive θ favours long
histories. Example: Q_16(t) = 1 + 2t + t^2, so Z_4(0) = 4 and the uniform law on
the four histories of 16 has depth probabilities 1/4, 1/2, 1/4.

## BIA-40 — Existence of the ancestry pressure

**Status: PROVED.** For every real θ the limit

    Ψ(θ) = lim_{k→∞} (1/k) log2 Z_k(θ) = lim (1/k) log2 P_k(θ) = sup_{k≥1} (1/k) log2 P_k(θ)

exists and is finite, and Ψ(0) = h_BIA.

Proof.

1. Multiplying the layer inequality A_{k+m, ℓ+r} ≥ A_{k,ℓ} A_{m,r} (v005 BIA-31) by
   2^{θ(ℓ+r)} gives P_{k+m}(θ) ≥ P_k(θ) P_m(θ).
2. P_k(θ) ≥ A_{k,0} = 1, so log2 P_k(θ) is a finite superadditive sequence.
3. P_k(θ) ≤ F_k 2^{max(θ,0) k/2} ≤ C 2^{(1.547 + max(θ,0)/2) k}, by v004 BIA-29 and
   ℓ ≤ k/2. Fekete's lemma gives the limit of (1/k) log2 P_k(θ), equal to the
   supremum and finite.
4. P_k(θ) ≤ Z_k(θ) ≤ (⌊k/2⌋ + 1) P_k(θ), and log(k/2 + 1)/k → 0.

At θ = 0 this is v005 BIA-32. V3 checks the weighted supermultiplicativity
exactly on 14,112 inequalities (θ ∈ {−2, −1, −1/2, 0, 1/2, 1, 2}, k + m ≤ 64), and
the sandwich for integer θ ∈ [−2, 2]. There are no failures.

## BIA-41 — Shape of the pressure, finite-k identities and the Shannon decomposition

**Status: PROVED.**

(a) **Shape.**
- Ψ is convex and continuous.
- Ψ is nondecreasing, and Ψ(θ) − θ/2 is nonincreasing, so both one-sided
  derivatives lie in [0, 1/2].
- For every θ:

      max(0, θ/2, h_BIA + min(0, θ/2)) ≤ Ψ(θ) ≤ min( 1.547 + max(0, θ/2),  inf_{s>1} [ s + ½ max(0, log2 σ(s) + θ) ] ).

  Proof.
  - Convexity: each (1/k) log2 Z_k is convex (it is a log-sum-exp), and pointwise
    limits of convex functions are convex. A finite convex function on ℝ is
    continuous.
  - Monotonicity: Z_k is nondecreasing in θ, and Z_k(θ) 2^{−θ⌊k/2⌋} is
    nonincreasing in θ.
  - Lower bound: A_{k,0} = 1 and A_{k,⌊k/2⌋} ≥ 1 (V2) give 0 and θ/2. The bound
    h_BIA + min(0, θ/2) follows from the two monotonicity statements.
  - Upper bound: use Z_k(θ) ≤ Σ_ℓ 2^{sk} (σ(s) 2^θ)^ℓ (BIA-43 a) with ℓ ≤ k/2.

  results/pressure.csv tabulates rigorous lower and upper envelopes on
  θ ∈ [−4, 4]. The lower envelope uses every finite k ≤ 64, through the Fekete
  supremum. The upper envelope uses rigorous decimal bounds on σ at 116 values of s.
  At θ = 0 the envelope is [1.077242, 1.547].

(b) **Finite-k identities.**

    d/dθ log2 Z_k(θ) = E_θ[L_k],      d²/dθ² log2 Z_k(θ) = ln 2 · Var_θ(L_k).

Differentiate under the finite sum. V4 checks both at k ∈ {16, 32, 64},
θ ∈ {−1, 0, 1}, to relative error 2·10^−24.

(c) **Shannon branch decomposition.** For any x, give each of its F(x) histories
(the empty one included) probability 1/F(x). Write x_d = x(d−1)/d^2. The first
step is:

- termination, with probability p_∅ = 1/F(x); or
- d, with probability p_d = F(x_d)/F(x).

Given d, the rest of the history is uniform on the F(x_d) histories of x_d.
Shannon's chain rule then gives

    log2 F(x) = H_branch(x) + Σ_d p_d log2 F(x_d),
    H_branch(x) = −p_∅ log2 p_∅ − Σ_d p_d log2 p_d.

On x = 2^k the branches are d = 2^j, with x_d = 2^{k−2j}(2^j − 1). V8 checks
F(2^k) = 1 + Σ_j F(2^{k−2j}(2^j − 1)) exactly for 2 ≤ k ≤ 64, and the entropy
identity to 5·10^−48.

results/entropy_decomposition.csv shows how small the first step's share is. At
k = 64, the first step carries 2.2436 of the 55.1042 bits, and the rest is
expected deeper ancestry. The most probable first step is d = 4 for all
16 ≤ k ≤ 64, with probability falling from 0.390 (k = 16) to 0.326 (k = 64).

More generally, if W is a random history and X = W's endpoint, then
H(W) = H(X) + H(W | X), because X is a function of W. H(W | X) is the ancestry
information that the endpoint does not reveal.

## BIA-42 — Concentration of depth at every weighting

**Status: PROVED.** This strengthens the conditional law of large numbers proposed
in the review.

Let θ be real and write Ψ'_−(θ) ≤ Ψ'_+(θ) for the one-sided derivatives. For every
ε > 0 there are c > 0 and k_0 such that, for k ≥ k_0,

    P_θ( L_k/k ∉ (Ψ'_−(θ) − ε, Ψ'_+(θ) + ε) ) ≤ 2^{−ck}.

Hence E_θ[L_k]/k has all its limit points in [Ψ'_−(θ), Ψ'_+(θ)]. Where Ψ is
differentiable, L_k/k → Ψ'(θ) exponentially fast and E_θ[L_k]/k → Ψ'(θ). A finite
convex function is differentiable outside a countable set, so this holds for all
but countably many θ.

Proof (Chernoff). For η > 0 and a = Ψ'_+(θ) + ε,

    P_θ(L_k ≥ ak) ≤ 2^{−ηak} E_θ[2^{ηL_k}] = 2^{−ηak} Z_k(θ + η) / Z_k(θ),

whose exponent per unit k tends to Ψ(θ + η) − Ψ(θ) − ηa. Since
Ψ(θ + η) − Ψ(θ) = ηΨ'_+(θ) + o(η), choose η small enough that this exponent is at
most −ηε/2. The lower tail is the same with η < 0. The bound on the mean follows
because 0 ≤ L_k/k ≤ 1/2.

The uniform-history case is θ = 0. Whether Ψ is differentiable there is BIA-46.

## BIA-43 — Layer upper bound, spectrum envelope and depth localization

**Status: PROVED.**

(a) For every s > 1, every positive integer x and every ℓ ≥ 0,

    A_{x,ℓ} ≤ x^s σ(s)^ℓ.

This holds for the actual counts; no divisibility condition is relaxed. Proof by
induction on ℓ. The case ℓ = 0 is 1 ≤ x^s. For the step,

    A_{x,ℓ} = Σ_{d^2|x} A_{x_d, ℓ−1} ≤ σ^{ℓ−1} Σ_{d^2|x} x^s ((d−1)/d^2)^s ≤ x^s σ^ℓ.

V6 checks all 3,264 layer values with k ≤ 64 at s ∈ {1.015, 1.547, 3.88}.

(b) **Spectrum envelope.** (1/k) log2 A_{k,ℓ} ≤ s + (ℓ/k) log2 σ(s). Consequently
s(α) ≤ g(α) for the depth spectrum of BIA-44, where

    g(α) = inf_{s>1} [ s + α log2 σ(s) ].

g is concave and upper semicontinuous, being an infimum of affine functions of α.

(c) **Depth localization.** Under the uniform law on the histories of 2^k,

    P(L_k ≤ 0.0103 k) → 0   and   P(L_k ≥ 0.4336 k) → 0,

both exponentially fast. Hence P(0.0103 < L_k/k < 0.4336) → 1.

Proof.
1. Σ_{ℓ ≤ αk} A_{k,ℓ} ≤ (αk + 1) 2^{sk} σ(s)^{αk} when σ(s) ≥ 1.
2. Σ_{ℓ ≥ αk} A_{k,ℓ} ≤ (k/2 + 1) 2^{sk} σ(s)^{αk} when σ(s) < 1.
3. F_k ≥ C (211/100)^k by the C3 certificate (v005 BIA-38).
4. With rigorous decimal upper bounds for σ:
   - s = 1.015, α = 0.0103 gives the rate ≤ 1.0771684 < log2(211/100) = 1.0772429989…
     (margin 7.47·10^−5 bits per unit k);
   - s = 3.88, α = 0.4336 gives ≤ 1.0768598 (margin 3.83·10^−4).

The review's interval (0.01, 0.45) is confirmed by V5. Its choice s = 1.02 has
margin 1.11·10^−3, and σ(4) ≤ 0.009351 < 0.01 gives margin 0.111. The margins are
the decay rates, so the suppression is rigorous but becomes numerically visible only
for very large k. At k = 64 the uniform mass outside (0.0103, 0.4336) is
9.4·10^−5, an observation and not a consequence of the theorem.

(d) **Subdifferential at uniform weighting.** Every α ∈ ∂Ψ(0) satisfies
g(α) ≥ h_BIA ≥ log2(211/100). Hence

    ∂Ψ(0) ⊂ (0.0103, 0.4336).

Proof.
1. Let α ∈ ∂Ψ(0). Then Ψ(θ) − θα ≥ Ψ(0) = h_BIA for all θ.
2. By BIA-45 and (b), Ψ(θ) ≤ sup_{β∈[0,1/2]} (g(β) + θβ).
3. By Fenchel–Moreau for the concave upper semicontinuous g on [0, 1/2],
   inf_θ [ sup_β (g(β) + θβ) − θα ] = g(α). Hence g(α) ≥ h_BIA.
4. For α ≤ 0.0103, g(α) ≤ 1.015 + α log2 σ(1.015) ≤ 1.0771684 < log2(211/100),
   since σ(1.015) > 1. For α ≥ 0.4336, g(α) ≤ 3.88 + α log2 σ(3.88) ≤ 1.0768598,
   since σ(3.88) < 1. So every α ∈ ∂Ψ(0) lies strictly between 0.0103 and 0.4336.
   ∂Ψ(0) is nonempty because Ψ is finite and convex.

By BIA-42, the uniform depth law concentrates on [Ψ'_−(0), Ψ'_+(0)], which lies
inside this interval.

## BIA-44 — Rational-depth entropy spectrum

**Status: PROVED.** For rational α = p/q ∈ [0, 1/2] the limit

    s(α) = lim_{n→∞} (1/(nq)) log2 A_{nq, np} = sup { (1/k) log2 A_{k,ℓ} : ℓ/k = α }

exists, does not depend on the representation p/q, and satisfies 0 ≤ s(α) ≤ g(α).
Also s(0) = s(1/2) = 0, and s is concave under rational convex combinations.

Proof.
1. **Realisability.** A_{k,ℓ} ≥ 1 for all 0 ≤ ℓ ≤ ⌊k/2⌋: repeat d = 2, so that
   2^k ← 2^{k−2} ← …. (V2.)
2. **Limit.** By BIA-31, n ↦ log2 A_{nq,np} is finite and superadditive, so
   Fekete's lemma gives the limit, equal to its supremum.
3. **Representation independence.** Two representations of α have sequences that
   are subsequences of the sequence over common multiples. So both limits equal the
   supremum over all (k, ℓ) with ℓ/k = α.
4. **Endpoints.** A_{k,0} = 1. For even k, A_{k,k/2} = 1 (the longest history is
   unique; v005 BIA-36).
5. **Concavity.** Take rational α, β and rational λ ∈ [0, 1]. Choose K with λK,
   αλK and β(1−λ)K integers. BIA-31 gives
   A_{K, (λα + (1−λ)β)K} ≥ A_{λK, αλK} A_{(1−λ)K, β(1−λ)K}. Take suprema over
   multiples of K.

results/spectrum_bounds.csv gives, for all 631 rationals α ∈ [0, 1/2] with
denominator ≤ 64:

- a rigorous lower bound max_{k ≤ 64, αk ∈ ℤ} (1/k) log2 A_{k,αk};
- the rigorous upper bound g(α), over 116 values of s.

The largest lower bound is s(21/64) ≥ 0.8238. Two examples:

- s(1/3) ∈ [0.8204, 1.4543];
- s(1/4) ∈ [0.7624, 1.5442].

## BIA-45 — Pressure–spectrum variational identity and Legendre inversion

**Status: PROVED.**

(a) For every real θ,

    Ψ(θ) = sup_{α ∈ ℚ∩[0,1/2]} ( s(α) + θα ),   in particular   h_BIA = sup_α s(α).

Proof. By BIA-40,
Ψ(θ) = sup_k (1/k) log2 P_k(θ) = sup_{k,ℓ} [ (1/k) log2 A_{k,ℓ} + θℓ/k ]. Group the
pairs (k, ℓ) by α = ℓ/k and use BIA-44.

(b) For rational α ∈ (0, 1/2),

    s(α) = inf_θ ( Ψ(θ) − θα ).

Proof.
1. s is bounded and concave under rational combinations. So for rationals a < b < c
   its chord slopes decrease, and s is Lipschitz on the rationals of every compact
   subinterval of (0, 1/2).
2. It therefore extends uniquely to a continuous concave function on (0, 1/2).
   Write s̄ for its upper semicontinuous concave extension to [0, 1/2].
3. By (a), Ψ is the convex conjugate of −s̄ (extended by −∞ outside [0, 1/2]); the
   supremum over rationals equals the supremum over [0, 1/2] by continuity along
   segments.
4. Fenchel–Moreau gives s̄(α) = inf_θ (Ψ(θ) − θα), and s̄ = s at interior rationals.

(c) Consequently ∂Ψ(0) = argmax s̄. The uniform ancestry population sits at the
depth (or depths) of largest spectral entropy.

## BIA-46 — Differentiability at uniform weighting

**Status: OPEN.**

Is Ψ differentiable at θ = 0? By BIA-45(c), the following are equivalent:

- Ψ is differentiable at θ = 0;
- the spectrum s̄ attains its maximum h_BIA at a single depth α*;
- the uniform depth law obeys L_k/k → α* (BIA-42).

Known: α* (or the set of maximisers) lies in (0.0103, 0.4336) (BIA-43 d). Finite-k
evidence:

- (1/64) log2 Z_64 has derivative E_0[L_64]/64 = 0.328265 at θ = 0.
- Var_0(L_64)/64 = 0.0665, decreasing in k.

## BIA-47 — Exact typical depth and a central limit theorem

**Status: OPEN.**

The question is whether α* = 1/3, and whether (L_k − α*k)/√k has a Gaussian limit
under the uniform law. Exact data:

| k | mean/k | sd | sd/√k |
|---|---|---|---|
| 48 | 0.3253 | 1.866 | 0.269 |
| 60 | 0.3278 | 2.014 | 0.260 |
| 64 | 0.3283 | 2.063 | 0.258 |

The mean ratio is increasing and below 1/3, and sd/√k is slowly decreasing. Neither
the value 1/3 nor a √k fluctuation scale is established.

---

## Open problems

- **BIA-O8** (v004): the value of λ. The bounds are 2.11 ≤ λ ≤ 2.9221.
- **BIA-O9** (v005): does λ = sup_B β*(B)?
- **BIA-O10** (v005) is now made precise as BIA-46 and BIA-47.
- **BIA-O11.** Is s continuous at the endpoints, for example s(α) → 0 as α ↓ 0?
  The envelope g gives only g(0+) = 1. What is lim_{θ→−∞} Ψ(θ)?
- **BIA-O12.** Depth-weighted certificates. Lower bounds on Ψ(θ) for θ ≠ 0 could
  be certified by the odd-core method with step weights β^δ 2^θ, sharpening the
  envelopes of BIA-41(a).
- **BIA-O6, BIA-O7** (local-field questions) remain deferred.

The statements BIA-39 to BIA-45 are deductions from classical tools (Fekete,
Chernoff, Fenchel–Moreau, Shannon's chain rule) applied to the UNNS ancestry
recurrence. Their literature priority has not been investigated.
