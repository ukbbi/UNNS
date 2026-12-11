# BIA-I v003 — Theorem and evidence register

**Finite refinement, ramification visibility and structural distinguishability**

Setting as in v002. K is a non-archimedean local field of characteristic 0 with
ring of integers O, uniformiser π, residue field F_q, normalised valuation v
(v(π) = 1), and Haar measure μ with μ(O) = 1. Throughout this release
e = v(2), so e = 0 when q is odd (see CORRECTIONS.md, item 4). The map and the
completed relation are

    Phi(m, N) = (mN, m(N+1)^2),        Ē_O = Phi(O x O).

For n ≥ 1 write A_n(O) for the number of residue pairs in the reduction of Ē_O
modulo π^n, which is |Phi((O/π^n)^2)|. Numbering continues from v002 (BIA-10 to
BIA-15). v001 and v002 are frozen.

---

## BIA-16 — Primitive-direction decomposition of residue images

**Status: PROVED.**

Every nonzero (x, y) ∈ Ē_O has a unique form (x, y) = π^g (x', y') with
g = min(v(x), v(y)) and (x', y') primitive. Exactly one of two direction types
occurs:

| type | parameters | primitive pair | direction coordinate |
|---|---|---|---|
| ascending | N ∈ πO | y' unit, x' ∈ πO | t = x'/y' = N/(N+1)^2 ∈ πO |
| unit-label | N ∈ O^× | x' unit | r = y'/x' = (N+1)^2/N ∈ O |

The map N ↦ N/(N+1)^2 is a bijection of πO onto itself (Hensel: its derivative
(1−N)/(N+1)^3 is a unit on πO). Ē_O is invariant under (x, y) ↦ (cx, cy) for
every c ∈ O. Therefore, for 1 ≤ ℓ = n − g ≤ n, the residues modulo π^n with
minimum valuation exactly g are the pairs π^g u·(t, 1) and π^g u·(1, r), where
u runs over (O/π^ℓ)^×. Here t runs over πO/π^ℓ, and r runs over the residues
mod π^ℓ attained by r(N) on O^×. The two types are disjoint, because x' is a
nonunit in the first and a unit in the second. All pairs with g ≥ n reduce to
(0, 0). Hence

    A_n = 1 + Σ_{ℓ=1..n} (q−1) q^(ℓ−1) (q^(ℓ−1) + S_ℓ),

where S_ℓ = |{r(N) mod π^ℓ : N ∈ O^×}|.

## BIA-17 — Exact finite fibre classification of the reciprocal label

**Status: PROVED.**

(a) r(N) − r(M) = (N−M)(NM−1)/(NM) for N, M ∈ O^×. So r(M) ≡ r(N) mod π^ℓ
if and only if v(N−M) + v(NM−1) ≥ ℓ.

(b) Let d = v(N^2 − 1) ∈ {0, 1, …, ∞}. The fibre of r through N, read modulo
π^ℓ, consists of

    F_ℓ(d) = q^⌊ℓ/2⌋   residue classes   if ℓ ≤ 2d (one disc around N),
    F_ℓ(d) = 2 q^d     residue classes   if ℓ > 2d (discs around N and 1/N).

Proof. Write M = N + δ with a = v(δ). Then NM − 1 = (N^2 − 1) + Nδ.

- If ℓ > 2d, the solutions are v(M − N) ≥ ℓ − d and v(M − 1/N) ≥ ℓ − d. Each
  disc holds q^d classes. The two discs are disjoint, since
  v(N − 1/N) = d < ℓ − d. Any other M has v(N−M) + v(NM−1) < ℓ: for a < d the
  sum is 2a, and for d < a < ℓ − d it is a + d.
- If ℓ ≤ 2d, the condition is exactly a ≥ ⌈ℓ/2⌉. For a < ⌈ℓ/2⌉ ≤ d the sum
  is 2a < ℓ.

(c) T_j = μ{N ∈ O^× : v(N^2−1) ≥ j} is given by

    T_0 = 1 − 1/q;   T_j = q^(−⌈j/2⌉)  (1 ≤ j ≤ 2e);   T_j = 2 q^(−(j−e))  (j > 2e).

