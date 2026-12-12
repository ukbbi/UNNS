# BIA-I v004 — Theorem and evidence register

**Binary ancestry, odd-core dynamics and generative growth**

Setting. For a positive integer x the backward nesting step replaces x by a
predecessor

```math
x (d - 1) / d^{2}, \qquad d \ge 2, d^{2} \mid x,
```

which is the source $`s`$ of an edge $`s \to x = s(N+1)^{2}/N`$ with $`N = d - 1`$ and $`N \mid s`$
(SIB-I; v001 BIA-03). $`H(x)`$ is the number of nonempty backward histories of x and
$`F(x) = 1 + H(x)`$, counting the empty history as well, so that

```math
F(x) = 1 + \sum_{d \ge 2, d^2 \mid x} F(x(d-1)/d^{2}).
```

Write $`F_{k} = F(2^{k})`$. Since $`(d-1)/d^{2}`$ is strictly decreasing for $`d \ge 2`$, distinct
roots $`d`$ give distinct predecessors, and every predecessor is at most $`x/4`$.
Numbering continues from v003 (BIA-16 to BIA-22). v001 to v003 are frozen. This
release resolves v001 BIA-O2.

---

## BIA-23 — Exact binary–odd-core decomposition of backward nesting

**Status: PROVED.** Write $`x = 2^{k}`$ a and $`d = 2^{j} t`$, with a and $`t`$ odd. Then $`d^{2} \mid x`$
exactly when $`2j \le k`$ and $`t^{2} \mid a`$, and the predecessors are of two types:

| type | condition | predecessor | depth change | odd core |
|---|---|---|---|---|
| A (depth consumption) | $`j \ge 1`$ | $`2^{k-2j} \cdot (a/t^{2})(2^{j} t - 1)`$ | $`-2j`$ | may increase |
| $`B`$ (depth recovery) | $`j = 0`$, $`t \ge 3`$ | $`2^{k+h} \cdot (a/t^{2}) \mathrm{odd}(t - 1)`$, $`h = v_{2}(t - 1)`$ | $`+h`$ | strictly decreases |

The odd-core transformation $`(a, d) \mapsto`$ new core does not depend on $`k`$. Only its
admissibility does, through $`2j \le k`$.

V1 checks that this description reproduces the full predecessor multiset of every
$`x \le 40{,}000`$.

## BIA-24 — Weighted odd-core transition graph

**Status: CONSTRUCTION; census computed.** $`G_{B}`$ has as vertices the odd cores
$`a \le B`$. It has one edge $`a \to b`$ for each transition of BIA-23 with $`b \le B`$, labelled
by its depth change $`\delta`$. By the injectivity above, no labelled triple $`(a, b, \delta )`$
repeats. For $`\beta > 0`$, $`M_{\beta}`$ is the matrix with $`(M_{\beta})_{ab} = \sum \beta^{\delta}`$ over the edges
$`a \to b`$. Let $`C_{B}`$ be the strongly connected component of the core 1.

| $`B`$ | vertices of $`C_{B}`$ | edges of $`C_{B}`$ | max drop per edge | max rise | spectral radius of $`M_{2}`$ | critical $`\beta`$ (float) |
|---|---|---|---|---|---|---|
| 200,001 | 7,596 | 52,440 | 26 | 7 | 1.01591 | 2.01139 |
| 1,000,001 | 31,142 | 229,263 | 36 | 9 | 1.07804 | 2.05383 |
| 4,000,001 | 102,542 | 790,832 | 40 | 10 | 1.12571 | 2.08423 |

The critical $`\beta`$ is the value at which the spectral radius of $`M_{\beta}`$ equals 1. It is a
floating-point estimate and is not used in any proof. The first row reproduces the
review's graph.

Example. $`256 \to 48 \to 9 \to 2`$ is a backward history with $`d = 4`$, 4, 3. In odd-core
coordinates it is the closed walk $`1 \to 3 \to 9 \to 1`$ with depth changes $`-4, -4, +1`$,
a net cost of 7.

## BIA-25 — Closed-walk realisation and the ancestry inequality

**Status: PROVED.** Let $`D`$ be the maximal depth drop of an edge of $`C_{B}`$, fix $`L \ge 1`$,
and let $`c_{r}(L)`$ be the number of closed walks of length $`L`$ at the core 1 in $`C_{B}`$ with
net depth cost $`r`$, where $`r`$ is the negative of the sum of the $`\delta`$. Then:

(a) For $`k \ge D\cdot L`$, every such walk is realised by a unique backward history of
length $`L`$ from $`2^{k}`$ ending at $`2^{k-r}`$. The depth never falls below $`k - D\cdot L \ge 0`$, so
every condition $`2j \le`$ current depth holds.

