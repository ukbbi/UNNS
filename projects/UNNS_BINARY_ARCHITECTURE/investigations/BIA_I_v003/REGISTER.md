# BIA-I v003 — Theorem and evidence register

**Finite refinement, ramification visibility and structural distinguishability**

Setting as in v002. $`K`$ is a non-archimedean local field of characteristic 0 with
ring of integers $`O`$, uniformiser $`\pi`$, residue field $`F_{q}`$, normalised valuation $`v`$
$`(v(\pi ) = 1)`$, and Haar measure $`\mu`$ with $`\mu (O) = 1`$. Throughout this release
$`e = v(2)`$, so $`e = 0`$ when $`q`$ is odd (see CORRECTIONS.md, item 4). The map and the
completed relation are

```math
\Phi (m, N) = (mN, m(N+1)^{2}), \qquad \bar{E}_{O} = \Phi (O \times O).
```

For $`n \ge 1`$ write $`A_{n}(O)`$ for the number of residue pairs in the reduction of $`\bar{E}_{O}`$
modulo $`\pi^{n}`$, which is $`\vert \Phi ((O/\pi^{n})^{2}) \vert`$. Numbering continues from v002 (BIA-10 to
BIA-15). v001 and v002 are frozen.

---

## BIA-16 — Primitive-direction decomposition of residue images

**Status: PROVED.**

Every nonzero $`(x, y) \in \bar{E}_{O}`$ has a unique form $`(x, y) = \pi^{g} (x', y')`$ with
$`g = \min (v(x), v(y))`$ and $`(x', y')`$ primitive. Exactly one of two direction types
occurs:

| type | parameters | primitive pair | direction coordinate |
|---|---|---|---|
| ascending | $`N \in \pi O`$ | $`y'`$ unit, $`x' \in \pi O`$ | $`t = x'/y' = N/(N+1)^{2} \in \pi O`$ |
| unit-label | $`N \in O^{\times}`$ | $`x'`$ unit | $`r = y'/x' = (N+1)^{2}/N \in O`$ |

The map $`N \mapsto N/(N+1)^{2}`$ is a bijection of $`\pi O`$ onto itself (Hensel: its derivative
$`(1-N)/(N+1)^{3}`$ is a unit on $`\pi O`$). $`\bar{E}_{O}`$ is invariant under $`(x, y) \mapsto (cx, cy)`$ for
every $`c \in O`$. Therefore, for $`1 \le \ell = n - g \le n`$, the residues modulo $`\pi^{n}`$ with
minimum valuation exactly $`g`$ are the pairs $`\pi^{g} u\cdot (t, 1)`$ and $`\pi^{g} u\cdot (1, r)`$, where
$`u`$ runs over $`(O/\pi^\ell )^{\times}`$. Here $`t`$ runs over $`\pi O/\pi^\ell`$, and $`r`$ runs over the residues
$`mod \pi^\ell`$ attained by $`r(N)`$ on $`O^{\times}`$. The two types are disjoint, because $`x'`$ is a
nonunit in the first and a unit in the second. All pairs with $`g \ge n`$ reduce to
$`(0, 0)`$. Hence

```math
A_{n} = 1 + \sum_{\ell =1..n} (q-1) q^{\ell -1} (q^{\ell -1} + S_\ell ),
```

where $`S_\ell = \vert \{r(N) \bmod \pi^\ell : N \in O^{\times}\} \vert`$.

## BIA-17 — Exact finite fibre classification of the reciprocal label

**Status: PROVED.**

(a) $`r(N) - r(M) = (N-M)(NM-1)/(NM)`$ for $`N, M \in O^{\times}`$. So $`r(M) \equiv r(N) \bmod \pi^\ell`$
if and only if $`v(N-M) + v(NM-1) \ge \ell`$.

(b) Let $`d = v(N^{2} - 1) \in \{0, 1, \ldots , \infty \}`$. The fibre of $`r`$ through $`N`$, read modulo
$`\pi^\ell`$, consists of

