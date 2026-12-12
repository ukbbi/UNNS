# BIA-I v005 — Theorem and evidence register

**Binary ancestry entropy and the existence of generative growth rates**

Setting as in v004. For a positive integer x, $`A_{x,\ell}`$ is the number of backward
histories $`x = x_{0} \leftarrow x_{1} \leftarrow \ldots \leftarrow x_\ell`$ of length exactly $`\ell`$. Each step is
$`x_{i+1} = x_{i} (d-1)/d^{2}`$ with $`d \ge 2`$ and $`d^{2} \mid x_{i}`$. A history is determined by its
state sequence, since distinct $`d`$ give distinct predecessors (v004). Then:

- $`F(x) = \sum_\ell A_{x,\ell} = 1 + H(x)`$.
- On powers of two, $`A_{k,\ell} = A_{2^k,\ell}, F_{k} = F(2^{k})`$ and $`P_{k} = \max_\ell A_{k,\ell}`$.
- Each step divides the state by at least 4, so $`A_{k,\ell} = 0`$ for $`\ell > \lfloor k/2\rfloor`$.

Numbering continues from v004 (BIA-23 to BIA-29). v001 to v004 are frozen. This
release resolves the existence part of v004 BIA-O8.

---

## BIA-30 — Homogeneous concatenation of fixed-length histories

**Status: PROVED.** For all positive integers x, $`y`$ and all $`\ell , r \ge 0`$,

```math
A_{xy, \ell +r} \ge A_{x,\ell} \cdot A_{y,r}.
```

Proof. If $`d^{2} \mid z`$ then $`d^{2} \mid cz`$, and $`(cz)(d-1)/d^{2} = c\cdot (z(d-1)/d^{2})`$. So
multiplying every state of a history by a positive integer $`c`$ gives a history.
Given $`x = x_{0} \leftarrow \ldots \leftarrow x_\ell = a`$ and $`y = y_{0} \leftarrow \ldots \leftarrow y_{r} = b`$, the sequence

```math
xy = y x_{0} \leftarrow \ldots \leftarrow y x_\ell = a y_{0} \leftarrow a y_{1} \leftarrow \ldots \leftarrow a y_{r} = ab
```

is a history of xy of length $`\ell + r`$. For fixed $`(\ell , r)`$ the map is injective. The
first $`\ell + 1`$ states divided by $`y`$ return the first history. $`a = x_\ell`$ is then known,
and the remaining states divided by a return the second.

The powers-of-two case $`(x = 2^{k}, y = 2^{m})`$ is the form proposed in the review. V2
checks the general statement on 1,080 cases $`(x, y < 2000, \ell , r \le 2)`$: every
concatenation is admissible and the map is injective.

## BIA-31 — Supermultiplicativity of ancestry layers

**Status: PROVED.** For all $`k, m \ge 0`$ and $`n \ge 0`$,

```math
A_{k+m, n} \ge \max_{\ell +r=n} A_{k,\ell} A_{m,r}, \qquad \text{ hence } \qquad P_{k+m} \ge P_{k} P_{m}.
```

Only the maximum over splits is bounded below. Concatenations from different
splits $`(\ell , r)`$ can coincide, so the layer sequences are not bounded below by their
convolution. V3 checks all 213,808 layer inequalities with $`k + m \le 64`$ on the
exact layers (0 failures).

## BIA-32 — Existence of the binary ancestry growth exponent

**Status: PROVED.** The limit

```math
\lambda = \lim_{k\to \infty} H(2^{k})^{1/k} = \lim F_{k}^{1/k} = \lim P_{k}^{1/k} = \sup_{k\ge 1} P_{k}^{1/k}
```

exists and is finite.

Proof.

1. $`P_{k} \ge A_{k,0} = 1`$, so $`\log P_{k}`$ is a finite, nonnegative, superadditive sequence
   (BIA-31). By Fekete's lemma, lim $`(\log P_{k})/k = \sup (\log P_{k})/k`$.
