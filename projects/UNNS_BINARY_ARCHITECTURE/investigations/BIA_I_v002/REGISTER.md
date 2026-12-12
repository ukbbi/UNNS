# BIA-I v002 — Theorem and evidence register

**Local-field nesting, ramification and universal accessibility**

Setting. $`K`$ is a non-archimedean local field of characteristic 0 with ring of
integers $`O`$, uniformiser $`\pi`$, residue field $`F_{q}`$, normalised valuation $`v (v(\pi ) = 1)`$,
absolute value $`\vert a \vert = q^{-v(a)}`$, and Haar measure $`\mu`$ with $`\mu (O) = 1`$. The ramification
index of 2 is $`e = v(2)`$ (so $`e = 0`$ when $`q`$ is odd). The completed nesting map and
relation are

```math
\Phi (m, N) = (mN, m(N+1)^{2}), \qquad \bar{E}_{O} = \Phi (O \times O).
```

When $`O = \mathbb{Z}_{2}`$ this is the closure $`\bar{E}`$ of BIA-I v001 (BIA-04). The same compactness
argument identifies $`\bar{E}_{O}`$ with the closure of any parameter set dense in $`O \times O`$, in
particular of the positive-integer relation in $`\mathbb{Z}_{p}`$ and of the Gaussian relation of
ICA-I in $`\mathbb{Z}_{2}[i]`$ (BIA-15). Numbering continues from v001 (BIA-01 to BIA-09, frozen).

---

## BIA-10 — Jacobian, critical locus and fibre classification

**Status: PROVED.**

(a) $`\det D\Phi (m, N) = m(N^{2} - 1)`$. The critical locus is $`\{m = 0\} \cup \{N = 1\} \cup \{N = -1\}`$,
with critical values the origin, the fold line $`\{y = 4x\} (N = 1)`$ and the axis $`\{y = 0\}`$
($`N = -1`$).

(b) For $`(x, y) \in \bar{E}_{O}`$ the parameter fibre $`\Phi^{-1}(x, y)`$ is:

| point | fibre |
|---|---|
| $`x \ne 0`$, $`y \notin \{0, 4x\}`$, label not a unit | one point |
| $`x \ne 0`$, $`y \notin \{0, 4x\}`$, label a unit | two points $`(x/N, N), (xN, 1/N)`$, exchanged by $`\iota`$ |
| $`y = 4x \ne 0`$ | one point, $`N = 1`$ (double root: fold) |
| $`x \ne 0`$, $`y = 0`$ | one point, $`(m, N) = (-x, -1)`$ |
| x = 0, $`y \ne 0`$ | one point, $`(m, N) = (y, 0)`$ |
| $`(0, 0)`$ | $`\{0\} \times O`$, infinite |

Here $`\iota (m, N) = (mN^{2}, N^{-1})`$ is an analytic involution of $`O \times O^{\times}`$ whose fixed points
are exactly $`N = \pm 1`$, and $`\Phi \circ \iota = \Phi`$ (v001 BIA-07, now in every O).

*Proof.* (a) $`\det [[N, m], [(N+1)^{2}, 2m(N+1)]] = m(N+1)(2N - N - 1)`$. (b) For $`x \ne 0`$
the labels are the roots in $`O`$ of $`x t^{2} - (y - 2x) t + x = 0`$ with $`v(t) \le v(x)`$
(v001 BIA-03/07). Their product is 1. A nonunit root has its partner outside $`O`$. A
unit root has its partner in $`O`$ with $`v = 0 \le v(x)`$. The roots coincide iff
$`(y - 2x)^{2} = 4x^{2}`$, i.e. $`y = 4x`$ (root 1) or $`y = 0`$ (root -1; then $`m = -x`$). The cases
x = 0 follow from $`mN = 0`$. QED.

*Verification:* V1 (identity at 6 561 integer points; degree $`\le 3`$ in each variable),
V2 (fibre sizes in $`\mathbb{Z}_{2}, \mathbb{Z}_{3}, \mathbb{Z}_{5}`$ on 2 436 integer points).

## BIA-11 — Image-measure formula

**Status: PROVED.**

