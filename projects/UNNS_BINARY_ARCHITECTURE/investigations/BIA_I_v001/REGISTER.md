# BIA-I v001 — Theorem and evidence register

**Binary nesting laws and the 2-adic completion of the nesting relation**

Notation. The nesting map is T_N(s) = s(N+1)^2/N, defined for positive integers
s, N with N | s. Writing s = mN gives T_N(s) = m(N+1)^2, so the elementary edge
relation is

    E = { (mN, m(N+1)^2) : m, N >= 1 },        Phi(m, N) = (mN, m(N+1)^2).

v = v_2 is the 2-adic valuation, odd(n) = n / 2^v(n), and Z_2 the ring of 2-adic
integers with normalised Haar measure mu. Binary words are written most
significant digit first, with 1^j for j repeated ones. Status labels: PROVED,
PROVED (inherited specialization), VERIFIED-EXACT (finite exhaustive
computation), COMPUTED (exact finite data, no general claim), OPEN.

---

## BIA-01 — Binary grammar of the powers-of-two fibre

**Status: PROVED (inherited specialization of SIB-I v001 SIB-03).**

The edges into 10^k (= 2^k) are exactly

    1^j 0^(k-2j)  --label 1^j-->  1 0^k,        1 <= j <= floor(k/2).

The predecessor's binary word is the label's word followed by k-2j zeros. The
fibre contains exactly one predecessor of each popcount 1, ..., floor(k/2).

*Proof.* SIB-03 gives predecessors 2^(k-2j)(2^j - 1) with labels 2^j - 1. The word
of 2^j - 1 is 1^j, and multiplication by 2^(k-2j) appends k-2j zeros. QED.

More generally, an edge has a Mersenne label N = 2^j - 1 iff the target is
the cofactor shifted by 2j digits: s = q(2^j - 1) = (q << j) - q and
y = q << 2j. Indeed y = m(N+1)^2 equals m·2^(2j) iff N+1 = 2^j.

*Verification:* run, k <= 64 (1 024 fibre rows); verifier V3; Mersenne shift law
on all 674 777 edges with target <= 2^20.

## BIA-02 — Trailing-zero transport law

**Status: PROVED.**

For every edge s --N--> y,

    v(y) - v(s) = 2 v(N+1) - v(N),        odd(y) = odd(m) · odd(N+1)^2.

Consequently, with exactly one of N, N+1 odd:

- an odd label raises the number of trailing zeros by 2v(N+1) >= 2. The rise is
  exactly 2 iff N ≡ 1 (mod 4);
- an even label lowers it by exactly v(N);
- an odd target has only even-labelled incoming edges, each with v(s) = v(N).

The binary parity of the label therefore fixes the direction of trailing-zero
transport, and its 2-adic size fixes the distance.

*Proof.* v(s) = v(m) + v(N) and v(y) = v(m) + 2v(N+1); subtract. The odd-part
identity is multiplicativity of odd(·). QED.

*Verification:* every edge with target <= 2^20 (forward generation, 674 777 edges,
0 failures); backward generation <= 2^16 (verifier V1, 41 896 edges, 0 failures).
Histogram in results/edge_valuation_histogram.csv.

## BIA-03 — Discriminant invariant and label recovery from endpoints

**Status: PROVED.**

For every edge s --N--> y,

    y(y - 4s) = ( s(N^2 - 1)/N )^2 = ( m(N^2 - 1) )^2,

and N is a root of s t^2 - (y - 2s) t + s = 0, whose two roots are N and 1/N.
Over the positive integers, s --> y is an edge iff D = y(y - 4s) is a perfect
square and N = (y - 2s + sqrt(D))/(2s) is a positive integer dividing s. The
label is then uniquely determined by the endpoints.

*Proof.* Substitute s = mN, y = m(N+1)^2: y - 4s = m(N-1)^2 and y(y-4s) =
m^2(N+1)^2(N-1)^2. The quadratic is s(N+1)^2 = yN rearranged. Its roots have
product 1. Conversely, a positive integer root N dividing s gives y = s(N+1)^2/N =
T_N(s). The only positive integer root is the one >= 1. QED.

*Verification:* all edges <= 2^20 (run); both roots, N and 1/N, checked in exact
rationals on all edges <= 2^16 (V1).

## BIA-04 — The 2-adic closure of the nesting relation

**Status: PROVED.**

    closure of E in Z_2^2  =  Phi(Z_2^2) = { (mN, m(N+1)^2) : m, N in Z_2 }.

*Proof.* Phi is polynomial, hence continuous on the compact space Z_2^2. Its image
is compact, hence closed, and contains E. The positive integers are dense in Z_2,
so pairs of positive integers are dense in Z_2^2, and E is dense in Phi(Z_2^2).
QED.

Write Ē for this set. It is the binary completion of the nesting relation: every
point of Ē is a limit of integer edges, with labels converging in Z_2.

## BIA-05 — Explicit valuation criterion for Ē

**Status: PROVED.**