```math
\begin{aligned}
& F_\ell (d) = q^{\lfloor \ell /2\rfloor} \qquad \text{ residue } classes \qquad \text{ if } \ell \le 2d (\text{ one } disc around N), \\
& F_\ell (d) = 2 q^{d} \qquad \text{ residue } classes \qquad \text{ if } \ell > 2d (discs around N \text{ and } 1/N).
\end{aligned}
```

Proof. Write $`M = N + \delta`$ with $`a = v(\delta )`$. Then $`NM - 1 = (N^{2} - 1) + N\delta`$.

- If $`\ell > 2d`$, the solutions are $`v(M - N) \ge \ell - d`$ and $`v(M - 1/N) \ge \ell - d`$. Each
  disc holds $`q^{d}`$ classes. The two discs are disjoint, since
  $`v(N - 1/N) = d < \ell - d`$. Any other $`M`$ has $`v(N-M) + v(NM-1) < \ell`$: for $`a < d`$ the
  sum is $`2a`$, and for $`d < a < \ell - d`$ it is $`a + d`$.
- If $`\ell \le 2d`$, the condition is exactly $`a \ge \lceil \ell /2\rceil`$. For $`a < \lceil \ell /2\rceil \le d`$ the sum
  is $`2a < \ell`$.

(c) $`T_{j} = \mu \{N \in O^{\times} : v(N^{2}-1) \ge j\}`$ is given by

```math
T_{0} = 1 - 1/q; \qquad T_{j} = q^{-\lceil j/2\rceil} (1 \le j \le 2e); \qquad T_{j} = 2 q^{-(j-e)} (j > 2e).
```

Proof. Write $`a = v(N-1)`$. For $`a < e, v(N+1) = a`$; for $`a > e, v(N+1) = e`$. Two
consequences follow:

- For $`j \le 2e`$ the condition is $`a \ge \lceil j/2\rceil`$.
- For $`j > 2e`$ it is $`v(N-1) \ge j-e`$ or $`v(N+1) \ge j-e`$. These two sets are disjoint,
  since both valuations exceeding $`e`$ would force $`v(2) > e`$.

For odd $`q`$ the formula holds with $`e = 0`$.

## BIA-18 — Universal finite residue-image counting theorem

**Status: PROVED.** With $`h = \lceil \ell /2\rceil`$,

```math
S_\ell = \sum_{d=0..h-1} q^\ell (T_{d} - T_{d+1}) / (2 q^{d}) + q^{h} T_{h},
```

and $`A_{n}`$ is given by BIA-16. The first sum counts classes with $`\ell > 2d`$, each of
which lies in a fibre of $`2q^{d}`$ classes. The last term counts the classes with
$`d \ge h`$, which lie in fibres of $`q^{\lfloor \ell /2\rfloor} = q^{\ell -h}`$ classes.

Evidence:

- The formula reproduces all 51 exhaustive counts of v002
  (residue_images_local_fields.csv), with odd rings read at $`e = 0`$. (V1)
- v003 adds 87 direct $`\pi\text{-depth}`$ enumerations over Eisenstein or unramified bases,
  all equal to the formula (results/pi_depth_enumeration.csv; V2). They cover
  $`\mathbb{Z}_{2}, \mathbb{Z}_{2}[i]`$ (basis $`1, i-1`$), $`\mathbb{Z}_{2}[\sqrt{2}]`$, $`\mathbb{Z}_{2}[\sqrt[3]{2}]`$ and $`\mathbb{Z}_{2}[2^{1/4}]`$ to depth 12–13,
  and $`\mathbb{Z}_{3}, \mathbb{Z}_{3}[\sqrt{3}], \mathbb{Z}_{5}[\sqrt{5}]`$ and the unramified $`\mathbb{Z}_{3}[i] (q = 9)`$.
