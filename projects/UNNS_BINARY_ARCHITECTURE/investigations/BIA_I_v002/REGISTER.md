# BIA-I v002 — Theorem and evidence register

**Local-field nesting, ramification and universal accessibility**

Setting. K is a non-archimedean local field of characteristic 0 with ring of
integers O, uniformiser π, residue field F_q, normalised valuation v (v(π) = 1),
absolute value |a| = q^-v(a), and Haar measure μ with μ(O) = 1. The ramification
index of 2 is e = v(2) (so e = 0 when q is odd). The completed nesting map and
relation are

    Phi(m, N) = (mN, m(N+1)^2),        Ē_O = Phi(O x O).

When O = Z_2 this is the closure Ē of BIA-I v001 (BIA-04). The same compactness
argument identifies Ē_O with the closure of any parameter set dense in O × O, in
particular of the positive-integer relation in Z_p and of the Gaussian relation of
ICA-I in Z_2[i] (BIA-15). Numbering continues from v001 (BIA-01 to BIA-09, frozen).

---

## BIA-10 — Jacobian, critical locus and fibre classification

**Status: PROVED.**

(a) det DPhi(m, N) = m(N^2 - 1). The critical locus is {m = 0} ∪ {N = 1} ∪ {N = -1},
with critical values the origin, the fold line {y = 4x} (N = 1) and the axis {y = 0}
(N = -1).

(b) For (x, y) ∈ Ē_O the parameter fibre Phi^-1(x, y) is:

| point | fibre |
|---|---|
| x ≠ 0, y ∉ {0, 4x}, label not a unit | one point |
| x ≠ 0, y ∉ {0, 4x}, label a unit | two points (x/N, N), (xN, 1/N), exchanged by ι |
| y = 4x ≠ 0 | one point, N = 1 (double root: fold) |
| x ≠ 0, y = 0 | one point, (m, N) = (-x, -1) |
| x = 0, y ≠ 0 | one point, (m, N) = (y, 0) |
| (0, 0) | {0} × O, infinite |

Here ι(m, N) = (mN^2, N^-1) is an analytic involution of O × O^× whose fixed points
are exactly N = ±1, and Phi ∘ ι = Phi (v001 BIA-07, now in every O).

*Proof.* (a) det [[N, m], [(N+1)^2, 2m(N+1)]] = m(N+1)(2N - N - 1). (b) For x ≠ 0
the labels are the roots in O of x t^2 - (y - 2x) t + x = 0 with v(t) <= v(x)
(v001 BIA-03/07). Their product is 1. A nonunit root has its partner outside O. A
unit root has its partner in O with v = 0 <= v(x). The roots coincide iff
(y - 2x)^2 = 4x^2, i.e. y = 4x (root 1) or y = 0 (root -1; then m = -x). The cases
x = 0 follow from mN = 0. QED.

*Verification:* V1 (identity at 6 561 integer points; degree <= 3 in each variable),
V2 (fibre sizes in Z_2, Z_3, Z_5 on 2 436 integer points).

## BIA-11 — Image-measure formula

**Status: PROVED.**

    μ(Ē_O) = (q/(q+1)) · [ 1/q + (1/2) I_O ],        I_O = ∫_{O^×} |N^2 - 1| dN.

*Proof.* Let U = {(m, N) : m ≠ 0, N^2 ≠ 1}. Its complement and Phi(O^2 \ U) have
measure zero by BIA-10(a), because the critical values form a finite union of lines.
Put U_0 = U ∩ (O × πO) and U_1 = U ∩ (O × O^×). By BIA-10(b), Phi is injective on U_0.
On U_1 it is exactly two-to-one, with fibres the orbits of the fixed-point-free
involution ι. The images Phi(U_0) and Phi(U_1) are disjoint, because a point has
either a nonunit label or unit labels, never both.

On U, Phi is an analytic map with nonvanishing Jacobian. By the p-adic inverse
function theorem, U is a countable disjoint union of compact open balls on each of
which Phi is an analytic isomorphism onto an open set. By the change-of-variables
formula for such isomorphisms (Igusa), μ(Phi(A)) = ∫_A |det DPhi| for every
measurable A ⊂ U on which Phi is injective. This gives μ(Phi(U_0)) = ∫_{U_0} |m| |N^2-1|.

Choose a measurable fundamental domain D ⊂ U_1 for ι. One choice is the set where
the digit sequence of N precedes that of 1/N lexicographically. Then U_1 = D ⊔ ι(D),
Phi(D) = Phi(U_1), and Phi is injective on D. Differentiating Phi ∘ ι = Phi gives
|det DPhi(ι a)| |det Dι(a)| = |det DPhi(a)|. Hence ∫_{ι(D)} |det DPhi| = ∫_D |det DPhi|,
and μ(Phi(U_1)) = (1/2) ∫_{U_1} |m| |N^2 - 1|.

Finally, ∫_O |m| dm = sum_k (1 - 1/q) q^-2k = q/(q+1). For N ∈ πO, |N^2 - 1| = 1 and
μ(πO) = 1/q. QED.