```math
\mu (\bar{E}_{O}) = (q/(q+1)) \cdot [ 1/q + (1/2) I_{O} ], \qquad I_{O} = \int_{O^\times} \vert N^{2} - 1\vert dN.
```

*Proof.* Let $`U = \{(m, N) : m \ne 0, N^{2} \ne 1\}`$. Its complement and $`\Phi (O^{2} \setminus U)`$ have
measure zero by BIA-10(a), because the critical values form a finite union of lines.
Put $`U_{0} = U \cap (O \times \pi O)`$ and $`U_{1} = U \cap (O \times O^{\times})`$. By BIA-10(b), $`\Phi`$ is injective on $`U_{0}`$.
On $`U_{1}`$ it is exactly two-to-one, with fibres the orbits of the fixed-point-free
involution $`\iota`$. The images $`\Phi (U_{0})`$ and $`\Phi (U_{1})`$ are disjoint, because a point has
either a nonunit label or unit labels, never both.

On $`U, \Phi`$ is an analytic map with nonvanishing Jacobian. By the p-adic inverse
function theorem, $`U`$ is a countable disjoint union of compact open balls on each of
which $`\Phi`$ is an analytic isomorphism onto an open set. By the change-of-variables
formula for such isomorphisms (Igusa), $`\mu (\Phi (A)) = \int_{A} \vert \det D\Phi \vert`$ for every
measurable $`A \subset U`$ on which $`\Phi`$ is injective. This gives $`\mu (\Phi (U_{0})) = \int_{U_0} \vert m \vert \vert N^{2}-1 \vert`$.

Choose a measurable fundamental domain $`D \subset U_{1}`$ for $`\iota`$. One choice is the set where
the digit sequence of $`N`$ precedes that of $`1/N`$ lexicographically. Then $`U_{1} = D \sqcup \iota (D)`$,
$`\Phi (D) = \Phi (U_{1})`$, and $`\Phi`$ is injective on $`D`$. Differentiating $`\Phi \circ \iota = \Phi`$ gives
$`\vert \det D\Phi (\iota a) \vert \vert \det D\iota (a) \vert = \vert \det D\Phi (a) \vert`$. Hence $`\int_{\iota (D)} \vert \det D\Phi \vert = \int_{D} \vert \det D\Phi \vert`$,
and $`\mu (\Phi (U_{1})) = (1/2) \int_{U_1} \vert m \vert \vert N^{2} - 1 \vert`$.

Finally, $`\int_{O} \vert m \vert dm = \sum_{k} (1 - 1/q) q^{-2k} = q/(q+1)`$. For $`N \in \pi O, \vert N^{2} - 1 \vert = 1`$ and
$`\mu (\pi O) = 1/q`$. QED.

*Cross-checks:* for $`O = \mathbb{Z}_{2}`$ the formula returns 25/72, the value v001 derived
independently from the valuation criterion. For odd $`q`$ it agrees with the second
derivation of BIA-12.

## BIA-12 — Odd residue characteristic: classification and measure

**Status: PROVED (two independent derivations of the measure).**

Let $`q`$ be odd, and let x, $`y \in O`$ be nonzero with $`a = v(x)`$, $`b = v(y)`$.

| region | $`(x, y) \in \bar{E}_{O}`$ iff |
|---|---|
| $`a > b`$ | always |
| $`a = b`$ | $`1 - 4x/y`$ is a square in $`K`$ (0 allowed) |
| $`a < b`$ | $`b - a = 2c`$ is even and $`-\bar{\tau}`$ is a nonzero square in $`F_{q}`$, where $`\tau = \pi^{2c} x/y`$ |

The axes lie in $`\bar{E}_{O}`$. Moreover

```math
\mu (\bar{E}_{O}) = (q^{2} + 1) / (2 (q + 1)^{2}),
```

which depends only on $`q`$.