- $`A_{n}/q^{2n}`$ decreases to the v002 closed-form measure for every $`(q, e)`$ tested
  (V4).

Selected values:

| $`(q, e)`$ | $`A_{12}`$ | $`A_{14}`$ | $`A_{16}`$ | $`A_{24}`$ |
|---|---|---|---|---|
| $`(2, 1)`$ | 5,837,233 | 93,254,065 | 1,491,497,393 | 97,734,415,380,913 |
| $`(2, 2)`$ | 5,994,017 | 95,630,881 | 1,528,968,737 | 100,177,823,020,577 |

The full tables are in results/formula_counts.csv.

## BIA-19 — Counting equivalence

**Status: PROVED (corollary of BIA-18).** $`A_{n}(O)`$ depends only on $`(q, e)`$ for
every $`n`$. In particular:

- $`\mathbb{Z}_{2}[i]`$ and $`\mathbb{Z}_{2}[\sqrt{2}] (q = 2, e = 2)`$ have identical residue-image counts at every
  depth. This resolves v002 BIA-O5 affirmatively.
- In odd residue characteristic the counts depend on $`q`$ alone, so ramification
  is invisible to counting. $`\mathbb{Z}_{3}[\sqrt{3}]`$ has the counts of $`\mathbb{Z}_{3}`$ and $`\mathbb{Z}_{5}[\sqrt{5}]`$ those of
  $`\mathbb{Z}_{5}`$ (verified directly, V2). The measures agree as well (v002 BIA-11).
- In residue characteristic 2, counting sees exactly the pair $`(q, e)`$. For
  example, all six ramified quadratic extensions of $`\mathbb{Q}_{2}`$ are counting-equivalent.

## BIA-20 — Ramification visibility threshold

**Status: PROVED.** Let $`1 \le e_{1} < e_{2}`$ and fix $`q`$, a power of 2. Then

```math
\begin{aligned}
& A_{n}(q, e_{1}) = A_{n}(q, e_{2}) \text{ for } n \le 4 e_{1}, \\
& A_{4e_{1}+1}(q, e_{1}) - A_{4e_{1}+1}(q, e_{2}) = (q-1) q^{5e_{1}} / 2.
\end{aligned}
```

Proof.

1. $`T_{j}(e_{1}) = T_{j}(e_{2})`$ for $`j \le 2e_{1}`$, while
   $`T_{2e_{1}+1}(e_{1}) - T_{2e_{1}+1}(e_{2}) = 2q^{-(e_{1}+1)} - q^{-(e_{1}+1)} = q^{-(e_{1}+1)}`$.
2. $`S_\ell`$ uses $`T_{0}`$, …, $`T_{h}`$ with $`h = \lceil \ell /2\rceil`$, so $`S_\ell`$ agrees for $`\ell \le 4e_{1}`$.
3. At $`\ell = 4e_{1}+1`$ we have $`h = 2e_{1}+1`$. The coefficient of $`T_{h}`$ in $`S_\ell`$ is
   $`q^{h} - q^{\ell -h+1}/2 = q^{h}/2`$, so $`\Delta S = q^{e_{1}}/2`$.
4. Multiplying by $`(q-1)q^{\ell -1}`$ gives the stated difference.

Evidence: V3 checks $`q \in \{2, 4, 8, 16\}`$ and $`1 \le e_{1} < e_{2} \le 7`$. The direct
enumerations show the threshold at depth $`5 (\mathbb{Z}_{2}: 433; \mathbb{Z}_{2}[i], \mathbb{Z}_{2}[\sqrt{2}]: 417)`$,
at depth $`9 (e = 2: 95{,}777; e = 3, 4: 95{,}265)`$ and at depth $`13`$ (e = 3: 24,036,385;
$`e = 4`$: 24,020,001).

**Remark (sign reversal).** At the threshold the less ramified ring has more
residue classes, although the limiting measure increases with $`e`$ (v002 BIA-13).
For $`q = 2`$, $`e = 1`$ against $`e = 2`$:

