# BIA-I v007 — Theorem and evidence register

**Binary ancestry defects and endpoint information laws**

Setting as in v005 and v006. A history of 2^k of length ℓ is a sequence of steps
x ← x(d−1)/d^2 (d ≥ 2, d^2 | x). It is determined by its labels d_1, …, d_ℓ.
A_{k,ℓ} counts histories by length, s(α) is the depth spectrum (v006 BIA-44) and
Ψ the pressure (v006 BIA-40). Numbering continues from v006 (BIA-39 to BIA-47).
v001 to v006 are frozen. All proposals of the review are adopted. One is
strengthened (BIA-54), and BIA-57 is added.

---

## BIA-48 — Ancestry defect and excess cost

**Status: PROVED.** For d ≥ 2 put

    ε(d) = log2( d^2 / (4(d−1)) ) ≥ 0,

with equality only at d = 2. Values:

| d | ε(d) |
|---|---|
| 3 | 0.169925 |
| 4 | 0.415037 |
| 5 | 0.643856 |
| 6 | 0.847997 |
| 7 | 1.029747 |
| 8 | 1.192645 |

For a history of 2^k of length ℓ with final state x_ℓ, the **ancestry defect**
r = k − 2ℓ satisfies, exactly,

    Σ_i ε(d_i) = r − log2 x_ℓ ≤ r.

Proof. log2 x_ℓ = k − Σ log2(d_i^2/(d_i − 1)) = k − 2ℓ − Σ ε(d_i), and x_ℓ ≥ 1.
In particular r ≥ 0, so ℓ ≤ ⌊k/2⌋. V3 checks the identity in exact rational
arithmetic on all 112,351 histories of 2^k, k ≤ 24.

## BIA-49 — The elementary defect cycle (4, 4, 3)

**Status: PROVED (exact).** 2ε(4) + ε(3) = 1, because (4/3)^2 · (9/8) = 2. The
three steps act as

    x ↦ 3x/16 ↦ 9x/256 ↦ x/128.

They are admissible from 2^m exactly when m ≥ 8:

    2^m ← 3·2^{m−4} ← 9·2^{m−8} ← 2^{m−7}.

The odd core goes 1 → 3 → 9 → 1. The cycle uses 7 binary positions for 3 steps,
one more than three d = 2 steps.

## BIA-50 — Exceptional-step bound J ≤ 3r

**Status: PROVED** (proof of the review, checked). Let J be the number of steps
with d ≠ 2. Put b = (1/3 − ε(3))/2 = 0.0817041659… Then:

(a) For every d ≥ 3,

    ε(d) ≥ 1/3 + b (v3(d−1) − 2 v3(d)),

with equality exactly at d = 3 and d = 4.
- d = 3 and d = 4: equality, from the definition of b and BIA-49.
- d = 5: the right side is 1/3.
- d ≥ 6: if 3 | d the right side is at most 1/3. Otherwise use ε(d) > log2 d − 2
  and v3(d−1) < log2 d, together with (1 − b) log2 6 > 7/3.

V2 also checks every d ≤ 20,000 in 50-digit arithmetic. Equality occurs only at
d ∈ {3, 4}.

(b) Every history of 2^k satisfies

    J/3 + b·v3(x_ℓ) ≤ Σ ε(d_i) = r − log2 x_ℓ,     hence   J ≤ 3r.

Proof. Each step changes the 3-adic valuation of the state by v3(d−1) − 2v3(d).
That change is 0 for d = 2, and the changes telescope to v3(x_ℓ) − v3(2^k) = v3(x_ℓ).
Sum (a) over the exceptional steps.

(c) J = 3r > 0 forces equality everywhere. Every exceptional label is 3 or 4,
v3(x_ℓ) = 0 and x_ℓ = 1. Because the 3-adic valuation stays nonnegative, the
exceptional labels form a word with 2r fours and r threes in which every prefix
has #4 ≥ 2·#3.

V3 checks (b) and (c) on all 112,351 histories with k ≤ 24. The maximum of J/(3r)
is 1, attained by 1,331 histories, each ending at 1 with labels in {2, 3, 4}.

## BIA-51 — Exact maximal-depth multiplicities