*Proof of the classification.* As in v001 BIA-05, $`(x, y) \in \bar{E}_{O}`$ iff
$`w^{2} - w + t = 0 (t = x/y)`$ has a root $`w \in K`$ with $`v(w) \le 0`$ and $`-2v(w) \le b`$.
$`(a > b)`$ Hensel at $`w \equiv 1`$ applies, since $`f'(1) = 1`$.
$`(a = b)`$ Any root has $`v(w) = 0`$, because $`v(w) < 0`$ is impossible against $`v(t) = 0`$. A
root exists iff the discriminant $`1 - 4t`$ is a square in $`K`$. Such roots are integral
units, since their product $`t`$ is a unit.
$`(a < b)`$ The Newton polygon forces $`v(w) = -(b - a)/2`$, so $`b - a = 2c`$. With $`w = z/\pi^{c}`$,
$`z^{2} - \pi^{c} z + \tau = 0`$, whose discriminant $`\pi^{2c} - 4\tau`$ is a unit congruent to $`-4\tau`$. It is
a square iff $`-\bar{\tau}`$ is a square in $`F_{q}`$, by Hensel, since 2 is a unit. The bound
$`2c \le b`$ is automatic.

*Derivation 1 (Jacobian).* $`I_{O} = (q-3)/q + 2/(q(q+1))`$, because the classes of $`+1`$ and
-1 are distinct and each contributes $`(1/q) \cdot E\vert \pi O\text{-uniform} \vert = 1/(q(q+1))`$. Substitute
into BIA-11.

*Derivation 2 (classification).* $`P(a > b) = P(a < b) = 1/(q+1)`$ and
$`P(a = b) = (q-1)/(q+1)`$. Given $`a = b, s = 1 - 4t`$ is uniform on $`O`$ minus the class of 1.
Squares in $`O`$ have measure $`q/(2(q+1))`$, and the class of 1 consists of squares, so the
conditional probability is $`(q^{2} - 2q - 2)/(2(q+1)(q-1))`$. Given $`a < b`$, an even gap
has probability $`1/(q+1)`$ in total, and $`-\bar{\tau}`$ is a square with probability 1/2. The sum
is $`1/(q+1) + (q^{2}-2q-2)/(2(q+1)^{2}) + 1/(2(q+1)^{2}) = (q^{2}+1)/(2(q+1)^{2})`$. QED.

| $`q`$ | 3 | 5 | 7 | 11 | 13 | 17 | $`\to \infty`$ |
|---|---|---|---|---|---|---|---|
| $`\mu`$ | 5/16 | 13/36 | 25/64 | 61/144 | 85/196 | 145/324 | 1/2 |

*Verification:* soundness of the criterion on $`\Phi (m, N), \vert m \vert , \vert N \vert \le 60`$, for
$`p = 3`$, 5, 7, 11 (14 641 points each, 0 failures). The criterion agrees with an
independent residue solver on $`1 \le x, y \le 27 \bmod 3^{8}`$ and $`1 \le x, y \le 25 \bmod 5^{5}`$
(V4). Derivation 2 is evaluated with bracketed residue counts (V5). The unit
integral is bracketed by class enumeration (V3).

## BIA-13 — Residue characteristic 2: the measure is a function of $`(q, e)`$

**Status: PROVED.**

Let $`q = 2^{f}`$ and $`e = v(2) \ge 1`$. Then

```math
\begin{aligned}
& \mu (\bar{E}_{O}) = (q + E) / (2(q + 1)), \\
& E = (1 - q^{3-3e}) / (q^{2} + q + 1) + q^{1-3e} (q - 1)/(q + 1).
\end{aligned}
```

The measure depends only on $`q`$ and $`e`$. It is strictly increasing in $`e`$, with limit
$`(q^{2} + 1)/(2(q^{2} + q + 1))`$.

*Proof.* In characteristic 2, $`N^{2} - 1 \equiv (N - 1)^{2} \pmod{\pi}`$, so only $`N \equiv 1 \pmod{\pi}`$
gives $`\vert N^{2} - 1 \vert < 1`$. Write $`N = 1 + s`$ with $`s \in \pi O`$ uniform and $`k = v(s)`$. Then
$`N + 1 = s + 2`$ with $`v(2) = e`$, so:

- $`k < e`$: $`\vert N^{2}-1 \vert = q^{-2k}`$;
- $`k > e`$: $`\vert N^{2}-1 \vert = q^{-(k+e)}`$;
- $`k = e`$: with $`s = \pi^{e} u`$ and $`2 = \pi^{e} \varepsilon , \vert s + 2 \vert = q^{-e} \vert u + \varepsilon \vert`$, and
  $`E\vert u + \varepsilon \vert = (q-2)/(q-1) + 1/((q-1)(q+1))`$.