- At depth 5 the counts are $`433 > 417`$.
- At depth 9 they are $`92{,}593 < 95{,}777`$.

The first visible effect of ramification therefore points against its
asymptotic effect.

## BIA-21 — Discriminant-square theorem (general admissibility criterion)

**Status: PROVED.** For every $`O`$ and all x, $`y \in O`$,

```math
(x, y) \in \bar{E}_{O} \qquad \iff \qquad D(x, y) = y(y - 4x) \text{ is a square in } K \text{(0 included)}.
```

Proof.

$`(\Rightarrow ) D(\Phi (m, N)) = m^{2} (N+1)^{2} ((N+1)^{2} - 4N) = (m(N^{2} - 1))^{2}`$.

$`(\Leftarrow )`$ The axes are trivial: $`(0, y) = \Phi (y, 0)`$ and $`(x, 0) = \Phi (-x, -1)`$. For
x, $`y \ne 0`$, consider the label quadratic

```math
x t^{2} - (y - 2x) t + x = 0.
```

Its discriminant is $`D`$, so if $`D`$ is a square it has roots t1, $`t_{2} \in K^{\times}`$ with
$`t_{1}\cdot t_{2} = 1`$. Every root satisfies $`x(t+1)^{2} = yt`$. Choose a root $`N = t`$ with
$`v(t) \ge 0`$, and put $`m = x/t`$. If $`v(t) = 0`$ then $`m \in O`$. If $`v(t) > 0`$ then
$`v(t+1) = 0`$, so $`v(m) = v(x) - v(t) = v(y) \ge 0`$. In both cases
$`\Phi (m, N) = (x, x(t+1)^{2}/t) = (x, y)`$.

Consequences:

(a) **Unification.** This one criterion contains the $`\mathbb{Z}_{2}`$ valuation criterion
(v001 BIA-05), the odd-q criterion (v002 BIA-12) and the dyadic classification
proposed in the review. V5 finds 0 disagreements with the v001 and v002
criteria over $`3 \times 601^{2}`$ pairs.

(b) **One-variable form.** For $`y \ne 0`$, write $`D = y^{2} (1 - 4\tau )`$ with $`\tau = x/y`$.
Then $`(x, y) \in \bar{E}_{O}`$ exactly when $`y = 0`$ or $`1 - 4\tau \in K^{2}`$. If $`v(x) > v(y)`$, then
$`v(4\tau ) \ge 2e + 1`$, so $`1 - 4\tau \equiv 1 \bmod 4\pi`$ is a square: every such pair is an edge.
In general, membership depends only on the class of $`D`$ in $`K^{\times}/K^{\times 2}`$. This group
has 4 elements for odd $`q`$ and $`4q^{e}`$ elements in the dyadic case. A unit is a
square if and only if it is a square modulo $`\pi^{2e+1}`$, so membership is decided
at finite precision whenever $`v(D) < \infty`$.

(c) **Linear-algebraic form.** $`\bar{E}_{O} = L^{-1}\{(u, w) : uw \in K^{2}\}`$ with
$`L(x, y) = (y, y - 4x)`$.

(d) **Third derivation of the odd measure.** For odd $`q, L`$ is an
O-automorphism of $`O^{2}`$ (det 4 is a unit), so $`\mu (\bar{E}_{O}) = P(uw \in K^{2})`$ for
independent Haar $`u, w \in O`$. The parity of $`v`$ is even with probability $`q/(q+1)`$,
and the residue character is a fair coin independent of it. Hence

```math
\mu = \tfrac12 [(q/(q+1))^{2} + (1/(q+1))^{2}] = (q^{2}+1)/(2(q+1)^{2}),
```

which agrees with v002 BIA-11.