Proof. Write a = v(N−1). For a < e, v(N+1) = a; for a > e, v(N+1) = e. Two
consequences follow:

- For j ≤ 2e the condition is a ≥ ⌈j/2⌉.
- For j > 2e it is v(N−1) ≥ j−e or v(N+1) ≥ j−e. These two sets are disjoint,
  since both valuations exceeding e would force v(2) > e.

For odd q the formula holds with e = 0.

## BIA-18 — Universal finite residue-image counting theorem

**Status: PROVED.** With h = ⌈ℓ/2⌉,

    S_ℓ = Σ_{d=0..h−1} q^ℓ (T_d − T_{d+1}) / (2 q^d)  +  q^h T_h,

and A_n is given by BIA-16. The first sum counts classes with ℓ > 2d, each of
which lies in a fibre of 2q^d classes. The last term counts the classes with
d ≥ h, which lie in fibres of q^⌊ℓ/2⌋ = q^(ℓ−h) classes.

Evidence:

- The formula reproduces all 51 exhaustive counts of v002
  (residue_images_local_fields.csv), with odd rings read at e = 0. (V1)
- v003 adds 87 direct π-depth enumerations over Eisenstein or unramified bases,
  all equal to the formula (results/pi_depth_enumeration.csv; V2). They cover
  Z_2, Z_2[i] (basis 1, i−1), Z_2[√2], Z_2[∛2] and Z_2[2^(1/4)] to depth 12–13,
  and Z_3, Z_3[√3], Z_5[√5] and the unramified Z_3[i] (q = 9).
- A_n/q^(2n) decreases to the v002 closed-form measure for every (q, e) tested
  (V4).

Selected values:

| (q, e) | A_12 | A_14 | A_16 | A_24 |
|---|---|---|---|---|
| (2, 1) | 5,837,233 | 93,254,065 | 1,491,497,393 | 97,734,415,380,913 |
| (2, 2) | 5,994,017 | 95,630,881 | 1,528,968,737 | 100,177,823,020,577 |

The full tables are in results/formula_counts.csv.

## BIA-19 — Counting equivalence

**Status: PROVED (corollary of BIA-18).** A_n(O) depends only on (q, e) for
every n. In particular:

- Z_2[i] and Z_2[√2] (q = 2, e = 2) have identical residue-image counts at every
  depth. This resolves v002 BIA-O5 affirmatively.
- In odd residue characteristic the counts depend on q alone, so ramification
  is invisible to counting. Z_3[√3] has the counts of Z_3 and Z_5[√5] those of
  Z_5 (verified directly, V2). The measures agree as well (v002 BIA-11).
- In residue characteristic 2, counting sees exactly the pair (q, e). For
  example, all six ramified quadratic extensions of Q_2 are counting-equivalent.

## BIA-20 — Ramification visibility threshold

**Status: PROVED.** Let 1 ≤ e1 < e2 and fix q, a power of 2. Then

    A_n(q, e1) = A_n(q, e2)  for n ≤ 4 e1,
    A_(4e1+1)(q, e1) − A_(4e1+1)(q, e2) = (q−1) q^(5e1) / 2.

Proof.

1. T_j(e1) = T_j(e2) for j ≤ 2e1, while
   T_(2e1+1)(e1) − T_(2e1+1)(e2) = 2q^(−(e1+1)) − q^(−(e1+1)) = q^(−(e1+1)).
2. S_ℓ uses T_0, …, T_h with h = ⌈ℓ/2⌉, so S_ℓ agrees for ℓ ≤ 4e1.
3. At ℓ = 4e1+1 we have h = 2e1+1. The coefficient of T_h in S_ℓ is
   q^h − q^(ℓ−h+1)/2 = q^h/2, so ΔS = q^(e1)/2.
4. Multiplying by (q−1)q^(ℓ−1) gives the stated difference.

Evidence: V3 checks q ∈ {2, 4, 8, 16} and 1 ≤ e1 < e2 ≤ 7. The direct
enumerations show the threshold at depth 5 (Z_2: 433; Z_2[i], Z_2[√2]: 417),
at depth 9 (e = 2: 95,777; e = 3, 4: 95,265) and at depth 13 (e = 3: 24,036,385;
e = 4: 24,020,001).