Summing with $`P(k) = (1 - 1/q) q^{-(k-1)}`$ gives $`E = E[\vert N^{2} - 1 \vert \mid N \equiv 1]`$, in the closed
form above. Then $`I_{O} = (q-2)/q + E/q`$, and BIA-11 gives $`\mu`$. Monotonicity: with
$`A = q^{-3e}`$, $`dE/dA = -q(q^{2}+1)/((q^{2}+q+1)(q+1)) < 0`$, and A decreases in $`e`$. QED.

| $`(q, e)`$ | example | $`\mu`$ | decimal |
|---|---|---|---|
| $`(2, 1)`$ | $`\mathbb{Z}_{2}`$ | 25/72 | 0.347222 |
| $`(2, 2)`$ | $`\mathbb{Z}_{2}[i], \mathbb{Z}_{2}[\sqrt{2}]`$ | 205/576 | 0.355903 |
| $`(2, 3)`$ | $`\mathbb{Z}_{2}[\sqrt[3]{2}]`$ | 1645/4608 | 0.356988 |
| $`(2, \infty )`$ | limit | 5/14 | 0.357143 |
| $`(4, 1)`$ | $`\mathbb{Z}_{2}[\omega ]`$ | 323/800 | 0.403750 |
| $`(8, 1)`$ | unramified, degree 3 | 4615/10368 | 0.445120 |

Binary exceptionalism has an exact source here. In residue characteristic 2 the
critical labels $`+1`$ and -1 coincide $`mod \pi`$. The odd formula, evaluated at $`q = 2`$,
would give 5/18. The true value 25/72 measures the separation $`v(2) = e`$ between the
two critical labels. Among the measures listed, $`\mathbb{Z}_{3}`$ has the smallest $`(5/16 < 25/72)`$.

*Verification:* V3 brackets $`I_{O}`$ by direct enumeration of unit classes in $`\mathbb{Z}_{2}`$
$`\pmod{2^{12}}, \mathbb{Z}_{2}[i]`$ and $`\mathbb{Z}_{2}[\sqrt{2}] \pmod{2^{6}}, \mathbb{Z}_{2}[\omega ]`$ and $`\mathbb{Z}_{2}[\sqrt[3]{2}] \pmod{2^{4}}`$. All brackets
contain the series values (for example $`[0.0677080, 0.0677085] \ni 13/192`$). V7 checks
the special values and monotonicity for $`e \le 12`$.

## BIA-14 — Universal accessibility without the collapse vertex

**Status: PROVED.**

For every $`O`$ and all nonzero x, $`y \in O`$ there is a nonzero $`z`$ with $`x \to z \to y`$ in $`\bar{E}_{O}`$.
The directed diameter of $`\bar{E}_{O}`$ restricted to nonzero states is exactly 2.

*Proof.* Take the unit label $`N = \pi^{c} - 1`$ and $`z = x(N+1)^{2}/N = x \pi^{2c}/N`$. Then
$`(x, z) = \Phi (x/N, N)`$, and $`v(z) = v(x) + 2c`$. Choose $`c`$ with $`v(z) > v(y)`$. The
descending region lies in $`\bar{E}_{O}`$ (Hensel at $`w \equiv 1`$, as in BIA-12), so $`z \to y`$.

A nonzero non-edge exists. Take $`a = b`$ and $`t = x/y`$ a unit with no root of
$`w^{2} - w + \bar{t}`$ in $`F_{q}`$: a quadratic nonresidue class of $`1 - 4\bar{t}`$ when $`q`$ is odd, or
$`Tr(\bar{t}) = 1`$ when $`q`$ is even. Any root would be a unit and would reduce to such a
root. For example, $`(1, 1)`$ is not an edge in $`\mathbb{Z}_{2}`$ or $`\mathbb{Z}_{3}`$. QED.

The equal-valuation band is the only obstruction to direct edges between generic
states. Every route passes through a state of strictly larger valuation, so the
accessibility mechanism is transport in depth, not passage through 0.