(e) **Fourth derivation of 25/72 and the square-class law of $`D`$ on $`\mathbb{Z}_{2}^{2}`$.**
Put $`u = y`$ and $`w = y - 4x`$, and split on $`v(u)`$:

- $`v(u) = 0`$ (probability $`\tfrac12`$): $`D \equiv 1 - 4xu \bmod 8`$ is $`\equiv 1`$ or 5, each with
  probability $`\tfrac12`$.
- $`v(u) = 1`$ (probability $`\tfrac14`$): $`D = 4u'w'`$, where $`w'`$ is uniform among odd classes
  and independent of $`u'`$. So $`v(D) = 2`$ with a uniform unit class.
- $`v(u) \ge 2`$ (probability $`\tfrac14`$): $`D = 16ab`$ with $`a, b`$ independent Haar.

In units of 1/144:

| class of $`D (\mathbb{Q}_{2}^{\times}/\mathbb{Q}_{2}^{\times 2})`$ | 1 | 5 | $`-1`$ | 3 | 2, 6, $`-2, -6`$ (each) |
|---|---|---|---|---|---|
| probability $`\times 144`$ | 50 | 50 | 14 | 14 | 4 |

The class-1 entry is $`\mu (\bar{E}_{\mathbb{Z}_2}) = 50/144 = 25/72`$. The exact box counts mod
$`2^{11}`$ bracket every entry (V6).

## BIA-22 — Counting equivalence versus relational distinguishability

**Status: PROVED.**

(a) **Witness.** $`(1, 2) \in \bar{E}`$ for $`\mathbb{Z}_{2}[i]`$, with $`N = i`$ and $`m = -i`$ (an edge of the
Gaussian relation of ICA-I). $`(1, 2) \notin \bar{E}`$ for $`\mathbb{Z}_{2}[\sqrt{2}]`$: $`D = -4`$, and $`-1`$ is not a
square in $`\mathbb{Q}_{2}(\sqrt{2})`$. The depth-12 residue images agree: $`(1, 2)`$ is present for
$`\mathbb{Z}_{2}[i]`$ and absent for $`\mathbb{Z}_{2}[\sqrt{2}] (V7)`$.

(b) **Rational trace.** For a quadratic extension $`K = \mathbb{Q}_{2}(\sqrt{d})`$, a nonzero
$`a \in \mathbb{Q}_{2}`$ is a square in $`K`$ iff $`a \in \mathbb{Q}_{2}^{\times 2} \cup d\mathbb{Q}_{2}^{\times 2}`$. By BIA-21, the trace

```math
\bar{E}_{K} \cap \mathbb{Z}_{2}^{2} = \{(x, y) \in \mathbb{Z}_{2}^{2} : D \in \{0\} \cup \mathbb{Q}_{2}^{\times 2} \cup d\mathbb{Q}_{2}^{\times 2}\}
```

is therefore determined by, and determines, the square class of $`d`$. So the trace
separates all seven quadratic extensions of $`\mathbb{Q}_{2}`$, including the six ramified
ones, which are counting-equivalent (BIA-19). By (e) of BIA-21 the trace
measures are:

| $`K`$ | $`(q, e)`$ | $`\mu (\bar{E}_{K} \cap \mathbb{Z}_{2}^{2})`$ |
|---|---|---|
| $`\mathbb{Q}_{2}`$ itself | $`(2, 1)`$ | 25/72 |
| $`\mathbb{Q}_{2}(i), \mathbb{Q}_{2}(\sqrt{3})`$ | $`(2, 2)`$ | 4/9 |
| $`\mathbb{Q}_{2}(\sqrt{2}), \mathbb{Q}_{2}(\surd -2), \mathbb{Q}_{2}(\sqrt{6}), \mathbb{Q}_{2}(\surd -6)`$ | $`(2, 2)`$ | 3/8 |
| $`\mathbb{Q}_{2}(\sqrt{5})`$ (unramified) | $`(4, 1)`$ | 25/36 |