2. The supremum is finite, because $`P_{k} \le F_{k} \le C\cdot 2^{1.547k}`$ (v004 BIA-29).
3. Since $`P_{k} \le F_{k} \le (\lfloor k/2\rfloor +1) P_{k}`$, the k-th roots of $`F_{k}`$ have the same limit.
4. For $`k \ge 2`$, $`F_{k} \ge 2`$, so $`F_{k}/2 \le H(2^{k}) < F_{k}`$, and the k-th roots of $`H(2^{k})`$
   also converge.

Together with BIA-38 and BIA-34:

```math
2.11 \le \lambda \le 2^{1.547} < 2.9221, \qquad H(2^{k}) = \lambda^{k + o(k)}.
```

The prefactor and the convergence of successive ratios $`H(2^{k+1})/H(2^{k})`$ are not
determined.

## BIA-33 — Variational characterisations

**Status: PROVED.**

(a) $`\lambda = \sup_{k} P_{k}^{1/k}`$. Every exact $`P_{k}`$ is therefore a rigorous lower bound. On
the exact data, $`P_{k}^{1/k}`$ increases to 1.770 at $`k = 64`$, so this route certifies
nothing near 2 at accessible $`k`$. The supremum is approached slowly, consistent with
the very small constant in BIA-27.

(b) **Spectral lower bound.** $`\lambda \ge \sup_{B} \beta^{*}(B)`$, where $`\beta^{*}(B) = \sup \{\beta : \rho (M_{\beta}) > 1\}`$
on the odd-core component $`C_{B}`$ (v004 BIA-24).

Proof. Along every closed walk at the core 1 the weight $`\beta^{-r}`$ decreases in $`\beta`$, so
$`\rho (M_{\beta})`$ is nonincreasing. If $`\rho (M_{\beta}) > 1`$, then for the irreducible matrix $`M_{\beta}`$ some
power $`(M_{\beta}^{L})_{11}`$ is at least 1 (Perron–Frobenius). BIA-25 and the lemma of
BIA-27 then give $`\lambda \ge \beta`$.

The reverse inequality is open (BIA-37). The floating-point values of $`\beta^{*}(B)`$ are
2.011, 2.054, 2.084 and 2.112 for $`B = 2\cdot 10^{5}, 10^{6}, 4\cdot 10^{6}`$ and $`1.6\cdot 10^{7}`$.

## BIA-34 — Binary ancestry entropy rate

**Status: PROVED.** The binary ancestry entropy rate

```math
h_{\mathrm{BIA}} = \lim_{k\to \infty} (\log_{2} H(2^{k})) / k = \log_{2} \lambda
```

exists, and

```math
1.0772 \le \log_{2} 2.11 \le h_{\mathrm{BIA}} \le 1.547.
```

The upper series bound is now rigorous. The terms $`d \le 20{,}000`$ are summed with
decimal ln and exp, correctly rounded at 40 digits, plus an explicit error
allowance of $`10^{-25}`$. The tail $`d > 20{,}000`$ uses
$`((d-1)/d^{2})^{s} \le d^{-s} e^{-s/d} \le d^{-s} - s d^{-s-1} + (s^{2}/2) d^{-s-2}`$, with
each sum bounded by an integral. The result is
$`\sum_{d\ge 2} ((d-1)/d^{2})^{1.547} \le 0.9981650730 < 1 (V5)`$.

Interpretation. The endpoint $`2^{k}`$ has a binary representation of $`k + 1`$ bits.
Identifying one of its histories needs about $`h_{\mathrm{BIA}}\cdot k`$ bits. The excess grows at
least like $`0.0772\cdot k`$.

## BIA-35 — Polynomial ancestry recurrence

**Status: PROVED.** $`Q_{x}(t) = \sum_\ell A_{x,\ell} t^\ell`$ satisfies

```math
Q_{x}(t) = 1 + t \sum_{d\ge 2, d^2\vert x} Q_{x(d-1)/d^2}(t),
```