*Cross-checks:* for O = Z_2 the formula returns 25/72, the value v001 derived
independently from the valuation criterion. For odd q it agrees with the second
derivation of BIA-12.

## BIA-12 — Odd residue characteristic: classification and measure

**Status: PROVED (two independent derivations of the measure).**

Let q be odd, and let x, y ∈ O be nonzero with a = v(x), b = v(y).

| region | (x, y) ∈ Ē_O iff |
|---|---|
| a > b | always |
| a = b | 1 - 4x/y is a square in K (0 allowed) |
| a < b | b - a = 2c is even and -τ̄ is a nonzero square in F_q, where τ = π^2c x/y |

The axes lie in Ē_O. Moreover

    μ(Ē_O) = (q^2 + 1) / (2 (q + 1)^2),

which depends only on q.

*Proof of the classification.* As in v001 BIA-05, (x, y) ∈ Ē_O iff
w^2 - w + t = 0 (t = x/y) has a root w ∈ K with v(w) <= 0 and -2v(w) <= b.
(a > b) Hensel at w ≡ 1 applies, since f'(1) = 1.
(a = b) Any root has v(w) = 0, because v(w) < 0 is impossible against v(t) = 0. A
root exists iff the discriminant 1 - 4t is a square in K. Such roots are integral
units, since their product t is a unit.
(a < b) The Newton polygon forces v(w) = -(b - a)/2, so b - a = 2c. With w = z/π^c,
z^2 - π^c z + τ = 0, whose discriminant π^2c - 4τ is a unit congruent to -4τ. It is
a square iff -τ̄ is a square in F_q, by Hensel, since 2 is a unit. The bound
2c <= b is automatic.

*Derivation 1 (Jacobian).* I_O = (q-3)/q + 2/(q(q+1)), because the classes of +1 and
-1 are distinct and each contributes (1/q) · E|πO-uniform| = 1/(q(q+1)). Substitute
into BIA-11.

*Derivation 2 (classification).* P(a > b) = P(a < b) = 1/(q+1) and
P(a = b) = (q-1)/(q+1). Given a = b, s = 1 - 4t is uniform on O minus the class of 1.
Squares in O have measure q/(2(q+1)), and the class of 1 consists of squares, so the
conditional probability is (q^2 - 2q - 2)/(2(q+1)(q-1)). Given a < b, an even gap
has probability 1/(q+1) in total, and -τ̄ is a square with probability 1/2. The sum
is 1/(q+1) + (q^2-2q-2)/(2(q+1)^2) + 1/(2(q+1)^2) = (q^2+1)/(2(q+1)^2). QED.

| q | 3 | 5 | 7 | 11 | 13 | 17 | → ∞ |
|---|---|---|---|---|---|---|---|
| μ | 5/16 | 13/36 | 25/64 | 61/144 | 85/196 | 145/324 | 1/2 |

*Verification:* soundness of the criterion on Phi(m, N), |m|, |N| <= 60, for
p = 3, 5, 7, 11 (14 641 points each, 0 failures). The criterion agrees with an
independent residue solver on 1 <= x, y <= 27 mod 3^8 and 1 <= x, y <= 25 mod 5^5
(V4). Derivation 2 is evaluated with bracketed residue counts (V5). The unit
integral is bracketed by class enumeration (V3).

## BIA-13 — Residue characteristic 2: the measure is a function of (q, e)

**Status: PROVED.**

Let q = 2^f and e = v(2) >= 1. Then

    μ(Ē_O) = (q + E) / (2(q + 1)),
    E = (1 - q^(3-3e)) / (q^2 + q + 1) + q^(1-3e) (q - 1)/(q + 1).

The measure depends only on q and e. It is strictly increasing in e, with limit
(q^2 + 1)/(2(q^2 + q + 1)).

*Proof.* In characteristic 2, N^2 - 1 ≡ (N - 1)^2 (mod π), so only N ≡ 1 (mod π)
gives |N^2 - 1| < 1. Write N = 1 + s with s ∈ πO uniform and k = v(s). Then
N + 1 = s + 2 with v(2) = e, so:

- k < e: |N^2-1| = q^-2k;
- k > e: |N^2-1| = q^-(k+e);
- k = e: with s = π^e u and 2 = π^e ε, |s + 2| = q^-e |u + ε|, and
  E|u + ε| = (q-2)/(q-1) + 1/((q-1)(q+1)).

Summing with P(k) = (1 - 1/q) q^-(k-1) gives E = E[|N^2 - 1| | N ≡ 1], in the closed
form above. Then I_O = (q-2)/q + E/q, and BIA-11 gives μ. Monotonicity: with
A = q^-3e, dE/dA = -q(q^2+1)/((q^2+q+1)(q+1)) < 0, and A decreases in e. QED.