So among counting-equivalent ramified fields, the trace measure is 4/9 when $`d`$
is a unit and 3/8 when $`v(d)`$ is odd.

(c) **Odd residue characteristic.** For $`p`$ odd and $`K = \mathbb{Q}_{p}(\sqrt{d})`$:

- If $`K`$ is ramified, the trace measure on $`\mathbb{Z}_{p}^{2}`$ is
  $`(p^{2}+1)/(2(p+1)^{2}) + p/(p+1)^{2} = 1/2`$.
- If $`K`$ is unramified, it is $`(p^{2}+1)/(p+1)^{2}`$.

For $`\mathbb{Q}_{3}(\sqrt{3})`$ this gives 1/2 and for $`\mathbb{Q}_{3}(i)`$ it gives 5/8; box enumeration $`\bmod 3^{7}`$
brackets both (V9). $`\mathbb{Z}_{3}[\sqrt{3}]`$ is counting-equivalent to $`\mathbb{Z}_{3}`$ (BIA-19), yet its
trace has measure 1/2 against 5/16 for $`\mathbb{Z}_{3}`$.

(d) **Finite-precision note.** In the (x), $`\vert y \vert \le 12`$ comparison, every pair in
the exact criterion lies in the depth-12 image. The $`6 (\mathbb{Z}_{2}[i])`$ and 10
$`(\mathbb{Z}_{2}[\sqrt{2}])`$ pairs that are in the depth-12 image but outside the criterion all
have $`v_{\pi}(D) \ge 12`$, so the image cannot resolve them at that depth. No unresolved
conflict remains (V7).

**Scope.** Identical counting information does not imply identical relational
structure over the common coordinates $`\mathbb{Z}_{2}^{2}`$. Whether $`(O, \bar{E}_{O})`$ for $`\mathbb{Z}_{2}[i]`$ and
$`\mathbb{Z}_{2}[\sqrt{2}]`$ are isomorphic as abstract relations is not settled (BIA-O6). Such an
isomorphism would have to forget the ring and the $`\mathbb{Z}_{2}\text{-coordinates}`$.

## Remark — local admissibility everywhere is not a global edge

For integers x, $`y`$, the pair lies in $`\bar{E}_{\mathbb{Z}_p}`$ for every prime $`p`$ iff $`D`$ is a
rational square (0 included):

- $`v_{p}(D)`$ is even for every $`p`$, so $`\vert D \vert = k^{2}`$.
- $`-1`$ is not a square in $`\mathbb{Q}_{3}`$, so $`D > 0`$ or $`D = 0`$.

This condition does not imply an integer edge. For $`(6, 25)`$, $`D = 25`$. The label
quadratic $`6t^{2} - 13t + 6`$ has roots 3/2 and 2/3, with $`m = 4`$ and $`m = 9`$. So $`(6, 25)`$
is admissible in every $`\mathbb{Z}_{p}`$, but no integer label realises it (V8).

---

## Open problems

- **BIA-O2** (from v001; next release). Asymptotics of the binary ancestry count
  $`H(2^{k})`$.
- **BIA-O6.** Are $`(\mathbb{Z}_{2}[i], \bar{E})`$ and $`(\mathbb{Z}_{2}[\sqrt{2}], \bar{E})`$ isomorphic as abstract
  relations, or as relations with Haar measure (a measure-preserving
  homeomorphism carrying one relation onto the other)? BIA-22 rules out an
  isomorphism compatible with the $`\mathbb{Z}_{2}\text{-coordinates}`$.
- **BIA-O7.** Higher refinement invariants. The finite images of $`\bar{E}_{O}`$ at depth $`n`$
  carry more than their size, for example the distribution of primitive
  directions by fibre size, or the image under coordinate permutations. Which of
  these separate counting-equivalent rings without using a common subfield?
- **BIA-O3′** (v002) is closed by BIA-21.
- **BIA-O5** (v002) is closed by BIA-19.