**Status: PROVED.** For all ℓ ≥ 1,

    A_{2ℓ, ℓ} = 1,      A_{2ℓ+1, ℓ} = 1 + C(ℓ−1, 3).

So A_{9,4} = 2, A_{11,5} = 5, A_{61,30} = 3,655 and A_{63,31} = 4,061.

Proof.
1. **r = 0.** J = 0, so all steps are d = 2.
2. **r = 1: which labels can occur.** Only d with ε(d) ≤ 1 can occur, so d ≤ 6.
   - d = 5 needs 25 | state. A factor 5 is created only by d = 6, and two such steps
     cost more than 1.
   - d = 6 needs 9 | state, which needs two earlier d = 4 steps; again the cost
     exceeds 1.
3. **r = 1: which words.** With labels in {3, 4}, the 3-adic constraint and an
   integral final state rule out:
   - {4}: final state 3/2;
   - {4, 4}: final state 9/8;
   - {4, 3}, and any word in which a 3 precedes two 4s;
   - {4, 4, 4}: cost 1.245.

   This leaves J = 0 (all d = 2, final state 2) and the word (4, 4, 3) in that order
   (final state 1).
4. **r = 1: where the word can go.** Track the 2-adic exponent backwards from the
   final state, with consumption 2, 4 and −1 for d = 2, 4 and 3.
   - Every step is admissible unless the d = 3 step is last: the state before it
     would then be 9·2^{−1}.
   - So the word occupies any 3 of the first ℓ − 1 positions: C(ℓ−1, 3)
     placements.

V4 confirms the formula on all 65 maximal-depth entries of the frozen v005 table
(k ≤ 64). An independent pruned recursion confirms it for every k ≤ 221.

## BIA-52 — Endpoint law of the depth spectrum

**Status: PROVED.** For rational α = 1/2 − η with 6/13 ≤ α < 1/2,

    α H2(6η/α)  ≤  s(α)  ≤  α H2(6η/α) + 6η log2 max(1, C_u) + 2uη     (any u > 1),

where H2 is the binary entropy and C_u = Σ_{d≥3} (4(d−1)/d^2)^u. With u = 26/5,
C_u ≤ 0.973117 < 1, so the middle term vanishes. Consequently

    s(1/2 − η) = 6η log2(1/η) + O(η)   (η ↓ 0),

and s is continuous at α = 1/2.

Proof.
1. **Lower bound.** Place r = k − 2ℓ copies of (4, 4, 3), in order, in any 3r of the
   first ℓ − 1 positions, with d = 2 elsewhere. The 2-adic bookkeeping of BIA-51
   shows that every such placement is admissible when the last step is d = 2. Hence
   A_{k,ℓ} ≥ C(ℓ−1, 3r). Then (1/k) log2 C(ℓ−1, 3r) → α H2(3(1−2α)/α), with
   3(1−2α) = 6η.
2. **Upper bound.**
   - J ≤ 3r positions are exceptional (BIA-50), and their labels satisfy
     Σ ε ≤ r. Rankin's bound gives at most 2^{ur} C_u^j label words of length j.
   - Hence A_{k,ℓ} ≤ 2^{ur} Σ_{j≤3r} C(ℓ, j) C_u^j.
   - For 3r ≤ ℓ/2 this is at most (3r+1) 2^{ur} max(1, C_u)^{3r} 2^{ℓ H2(3r/ℓ)}.
3. **Asymptotic form.** For p ≤ 1/2, p log2(1/p) ≤ H2(p) ≤ p log2(1/p) + p log2 e,
   which gives the 6η log2(1/η) form.

V5 checks the construction by building every placement for five (k, ℓ). V6 checks
the finite upper bound on 169 table entries. results/endpoint_spectrum.csv
tabulates both bounds for the 47 rationals in [6/13, 1/2) with denominator ≤ 64.
Close to 1/2 they improve both v006 envelopes. For example:

| α | v006 bounds | v007 bounds |
|---|---|---|
| 31/64 | [0.3245, 0.5485] | [0.3433, 0.5058] |
| 27/55 | [0.2063, 0.4480] | [0.2471, 0.3416] |

## BIA-53 — Pressure at large positive weighting