Both coordinate axes lie in Ē: (0, y) = Phi(y, 0) and (x, 0) = Phi(-x, -1).
For x, y nonzero, put a = v(x), b = v(y), and when b - a = 2c is even and
positive, τ = 2^(2c) x / y = odd(x)/odd(y), a 2-adic unit. Then (x, y) ∈ Ē iff
one of the following holds:

| region | condition | labels realising it |
|---|---|---|
| descending, a > b | always | even N |
| diagonal, a = b | never | — |
| ascending, b - a odd | never | — |
| ascending, b - a = 2 | 1 - τ is a square in Z_2 (0 allowed) | N ≡ 1 (mod 4) |
| ascending, b - a = 4 | τ ≡ 3 (mod 8) | v(N+1) = 2 |
| ascending, b - a = 2c >= 6 | τ ≡ 7 (mod 8) | v(N+1) = c |

*Proof.* Let x, y ≠ 0. A preimage (m, N) has u = N+1 ≠ 0, m = y/u^2 and
y(u - 1) = x u^2. With w = 1/u and t = x/y, the point lies in Ē iff
w^2 - w + t = 0 has a root w ∈ Q_2 with v(w) <= 0 and -2v(w) <= b. Then
u = 1/w, N = u - 1 and m = y w^2 all lie in Z_2, and Phi(m, N) = (x, y).

(i) a > b: t ∈ 2Z_2, f(w) = w^2 - w + t has f(1) ≡ 0 and f'(1) = 1 (mod 2). By
Hensel's lemma there is a unit root w ≡ 1. The conditions hold, and N = 1/w - 1 is
even.
(ii) a = b: t is a unit. A root with v(w) < 0 would have v(w^2) < min(v(w), 0),
which is impossible. A root in Z_2 would reduce to a root of w^2 + w + 1 over F_2,
and there is none.
(iii) a < b, k = b - a: a root with v(w) >= 0 would give v(w^2 - w) >= 0 > -k.
So v(w) < 0, v(w^2 - w) = 2v(w) = -k, and k = 2c is even with v(w) = -c. The bound
2c <= b holds automatically. Put w = z/2^c with z a unit. Then
(z - 2^(c-1))^2 = 2^(2c-2) - τ.
For c = 1: (z-1)^2 = 1 - τ ∈ 2Z_2. Every square root of 1 - τ lies in 2Z_2, so
z = 1 + root is a unit. A root exists iff 1 - τ is a square.
For c = 2: 4 - τ is a unit, and it is a unit square iff 4 - τ ≡ 1 (mod 8), i.e.
τ ≡ 3 (mod 8). Then z - 2 is a unit and so is z.
For c >= 3: 2^(2c-2) - τ ≡ -τ (mod 16), so it is a unit square iff τ ≡ 7 (mod 8).
The label column follows from v(N+1) = v(u) = c. QED.

*Verification:* soundness on all Phi(m, N), |m|, |N| <= 96 (37 249 points, 0
failures). The criterion was also compared with an independent residue solver mod
2^15 on all 1 <= x, y <= 32 (V5): 1 024/1 024 agree.

## BIA-06 — Haar measure of the binary completion

**Status: PROVED.**

    mu(Ē) = 25/72.

The descending region {v(x) > v(y)} has measure 1/3 and lies entirely in Ē. The
diagonal region {v(x) = v(y)} has measure 1/3 and meets Ē only in the measure-zero
axes. The ascending region {v(x) < v(y)} has measure 1/3 and contributes 1/72.
Equivalently, the even-label image Phi(Z_2 × 2Z_2) fills its region completely,
while the unit-label image Phi(Z_2 × Z_2^×) occupies 1/24 of the ascending region.

*Proof.* The valuations a, b are independent with P(v = i) = 2^-(i+1). Their odd
parts are independent and Haar-uniform on units. P(a = b) = 1/3, so P(a > b) =
P(a < b) = 1/3, and P(b - a = k) = 2^-k/3. Given b - a = 2c, τ is uniform on
the units.
For c = 1: 1 - τ is uniform on 2Z_2. The squares in 2Z_2 are the disjoint union
over j >= 1 of 4^j(1 + 8Z_2), of measure sum 4^-j/8 = 1/24, so the conditional
probability is (1/24)/(1/2) = 1/12.
For c >= 2: the conditional probability is 1/4.
Ascending contribution: (1/3)[(1/4)(1/12) + sum_{c>=2} 4^-c (1/4)] =
(1/3)(1/48 + 1/48) = 1/72. Total 1/3 + 1/72 = 25/72. QED.

*Finite evidence (VERIFIED-EXACT):* the number of residue classes mod 2^r met by
Ē equals |Phi((Z/2^r)^2)|. These counts are exhaustive for r <= 12 and give
nonincreasing upper bounds for mu(Ē):

| r | 1 | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| classes | 3 | 9 | 113 | 1 585 | 23 473 | 367 025 | 5 837 233 |
| density | 0.7500 | 0.5625 | 0.4414 | 0.3870 | 0.3582 | 0.3500 | 0.3479 |

25/72 = 0.34722…. The verifier recomputes r <= 10 by a separate set construction
(V4). It also rederives 25/72 from an exact series, with the c = 1 probability
bracketed by unit-class counts mod 2^16 (V7).

## BIA-07 — Label inversion duality in the completion