*Verification:* constructive paths for 4 000 random pairs in $`\mathbb{Z}_{2}, \mathbb{Z}_{3}, \mathbb{Z}_{5}, \mathbb{Z}_{7}`$
(run). V8 checks, using v001's independent $`\mathbb{Z}_{2}`$ criterion, 3 000 pairs and the
non-edges $`(1, 1)`$ in $`\mathbb{Z}_{2}`$ and $`\mathbb{Z}_{3}`$.

## BIA-15 — The Gaussian dyadic completion of the ICA-I relation

**Status: PROVED.**

The ICA-I elementary relation $`\{\Phi (m, N) : m \in Z[i] \setminus \{0\}, N \in Z[i] \setminus \{0, -1\}\}`$ is
dense in $`\mathbb{Z}_{2}[i] \times \mathbb{Z}_{2}[i]`$. Its closure is therefore $`\Phi (\mathbb{Z}_{2}[i]^{2})`$, with

```math
\mu = 205/576, \qquad 205/576 - 25/72 = 5/576.
```

Since $`q = 2`$ and $`e = 2`$ for $`\mathbb{Z}_{2}[i]`$, this follows from BIA-04's compactness argument
and BIA-13. The value is shared with $`\mathbb{Z}_{2}[\sqrt{2}]`$ (same $`q`$ and e). The completed measure
detects the ramification of 2, not the Gaussian structure as such. Through $`k = 6`$
$`(\pi\text{-depth} 12)`$ the two rings also have identical residue-image counts.

*Finite evidence (VERIFIED-EXACT upper bounds):* residue-image classes of
$`\Phi ((Z[i]/2^{k})^{2})`$ for $`k = 1..6`$ are 9, 113, 1 569, 24 097, 378 401, 5 994 017.
Their densities decrease to 0.357271 at $`k = 6`$, which is above $`205/576 = 0.355903`$.

## Residue-image evidence (all rings)

Densities $`\vert \Phi ((O/p^{k})^{2}) \vert / \vert O/p^{k} \vert^{2}`$ are exact, nonincreasing upper bounds for
$`\mu (\bar{E}_{O})`$. The deepest computed level for each ring:

| ring | $`(q, e)`$ | level | density | $`\mu`$ |
|---|---|---|---|---|
| $`\mathbb{Z}_{2}`$ | $`(2, 1)`$ | $`2^{12}`$ | 0.347926 | 0.347222 |
| $`\mathbb{Z}_{3}`$ | $`(3, 0)`$ | $`3^{8}`$ | 0.312710 | 0.312500 |
| $`\mathbb{Z}_{5}`$ | $`(5, 0)`$ | $`5^{5}`$ | 0.361662 | 0.361111 |
| $`\mathbb{Z}_{7}`$ | $`(7, 0)`$ | $`7^{4}`$ | 0.391132 | 0.390625 |
| $`\mathbb{Z}_{2}[i]`$ | $`(2, 2)`$ | $`2^{6}`$ | 0.357271 | 0.355903 |
| $`\mathbb{Z}_{2}[\sqrt{2}]`$ | $`(2, 2)`$ | $`2^{6}`$ | 0.357271 | 0.355903 |
| $`\mathbb{Z}_{2}[\omega ]`$ | $`(4, 1)`$ | $`2^{6}`$ | 0.405002 | 0.403750 |
| $`\mathbb{Z}_{2}[\sqrt[3]{2}]`$ | $`(2, 3)`$ | $`2^{4}`$ | 0.358461 | 0.356988 |

The $`\mathbb{Z}_{2}`$ counts reproduce v001 exactly (V6).

## Open problems

- **BIA-O3′** (narrows v001 BIA-O3). The explicit valuation classification of $`\bar{E}_{O}`$ in
  ramified dyadic fields $`(e \ge 2)`$, generalising v001 BIA-05.
- **BIA-O5.** Whether $`\mathbb{Z}_{2}[i]`$ and $`\mathbb{Z}_{2}[\sqrt{2}]`$ have identical residue-image counts at every
  level, and which invariant of $`O`$ determines the finite counts.
- **BIA-O2** (from v001) is unchanged. It is reserved for a dedicated release on
  history asymptotics.