**Status: PROVED**, with explicit constants. Let

- c_− = 6/(13 e ln 2) = 0.244955…
- c_+ = 2^{u/3}/(2 ln 2) = 2.398446… (u = 26/5)

Then

    Ψ(θ) − θ/2 ≥ c_− 2^{−θ/6}     for θ ≥ 0,
    Ψ(θ) − θ/2 ≤ c_+ 2^{−θ/6}     for θ ≥ 40.23.

So Ψ(θ) = θ/2 + Θ(2^{−θ/6}).

Proof.
1. **Variational form.** Ψ(θ) − θ/2 = sup_η [ s(1/2 − η) − θη ] (v006 BIA-45).
2. **Bounds on s for η ≤ 1/26.** BIA-52 gives
   6η log2(1/η) + K_− η ≤ s(1/2 − η) ≤ 6η log2(1/η) + K_+ η, with
   K_− = 6 log2(1/13) and K_+ = 6 log2(e/12) + 2u.
3. **The supremum.** The supremum over η > 0 of 6η log2(1/η) + Kη − θη equals
   (6/(e ln 2)) 2^{(K−θ)/6}. It is attained at η* = e^{−1} 2^{(K−θ)/6}, which is at
   most 1/26 for the lower constant when θ ≥ 0.
4. **Large η.** For η > 1/26, s ≤ 1.547 gives at most 1.547 − θ/26 ≤ 0 once
   θ ≥ 40.23.

The exponent 1/6 is 1/(2·3): each unit of defect buys 3 exceptional steps, and each
step of depth lost costs 2 units of k. Values: results/pressure_asymptotics.csv.

## BIA-54 — Fixed-defect polynomial laws

**Status: PROVED.**

(a) For every fixed r ≥ 0 there is a polynomial P_r of degree exactly 3r with
leading coefficient FC(r)/(3r)!, where FC(r) = C(3r, r)/(2r+1) is the Fuss–Catalan
number, such that

    A_{2ℓ+r, ℓ} = P_r(ℓ)   for all ℓ ≥ (r+2)(3r+1) + 3r.

Proof.
1. **Finitely many words.** Write a history as a word w of J ≤ 3r exceptional
   labels interleaved with ℓ − J steps d = 2. Every label has ε(d) ≤ r, so
   log2 d < r + 2. Hence only finitely many words are possible.
2. **Odd-part conditions** (d^2 must divide the odd part of the state) depend only
   on w.
3. **2-adic conditions.** Let g_i be the number of d = 2 steps after the i-th
   exceptional step, so N = ℓ − J ≥ g_1 ≥ … ≥ g_J ≥ 0.
   - The final exponent e_f = r + 2J − Σ_w c(d), with c(d) = 2v2(d) − v2(d−1), does
     not depend on ℓ.
   - Each exceptional step requires g_i ≥ τ_i.
   - Each nonempty gap of d = 2 steps requires g_{i+1} ≥ τ'_i.
   - All thresholds are at most T = (r+2)(J+1), since |c(d)| ≤ 2 log2 d < 2(r+2).
4. **Counting.** Split each configuration at the last index m with g_m ≥ T. The
   count becomes Σ_m c_m C(N − T + m, m), which is a polynomial in N for N ≥ T − 1.
5. **Leading term.** Words of length 3r are exactly the FC(r) ballot words of
   BIA-50(c). Each contributes leading term N^{3r}/(3r)!.

(b) For r ≤ 4 the polynomials are determined. In the basis C(ℓ, j):

    P_0 = 1                                    (ℓ ≥ 0)
    P_1 = C(ℓ,1) − C(ℓ,2) + C(ℓ,3) = 1 + C(ℓ−1, 3)     (ℓ ≥ 1)
    P_2 = 4 − 2C(ℓ,1) + 3C(ℓ,2) − 2C(ℓ,3) + 3C(ℓ,4) − 3C(ℓ,5) + 3C(ℓ,6)   (ℓ ≥ 1)

P_3 (valid for ℓ ≥ 4) and P_4 (valid for ℓ ≥ 4) are in
results/fixed_defect_polynomials.csv.