**Status: PROVED.**

For every m ∈ Z_2 and every unit N ∈ Z_2^×,

    Phi(m, N) = Phi(m N^2, N^-1).

For x ≠ 0 and (x, y) ∈ Ē, the parameter fibre of Phi over (x, y) is
{(x/N, N) : N a root of x t^2 - (y - 2x) t + x = 0 in Z_2 with v(N) <= v(x)}.
It has two points exactly when the label is a unit other than ±1. In that case the
two labels are N and 1/N.

Over the positive integers, an odd label N >= 3 has the 2-adic twin label 1/N,
which is not an integer. The uniqueness of labels in BIA-03 is archimedean: it
selects the root >= 1. The binary completion has no such selection and carries the
involution N <-> 1/N on all unit-labelled edges. Even labels have no twin, because
1/N ∉ Z_2.

*Proof.* (mN^2)(1/N) = mN and mN^2(1 + 1/N)^2 = m(N+1)^2. The fibre statement is
BIA-03's quadratic read in Z_2, with m = x/N ∈ Z_2 iff v(N) <= v(x). The roots have
product 1, so both lie in Z_2 iff both are units. QED.

*Verification:* exact rational identity for odd |N| <= 61, |m| <= 25 (V6), and
mod 2^64 for odd |N| <= 201 (run).

## BIA-08 — Collapse vertex and the loss of finite ancestry

**Status: PROVED.**

(a) (0, y) ∈ Ē and (x, 0) ∈ Ē for all x, y ∈ Z_2, including the loop (0, 0). Hence
any x reaches any y in at most two completed edges, x -> 0 -> y.
(b) Avoiding 0: every y ≠ 0 has an infinite backward history with constant label
-2 and nonzero states,

    ... -> (-2)^h y -> ... -> 4y -> -2y -> y,

because Phi(z, -2) = (-2z, z). The states converge 2-adically to 0.

Over the positive integers, T_N(s) >= 4s bounds every history into x by
floor(log_4 x) steps (SIB-I SIB-02). That finiteness is an archimedean law: it has
no counterpart in the binary completion, where ancestry is infinite at every point.
Its replacement is BIA-02, which describes how trailing zeros are transported
along edges.

*Verification:* identities checked exactly (V6) and mod 2^64 (run).

## BIA-09 — Representational and generative complexity separate in both directions

**Status: PROVED; exact counts COMPUTED.**

Let R(x) be the incoming fibre size and H(x) the number of nonempty histories into
x (source, ordered label word), as in SIB-I.

(a) Binary weight 1, unbounded generative complexity: popcount(2^k) = 1 while
H(2^k) >= R(2^k) = floor(k/2).
(b) Large binary weight, zero generative complexity: for every n >= 2, more than
0.0162 · 2^n integers in [1, 2^n) are squarefree with popcount >= ceil(n/2).
Squarefree integers have R = H = 0.

*Proof of (b).* The complement map x -> 2^n - 1 - x sends popcount w to n - w, so
at least 2^(n-1) integers in [0, 2^n) have popcount >= ceil(n/2). At most
2^n sum_p p^-2 <= 2^n (1/4 + (π^2/8 - 1)) < 0.4838 · 2^n are divisible by a square
of a prime. QED.

*Exact data (COMPUTED; independently VERIFIED-EXACT for k <= 18 by forward
dynamic programming, V2):* results/power_history_totals.csv lists H(2^k) for
k <= 48. Examples: H(2^12) = 90, H(2^24) = 51 012, H(2^36) = 101 903 046,
H(2^48) = 384 381 292 066. For k >= 36 the values satisfy log_2 H(2^k) - k ∈
[-9.56, -9.39]. This is consistent with H(2^k) growing like a constant multiple of
2^k, but the asymptotic law is not established (OPEN, BIA-O2). The reverse
census (n <= 22) has observed fraction >= 0.340, above the proved bound.

## Inherited results restated in binary (not new)

- SIB-I v002 V2-01: the first different-content common-source merger among powers
  of two is at 2^12 = 1 0^12, with histories
  110 -> 110001 -> 111000000 -> 1 0^12 (labels 110, 111, 111) and
  110 -> 100000 -> 10010000 -> 1100000000 -> 1 0^12 (labels 11, 10, 11, 11).
  Every 2^k, k >= 12, admits such a merger (left shift by k - 12).
- FIELD-I v010 T60 (at most one prime carries infinitely often in the eventual
  regime) is recorded as the control: the survivor need not be 2. Binary
  organisation is not assumed to be privileged.

## Open problems

- **BIA-O1.** The p-adic closure and its Haar measure for odd p. For odd p the
  diagonal case changes, because w^2 - w + t can have roots mod p.
- **BIA-O2.** The asymptotic law of H(2^k)/2^k.
- **BIA-O3.** The Gaussian dyadic completion: the closure of the Gaussian nesting
  relation of ICA-I in Z_2[i]^2, and its comparison with BIA-05/06.
- **BIA-O4.** Which history invariants of the integer architecture (merger onset,
  label multisets, ancestry depth) admit continuous extensions to Ē once the
  collapse vertex is excluded.