(b) Distinct walks give distinct length-L prefixes. A walk records $`d`$ at every step,
and $`d`$ determines the predecessor.

(c) Every step divides the state by at least 4, so $`r \ge 2L > 0`$.

(d) Hence, for $`k \ge D\cdot L`$,

```math
F_{k} \ge \sum_{r} c_{r}(L) F_{k-r}.
```

V3 realises 300 random 60-step walks of $`C_{200001}`$ from $`2^{2000}`$ as genuine nesting
histories and checks each step against the defining relation. V9 checks the
inequality for $`L = 3`$ against the exact totals.

## BIA-26 — Finite supercritical certificates

**Status: COMPUTED EXACTLY / CERTIFIED.** Along a closed walk the product of the
weights $`\beta^{\delta}`$ is $`\beta^{-r}`$. Therefore

```math
(M_{\beta}^{L})_{11} = \sum_{r} c_{r}(L) \beta^{-r}.
```

| id | $`B`$ | $`\beta`$ | $`L`$ | certified lower bound for $`(M_{\beta}^{L})_{11}`$ | method |
|---|---|---|---|---|---|
| C0 | 200,001 | 2 | 459 | 1.051908605201 (exact rational $`N/2^{11934}`$) | exact integer arithmetic |
| C1 | 200,001 | 201/100 | 3,745 | 1.001283341336 | rounded-down gauged iteration, Python |
| C2 | 4,000,001 | 52/25 | 1,551 | 1.002989588654 | rounded-down gauged iteration, $`C`$, overflow-checked |

**C0** reproduces the review's certificate. The exact value exceeds the review's
rounded-down bound $`1129477051/2^{30} \approx 1.0519074751`$; $`\mathrm{floor}(2^{30} \cdot \mathrm{value})`$ is
1,129,478,264.

**C1 and C2** use a diagonal gauge. $`U`$ is a positive integer vector near the Perron
vector of $`M_{\beta}`$. Each weight is replaced by $`w_{\mathrm{ab}} = \mathrm{floor}(2^{40} \beta^{\delta} U_{b}/U_{a})`$, computed
in exact integer arithmetic and capped at $`2^{62}`$; capping only lowers a weight. The
gauge cancels along every closed walk at the core 1, so $`(M'^{L})_{11} = (M^{L})_{11}`$.
Each weight is at most its true value and every product is rounded down. Hence the
computed number is a lower bound. The gauge vectors are released
(results/gauge_*.txt.gz), and the verifier recomputes every weight from them.

The review's conversion to a growth rate is also reproduced exactly. Using $`r \le 26\cdot 459`$
and the inequality $`(1+x)^{-n} \ge 1 - nx`$, $`\beta = 250001/125000`$ gives $`\sum_{r} c_{r} \beta^{-r}`$
$`\ge 134445041811683/134217728000000 > 1`$.

## BIA-27 — Divergence of normalised binary ancestry

**Status: PROVED (computer-assisted).**

**Lemma.** Suppose that $`F_{k} \ge \sum_{r} c_{r} F_{k-r}`$ for all $`k \ge k_{0}`$, where the $`c_{r} \ge 0`$ are
supported on $`1 \le r \le R`$ and $`\sum_{r} c_{r} \beta^{-r} \ge 1`$. Then $`F_{k} \ge C \beta^{k}`$ for all $`k`$, with
$`C = \beta^{-k_{0}-R} > 0`$.

Proof. Since $`F \ge 1`$, the bound holds for $`k < k_{0} + R`$. By induction,
$`F_{k} \ge \sum c_{r} C \beta^{k-r} \ge C \beta^{k}`$.

Applying the lemma with BIA-25 and the certificates:

| certificate | growth rate | window $`k_{0} = D\cdot L`$ |
|---|---|---|
| C0 with the review's conversion | $`F_{k} \ge C (2.000008)^{k}`$ | 11,934 |
| C1 | $`F_{k} \ge C (2.01)^{k}`$ | 97,370 |
| C2 | $`F_{k} \ge C (2.08)^{k}`$ | 62,040 |

Consequently

```math
\liminf_{k\to \infty} H(2^{k})^{1/k} \ge 2.08 \qquad \text{ and } \qquad H(2^{k})/2^{k} \ge C (1.04)^{k} - 2^{-k} \to \infty .
```

This resolves v001 BIA-O2 negatively: $`H(2^{k})`$ is not asymptotic to a constant
multiple of $`2^{k}`$. The constant $`C`$ is astronomically small, because the base window is
tens of thousands of exponents long. The theorem is asymptotic and says nothing
about observed values at $`k \le 72`$.

## BIA-28 — Exact ancestry totals through $`2^{72}`$