This is rigorous:
- The pruned recursion computes A_{2ℓ+r,ℓ} for ℓ ≤ 110. It agrees with the v005
  table for k ≤ 64.
- The values match P_r from the stated start through ℓ = 110.
- For every r ≤ 4, that range extends more than 3r + 1 points past the threshold of
  (a). So P_r is the eventual polynomial, and smaller ℓ are checked directly.

The 3r-th differences are 1, 1, 3, 12, 55 = FC(r). V7 checks everything, including
the ballot-word counts by brute force.

The review proposed this as an investigation; it is proved here.

## BIA-55 — Shallow-depth endpoint

**Status: OPEN.** What is s(α) as α ↓ 0, and what is lim_{θ→−∞} Ψ(θ)? The defect
method does not apply: at small depth the budget r = k − 2ℓ is large and
unconstrained. The v006 envelope gives only g(0+) = 1. The rigorous lower bounds
s(1/64) ≥ 0.0781 and s(1/16) ≥ 0.2726 (v006) are consistent with s(α) → 0.

## BIA-56 — Unique typical depth and the spectral maximum

**Status: OPEN** (carries v006 BIA-46 and BIA-47, with the corrected logical form).

    Ψ differentiable at 0  ⟺  s̄ has a unique maximiser α*  ⟹  L_k/k → α* in probability.

The last implication is BIA-42. Its converse is not established. Known:
- α* ∈ (0.0103, 0.4336) (v006 BIA-43 d);
- E_0[L_64]/64 = 0.3283.

## BIA-57 — Enumerative history code and information revealed by observation

**Status: PROVED** (constructive).

(a) Order the histories of x as follows: the empty history first, then the branches
in increasing d, each branch as a block of F(x_d) consecutive indices, recursively.
This gives a bijection

    rank: {histories of x} → {0, 1, …, F(x) − 1}.

Its inverse, unrank, follows the recurrence F(x) = 1 + Σ_d F(x_d). Neither direction
lists the history population. Each needs at most one pass over the predecessors of
each state on the path, plus the F values. This is enumerative coding (Cover, 1973)
applied to the ancestry recurrence.

A history known to end at x is therefore recorded losslessly in ⌈log2 F(x)⌉ bits.
This is the minimum for a fixed-length code. For 2^64 it is 56 bits
(log2 F = 55.1042). V9 checks:
- rank is a bijection with inverse unrank for every k ≤ 20;
- 200 random indices of 2^64 decode to admissible histories and re-encode to the same
  index.

Examples are in results/history_code_examples.csv. The four histories of 16 have
indices:
- 0: empty;
- 1: 16 ← 4;
- 2: 16 ← 4 ← 1;
- 3: 16 ← 3.

(b) **Observations.** If R is any further observation of the history,
S(W | X, R) = S(W | X) − I(W; R | X). Two examples for the uniform law on the
histories of 2^k:
- **Depth.** The depth L is a function of W, so observing it removes exactly
  H(L_k) ≤ log2(⌊k/2⌋ + 1) bits. At k = 64, H(L_64) = 3.0842 of the 55.1042 bits.
- **First step.** Observing the first step removes the branch entropy of v006
  BIA-41(c), 2.2436 bits at k = 64.

Depth, the coarsest structural observation, reveals only O(log k) of the Θ(k) bits.
Almost all ancestry information sits in the arrangement of the labels.

---

## Open problems

- **BIA-O8** (v004): the value of λ, with 2.11 ≤ λ ≤ 2.9221.
- **BIA-O9** (v005): λ = sup_B β*(B)?
- **BIA-O11** (v006): the right endpoint is resolved by BIA-52; the left endpoint
  is BIA-55.
- **BIA-O12** (v006): depth-weighted certificates.
- **BIA-O13.** Second-order endpoint term. Determine the O(η) term in BIA-52.
  Equivalently, find the generating function Σ_r P_r(ℓ) z^r near z = 0, which
  BIA-54 makes concrete.
- **BIA-O6, BIA-O7** (local fields) remain deferred.

BIA-48 to BIA-57 use classical tools (Rankin's bound, binary-entropy estimates,
Fuss–Catalan counting, enumerative coding) on the UNNS ancestry recurrence. Their
literature priority has not been investigated.