| (q, e) | example | μ | decimal |
|---|---|---|---|
| (2, 1) | Z_2 | 25/72 | 0.347222 |
| (2, 2) | Z_2[i], Z_2[√2] | 205/576 | 0.355903 |
| (2, 3) | Z_2[∛2] | 1645/4608 | 0.356988 |
| (2, ∞) | limit | 5/14 | 0.357143 |
| (4, 1) | Z_2[ω] | 323/800 | 0.403750 |
| (8, 1) | unramified, degree 3 | 4615/10368 | 0.445120 |

Binary exceptionalism has an exact source here. In residue characteristic 2 the
critical labels +1 and -1 coincide mod π. The odd formula, evaluated at q = 2,
would give 5/18. The true value 25/72 measures the separation v(2) = e between the
two critical labels. Among the measures listed, Z_3 has the smallest (5/16 < 25/72).

*Verification:* V3 brackets I_O by direct enumeration of unit classes in Z_2
(mod 2^12), Z_2[i] and Z_2[√2] (mod 2^6), Z_2[ω] and Z_2[∛2] (mod 2^4). All brackets
contain the series values (for example [0.0677080, 0.0677085] ∋ 13/192). V7 checks
the special values and monotonicity for e <= 12.

## BIA-14 — Universal accessibility without the collapse vertex

**Status: PROVED.**

For every O and all nonzero x, y ∈ O there is a nonzero z with x → z → y in Ē_O.
The directed diameter of Ē_O restricted to nonzero states is exactly 2.

*Proof.* Take the unit label N = π^c - 1 and z = x(N+1)^2/N = x π^2c/N. Then
(x, z) = Phi(x/N, N), and v(z) = v(x) + 2c. Choose c with v(z) > v(y). The
descending region lies in Ē_O (Hensel at w ≡ 1, as in BIA-12), so z → y.

A nonzero non-edge exists. Take a = b and t = x/y a unit with no root of
w^2 - w + t̄ in F_q: a quadratic nonresidue class of 1 - 4t̄ when q is odd, or
Tr(t̄) = 1 when q is even. Any root would be a unit and would reduce to such a
root. For example, (1, 1) is not an edge in Z_2 or Z_3. QED.

The equal-valuation band is the only obstruction to direct edges between generic
states. Every route passes through a state of strictly larger valuation, so the
accessibility mechanism is transport in depth, not passage through 0.

*Verification:* constructive paths for 4 000 random pairs in Z_2, Z_3, Z_5, Z_7
(run). V8 checks, using v001's independent Z_2 criterion, 3 000 pairs and the
non-edges (1, 1) in Z_2 and Z_3.

## BIA-15 — The Gaussian dyadic completion of the ICA-I relation

**Status: PROVED.**

The ICA-I elementary relation {Phi(m, N) : m ∈ Z[i] \ {0}, N ∈ Z[i] \ {0, -1}} is
dense in Z_2[i] × Z_2[i]. Its closure is therefore Phi(Z_2[i]^2), with

    μ = 205/576,        205/576 - 25/72 = 5/576.

Since q = 2 and e = 2 for Z_2[i], this follows from BIA-04's compactness argument
and BIA-13. The value is shared with Z_2[√2] (same q and e). The completed measure
detects the ramification of 2, not the Gaussian structure as such. Through k = 6
(π-depth 12) the two rings also have identical residue-image counts.

*Finite evidence (VERIFIED-EXACT upper bounds):* residue-image classes of
Phi((Z[i]/2^k)^2) for k = 1..6 are 9, 113, 1 569, 24 097, 378 401, 5 994 017.
Their densities decrease to 0.357271 at k = 6, which is above 205/576 = 0.355903.

## Residue-image evidence (all rings)

Densities |Phi((O/p^k)^2)| / |O/p^k|^2 are exact, nonincreasing upper bounds for
μ(Ē_O). The deepest computed level for each ring:

| ring | (q, e) | level | density | μ |
|---|---|---|---|---|
| Z_2 | (2, 1) | 2^12 | 0.347926 | 0.347222 |
| Z_3 | (3, 0) | 3^8 | 0.312710 | 0.312500 |
| Z_5 | (5, 0) | 5^5 | 0.361662 | 0.361111 |
| Z_7 | (7, 0) | 7^4 | 0.391132 | 0.390625 |
| Z_2[i] | (2, 2) | 2^6 | 0.357271 | 0.355903 |
| Z_2[√2] | (2, 2) | 2^6 | 0.357271 | 0.355903 |
| Z_2[ω] | (4, 1) | 2^6 | 0.405002 | 0.403750 |
| Z_2[∛2] | (2, 3) | 2^4 | 0.358461 | 0.356988 |

The Z_2 counts reproduce v001 exactly (V6).

## Open problems

- **BIA-O3′** (narrows v001 BIA-O3). The explicit valuation classification of Ē_O in
  ramified dyadic fields (e >= 2), generalising v001 BIA-05.
- **BIA-O5.** Whether Z_2[i] and Z_2[√2] have identical residue-image counts at every
  level, and which invariant of O determines the finite counts.
- **BIA-O2** (from v001) is unchanged. It is reserved for a dedicated release on
  history asymptotics.