**Remark (sign reversal).** At the threshold the less ramified ring has more
residue classes, although the limiting measure increases with e (v002 BIA-13).
For q = 2, e = 1 against e = 2:

- At depth 5 the counts are 433 > 417.
- At depth 9 they are 92,593 < 95,777.

The first visible effect of ramification therefore points against its
asymptotic effect.

## BIA-21 — Discriminant-square theorem (general admissibility criterion)

**Status: PROVED.** For every O and all x, y ∈ O,

    (x, y) ∈ Ē_O   ⇔   D(x, y) = y(y − 4x) is a square in K (0 included).

Proof.

(⇒) D(Phi(m, N)) = m^2 (N+1)^2 ((N+1)^2 − 4N) = (m(N^2 − 1))^2.

(⇐) The axes are trivial: (0, y) = Phi(y, 0) and (x, 0) = Phi(−x, −1). For
x, y ≠ 0, consider the label quadratic

    x t^2 − (y − 2x) t + x = 0.

Its discriminant is D, so if D is a square it has roots t1, t2 ∈ K^× with
t1·t2 = 1. Every root satisfies x(t+1)^2 = yt. Choose a root N = t with
v(t) ≥ 0, and put m = x/t. If v(t) = 0 then m ∈ O. If v(t) > 0 then
v(t+1) = 0, so v(m) = v(x) − v(t) = v(y) ≥ 0. In both cases
Phi(m, N) = (x, x(t+1)^2/t) = (x, y).

Consequences:

(a) **Unification.** This one criterion contains the Z_2 valuation criterion
(v001 BIA-05), the odd-q criterion (v002 BIA-12) and the dyadic classification
proposed in the review. V5 finds 0 disagreements with the v001 and v002
criteria over 3 × 601^2 pairs.

(b) **One-variable form.** For y ≠ 0, write D = y^2 (1 − 4τ) with τ = x/y.
Then (x, y) ∈ Ē_O exactly when y = 0 or 1 − 4τ ∈ K^2. If v(x) > v(y), then
v(4τ) ≥ 2e + 1, so 1 − 4τ ≡ 1 mod 4π is a square: every such pair is an edge.
In general, membership depends only on the class of D in K^×/K^×2. This group
has 4 elements for odd q and 4q^e elements in the dyadic case. A unit is a
square if and only if it is a square modulo π^(2e+1), so membership is decided
at finite precision whenever v(D) < ∞.

(c) **Linear-algebraic form.** Ē_O = L^(−1){(u, w) : uw ∈ K^2} with
L(x, y) = (y, y − 4x).

(d) **Third derivation of the odd measure.** For odd q, L is an
O-automorphism of O^2 (det 4 is a unit), so μ(Ē_O) = P(uw ∈ K^2) for
independent Haar u, w ∈ O. The parity of v is even with probability q/(q+1),
and the residue character is a fair coin independent of it. Hence

    μ = ½ [(q/(q+1))^2 + (1/(q+1))^2] = (q^2+1)/(2(q+1)^2),

which agrees with v002 BIA-11.

(e) **Fourth derivation of 25/72 and the square-class law of D on Z_2^2.**
Put u = y and w = y − 4x, and split on v(u):

- v(u) = 0 (probability ½): D ≡ 1 − 4xu mod 8 is ≡ 1 or 5, each with
  probability ½.
- v(u) = 1 (probability ¼): D = 4u'w', where w' is uniform among odd classes
  and independent of u'. So v(D) = 2 with a uniform unit class.
- v(u) ≥ 2 (probability ¼): D = 16ab with a, b independent Haar.

In units of 1/144:

| class of D (Q_2^×/Q_2^×2) | 1 | 5 | −1 | 3 | 2, 6, −2, −6 (each) |
|---|---|---|---|---|---|
| probability × 144 | 50 | 50 | 14 | 14 | 4 |

The class-1 entry is μ(Ē_{Z_2}) = 50/144 = 25/72. The exact box counts mod
2^11 bracket every entry (V6).

## BIA-22 — Counting equivalence versus relational distinguishability

**Status: PROVED.**