and it decomposes through the odd-core coordinates of v004 BIA-23 exactly as $`F`$ does.
Example: $`Q_{16}(t) = 1 + 2t + t^{2}`$ (histories: empty, $`16 \leftarrow 4`$, $`16 \leftarrow 3`$, $`16 \leftarrow 4 \leftarrow 1`$).

The full layer table for $`k \le 64`$ is in results/ancestry_polynomials.csv. V1 checks
the odd-core recursion against the direct definition $`(k \le 28)`$ and against explicit
enumeration of layers 0 to 3 for every $`x \le 3000`$. $`\mathbb{Q}_{2^k}(1) - 1`$ equals the v004
totals for all $`k \le 64`$.

## BIA-36 — Distribution of ancestry depths

**Status: PROVED (a); OBSERVED (b).**

(a) The maximal history length from $`2^{k}`$ is $`\lfloor k/2\rfloor`$. For even $`k`$ there is exactly
one history of that length, the chain of $`d = 2`$ steps ending at 1. A length of
$`k/2`$ forces every factor $`(d-1)/d^{2}`$ to equal 1/4. For odd $`k \ge 9`$ there are several:
for example, $`A_{9,4} = 2`$ and $`A_{63,31} = 4{,}061`$, as recorded in the polynomial
table.

(b) Exact layer statistics:

| $`k`$ | $`H(2^{k})`$ | $`P_{k}`$ | most frequent length | mean length | sd | mean/k | $`P_{k}^{1/k}`$ |
|---|---|---|---|---|---|---|---|
| 16 | 614 | 181 | 5 | 4.62 | 1.36 | 0.289 | 1.3839 |
| 32 | 7,408,187 | 1,716,437 | 10 | 10.15 | 1.67 | 0.317 | 1.5661 |
| 48 | 384,381,292,066 | 82,155,946,896 | 16 | 15.61 | 1.87 | 0.325 | 1.6881 |
| 64 | 38,727,045,009,255,885 | 7,448,195,612,868,136 | 21 | 21.01 | 2.06 | 0.328 | 1.7701 |

The mean depth per binary digit rises slowly towards about one third. The
standard deviation grows much more slowly than $`k`$, so the ancestry concentrates
around depth $`\approx 0.33k`$. A typical step then removes about 3 binary digits. Whether
mean/k converges, and to what, is open.

## BIA-37 — Equality with the infinite odd-core threshold

**Status: OPEN** (one inequality proved, BIA-33 (b)). Is $`\lambda = \sup_{B} \beta^{*}(B)`$?
Histories that end outside the component of 1, or whose odd cores grow without
bound, are not captured by any finite $`C_{B}`$. Equality is therefore a statement
about the infinite odd-core graph.

## BIA-38 — Improved bounds

**Status: CERTIFIED (lower); unchanged (upper).** Certificate C3 is the
rounded-down gauged iteration of v004 on $`C_{16000001}`$ (367,936 vertices, 2,906,796
edges, maximal drop 42). At $`\beta = 211/100`$ it gives $`(M_{\beta}^{4473})_{11} \ge 1.00189466941`$.
By BIA-25 and the lemma of BIA-27 (window $`42 \cdot 4473 = 187{,}866`$),

```math
\lambda \ge 2.11.
```

An auxiliary run at $`\beta = 21/10`$ certifies already at $`L = 619`$. The gauge vector is
released (results/gauge_B16000001_beta211_100.txt.gz). V7 recomputes C3 on request
(about 6 GB of memory and a $`C`$ compiler).

No improvement of the upper bound $`2^{1.547}`$ is obtained. It uses no information
special to powers of two.

---

## Open problems

- **BIA-O8** (v004): existence is resolved (BIA-32). The value of $`\lambda`$, the convergence
  of successive ratios and the prefactor of $`H(2^{k})`$ remain open.
- **BIA-O9.** Does $`\lambda = \sup_{B} \beta^{*}(B)`$ (BIA-37)?
- **BIA-O10.** Does the normalised mean depth converge, and do ancestry depths obey
  a law of large numbers or a central limit theorem?
- **BIA-O6, BIA-O7** (v003): deferred.