**Status: COMPUTED EXACTLY.** The odd-core recursion of BIA-23 is evaluated
exactly. It reproduces v001 for $`k \le 48`$ and the direct definition for $`k \le 32`$. It
also reproduces the review's six values for $`k = 50`$ to 60, including
$`H(2^{60}) = 2{,}080{,}187{,}597{,}930{,}164`$. Selected values:

| $`k`$ | $`H(2^{k})`$ | $`\log_{2} H - k`$ | $`H(2^{k})/H(2^{k-1})`$ |
|---|---|---|---|
| 36 | 101,903,046 | $`-9.3974`$ | 1.9791 |
| 40 | 1,504,595,893 | $`-9.5133`$ | 1.9971 |
| 43 | 11,681,397,205 | $`-9.5565`$ | 1.9763 |
| 48 | 384,381,292,066 | $`-9.5163`$ | 2.0279 |
| 52 | 6,531,821,944,021 | $`-9.4294`$ | 2.0431 |
| 56 | 114,817,769,298,307 | $`-9.2937`$ | 2.0575 |
| 60 | 2,080,187,597,930,164 | $`-9.1144`$ | 2.0710 |
| 64 | 38,727,045,009,255,885 | $`-8.8958`$ | 2.0838 |
| 68 | 739,038,253,504,057,680 | $`-8.6416`$ | 2.0958 |
| 72 | 14,426,793,423,769,230,681 | $`-8.3546`$ | 2.1070 |

The full table is in results/power_history_totals.csv.

The step ratio alternates with the parity of $`k`$. It first exceeds 2 at $`k = 42`$.
Over all $`k \le 72`$ with $`H(2^{k}) > 0`$, $`H(2^{k})/2^{k}`$ is smallest at $`k = 43`$
(0.001328), and it has increased since. The v001 observation of an apparent stabilisation near
$`k = 48`$ was the bottom of this trough.

## BIA-29 — The growth exponent

**Status: BOUNDS PROVED; existence and value OPEN.**

(a) **Upper bound** (all integers, of Kalmár type). Let $`s_{0} = 1.547`$. Then
$`\sum_{d\ge 2} ((d-1)/d^{2})^{s_{0}} \le 0.99817 < 1`$. This is the partial sum to $`10^{6}`$ plus the
integral tail bound $`N^{1-s}/(s-1)`$. Hence

```math
F(x) \le C x^{s_{0}} \text{ for every } x \ge 1, \qquad \text{ with } C = \max (1, (s_{0}-1) 2^{2 s_{0} - 1}) \approx 2.3353.
```

Proof by induction on x. Write $`T(x) = \sum_{d\ge 2, d^2 \nmid x} ((d-1)/d^{2})^{s_{0}}`$, which is
at least $`\sum_{d > \sqrt{x}} (2d)^{-s_{0}} \ge 2^{1-2 s_{0}} x^{(1-s_{0})/2} / (s_{0} - 1)`$. Then

```math
F(x) \le 1 + C x^{s_{0}} (1 - T(x)) \le C x^{s_{0}},
```

because $`C x^{s_{0}} T(x) \ge 1`$. Therefore

```math
\limsup H(2^{k})^{1/k} \le 2^{1.547} < 2.9221.
```

The exponent $`\rho`$ solving $`\sum_{d\ge 2} ((d-1)/d^{2})^{\rho} = 1`$ is $`\rho \approx 1.5463810457`$ (high-precision
numerics), so $`2^{\rho} \approx 2.92084`$. V8 checks the bound on all $`x \le 20{,}000`$ and on $`2^{k}`$ for
$`k \le 72`$.

(b) **Bracket.**

```math
2.08 \le \liminf H(2^{k})^{1/k} \le \limsup H(2^{k})^{1/k} \le 2.9221.
```

(c) **Indications (not proved).** The critical $`\beta`$ of the finite graphs increases
with $`B (2.011, 2.054, 2.084)`$. The two-step root $`(H(2^{72})/H(2^{70}))^{1/2}`$ is $`\approx 2.1048`$
and is still rising. The upper bound uses no information special to powers of two
and is likely far from sharp.

**Open problem BIA-O8.** Does $`\lambda = \lim H(2^{k})^{1/k}`$ exist? Is it equal to
$`\sup_{B}`$ of the critical $`\beta`$ of $`C_{B}`$? What is its value, and what is the asymptotic form
of $`H(2^{k})`$?

---

## Open problems carried forward

- **BIA-O6, BIA-O7** (v003): deferred.
- **BIA-O8** (new): existence, value and identification of the binary ancestry growth
  exponent $`\lambda`$.
- **BIA-O2** (v001): closed by BIA-27.