(a) **Witness.** (1, 2) ∈ Ē for Z_2[i], with N = i and m = −i (an edge of the
Gaussian relation of ICA-I). (1, 2) ∉ Ē for Z_2[√2]: D = −4, and −1 is not a
square in Q_2(√2). The depth-12 residue images agree: (1, 2) is present for
Z_2[i] and absent for Z_2[√2] (V7).

(b) **Rational trace.** For a quadratic extension K = Q_2(√d), a nonzero
a ∈ Q_2 is a square in K iff a ∈ Q_2^×2 ∪ dQ_2^×2. By BIA-21, the trace

    Ē_K ∩ Z_2^2 = {(x, y) ∈ Z_2^2 : D ∈ {0} ∪ Q_2^×2 ∪ dQ_2^×2}

is therefore determined by, and determines, the square class of d. So the trace
separates all seven quadratic extensions of Q_2, including the six ramified
ones, which are counting-equivalent (BIA-19). By (e) of BIA-21 the trace
measures are:

| K | (q, e) | μ(Ē_K ∩ Z_2^2) |
|---|---|---|
| Q_2 itself | (2, 1) | 25/72 |
| Q_2(i), Q_2(√3) | (2, 2) | 4/9 |
| Q_2(√2), Q_2(√−2), Q_2(√6), Q_2(√−6) | (2, 2) | 3/8 |
| Q_2(√5) (unramified) | (4, 1) | 25/36 |

So among counting-equivalent ramified fields, the trace measure is 4/9 when d
is a unit and 3/8 when v(d) is odd.

(c) **Odd residue characteristic.** For p odd and K = Q_p(√d):

- If K is ramified, the trace measure on Z_p^2 is
  (p^2+1)/(2(p+1)^2) + p/(p+1)^2 = 1/2.
- If K is unramified, it is (p^2+1)/(p+1)^2.

For Q_3(√3) this gives 1/2 and for Q_3(i) it gives 5/8; box enumeration mod 3^7
brackets both (V9). Z_3[√3] is counting-equivalent to Z_3 (BIA-19), yet its
trace has measure 1/2 against 5/16 for Z_3.

(d) **Finite-precision note.** In the |x|, |y| ≤ 12 comparison, every pair in
the exact criterion lies in the depth-12 image. The 6 (Z_2[i]) and 10
(Z_2[√2]) pairs that are in the depth-12 image but outside the criterion all
have v_π(D) ≥ 12, so the image cannot resolve them at that depth. No unresolved
conflict remains (V7).

**Scope.** Identical counting information does not imply identical relational
structure over the common coordinates Z_2^2. Whether (O, Ē_O) for Z_2[i] and
Z_2[√2] are isomorphic as abstract relations is not settled (BIA-O6). Such an
isomorphism would have to forget the ring and the Z_2-coordinates.

## Remark — local admissibility everywhere is not a global edge

For integers x, y, the pair lies in Ē_{Z_p} for every prime p iff D is a
rational square (0 included):

- v_p(D) is even for every p, so |D| = k^2.
- −1 is not a square in Q_3, so D > 0 or D = 0.

This condition does not imply an integer edge. For (6, 25), D = 25. The label
quadratic 6t^2 − 13t + 6 has roots 3/2 and 2/3, with m = 4 and m = 9. So (6, 25)
is admissible in every Z_p, but no integer label realises it (V8).

---

## Open problems

- **BIA-O2** (from v001; next release). Asymptotics of the binary ancestry count
  H(2^k).
- **BIA-O6.** Are (Z_2[i], Ē) and (Z_2[√2], Ē) isomorphic as abstract
  relations, or as relations with Haar measure (a measure-preserving
  homeomorphism carrying one relation onto the other)? BIA-22 rules out an
  isomorphism compatible with the Z_2-coordinates.
- **BIA-O7.** Higher refinement invariants. The finite images of Ē_O at depth n
  carry more than their size, for example the distribution of primitive
  directions by fibre size, or the image under coordinate permutations. Which of
  these separate counting-equivalent rings without using a common subfield?
- **BIA-O3′** (v002) is closed by BIA-21.
- **BIA-O5** (v002) is closed by BIA-19.
