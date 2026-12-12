# BIA-I v007 — Theorem and evidence register

**Binary ancestry defects and endpoint information laws**

Setting as in v005 and v006. A history of $`2^{k}`$ of length $`\ell`$ is a sequence of steps
$`x \leftarrow x(d-1)/d^{2} (d \ge 2, d^{2} \mid x)`$. It is determined by its labels $`d_{1}`$, …, $`d_\ell`$.
$`A_{k,\ell}`$ counts histories by length, $`s(\alpha )`$ is the depth spectrum (v006 BIA-44) and
$`\Psi`$ the pressure (v006 BIA-40). Numbering continues from v006 (BIA-39 to BIA-47).
v001 to v006 are frozen. All proposals of the review are adopted. One is
strengthened (BIA-54), and BIA-57 is added.

---

## BIA-48 — Ancestry defect and excess cost

**Status: PROVED.** For $`d \ge 2`$ put

```math
\varepsilon (d) = \log_{2} ( d^{2} / (4(d-1)) ) \ge 0,
```

with equality only at $`d = 2`$. Values:

| $`d`$ | $`\varepsilon (d)`$ |
|---|---|
| 3 | 0.169925 |
| 4 | 0.415037 |
| 5 | 0.643856 |
| 6 | 0.847997 |
| 7 | 1.029747 |
| 8 | 1.192645 |

For a history of $`2^{k}`$ of length $`\ell`$ with final state $`x_\ell`$, the **ancestry defect**
$`r = k - 2\ell`$ satisfies, exactly,

```math
\sum_{i} \varepsilon (d_{i}) = r - \log_{2} x_\ell \le r.
```

Proof. $`\log_{2} x_\ell = k - \sum \log_{2} (d_{i}^{2}/(d_{i} - 1)) = k - 2\ell - \sum \varepsilon (d_{i})`$, and $`x_\ell \ge 1`$.
In particular $`r \ge 0`$, so $`\ell \le \lfloor k/2\rfloor`$. V3 checks the identity in exact rational
arithmetic on all 112,351 histories of $`2^{k}, k \le 24`$.

## BIA-49 — The elementary defect cycle $`(4, 4, 3)`$

**Status: PROVED (exact).** $`2\varepsilon (4) + \varepsilon (3) = 1`$, because $`(4/3)^{2} \cdot (9/8) = 2`$. The
three steps act as

```math
x \mapsto 3x/16 \mapsto 9x/256 \mapsto x/128.
```

They are admissible from $`2^{m}`$ exactly when $`m \ge 8`$:

```math
2^{m} \leftarrow 3\cdot 2^{m-4} \leftarrow 9\cdot 2^{m-8} \leftarrow 2^{m-7}.
```

The odd core goes $`1 \to 3 \to 9 \to 1`$. The cycle uses 7 binary positions for 3 steps,
one more than three $`d = 2`$ steps.

## BIA-50 — Exceptional-step bound $`J \le 3r`$

**Status: PROVED** (proof of the review, checked). Let $`J`$ be the number of steps
with $`d \ne 2`$. Put $`b = (1/3 - \varepsilon (3))/2 = 0.0817041659\ldots`$ Then:

(a) For every $`d \ge 3`$,

```math
\varepsilon (d) \ge 1/3 + b (v_{3}(d-1) - 2 v_{3}(d)),
```

with equality exactly at $`d = 3`$ and $`d = 4`$.
- $`d = 3`$ and $`d = 4`$: equality, from the definition of $`b`$ and BIA-49.
- $`d = 5`$: the right side is 1/3.
- $`d \ge 6`$: if $`3 \mid d`$ the right side is at most 1/3. Otherwise use $`\varepsilon (d) > \log_{2} d - 2`$
  and $`v_{3}(d-1) < \log_{2} d`$, together with $`(1 - b) \log_{2} 6 > 7/3`$.

V2 also checks every $`d \le 20{,}000`$ in 50-digit arithmetic. Equality occurs only at
$`d \in \{3, 4\}`$.

(b) Every history of $`2^{k}`$ satisfies

```math
J/3 + b\cdot v_{3}(x_\ell ) \le \sum \varepsilon (d_{i}) = r - \log_{2} x_\ell , \qquad \text{ hence } \qquad J \le 3r.
```

Proof. Each step changes the 3-adic valuation of the state by $`v_{3}(d-1) - 2v3(d)`$.
That change is 0 for $`d = 2`$, and the changes telescope to $`v_{3}(x_\ell ) - v_{3}(2^{k}) = v_{3}(x_\ell )`$.
Sum (a) over the exceptional steps.

(c) $`J = 3r > 0`$ forces equality everywhere. Every exceptional label is 3 or 4,
$`v_{3}(x_\ell ) = 0`$ and $`x_\ell = 1`$. Because the 3-adic valuation stays nonnegative, the
exceptional labels form a word with $`2r`$ fours and $`r`$ threes in which every prefix
has $`n_{4} \ge 2 n_{3}`$, where $`n_{k}`$ counts the letters equal to $`k`$ in the prefix.

V3 checks (b) and (c) on all 112,351 histories with $`k \le 24`$. The maximum of $`J/(3r)`$
is 1, attained by 1,331 histories, each ending at 1 with labels in {2, 3, 4}.

## BIA-51 — Exact maximal-depth multiplicities

**Status: PROVED.** For all $`\ell \ge 1`$,

```math
A_{2\ell , \ell} = 1, \qquad A_{2\ell +1, \ell} = 1 + C(\ell -1, 3).
```

So $`A_{9,4} = 2`$, $`A_{11,5} = 5`$, $`A_{61,30} = 3{,}655`$ and $`A_{63,31} = 4{,}061`$.

Proof.
1. $`**r = 0.** J = 0`$, so all steps are $`d = 2`$.
2. $`**r = 1`$: which labels can occur.** Only $`d`$ with $`\varepsilon (d) \le 1`$ can occur, so $`d \le 6`$.
   - $`d = 5`$ needs 25 | state. A factor 5 is created only by $`d = 6`$, and two such steps
     cost more than 1.
   - $`d = 6`$ needs 9 | state, which needs two earlier $`d = 4`$ steps; again the cost
     exceeds 1.
3. $`**r = 1`$: which words.** With labels in {3, 4}, the 3-adic constraint and an
   integral final state rule out:
   - {4}: final state 3/2;
   - {4, 4}: final state 9/8;
   - {4, 3}, and any word in which a 3 precedes two $`4s`$;
   - {4, 4, 4}: cost 1.245.

   This leaves $`J = 0`$ (all $`d = 2`$, final state 2) and the word $`(4, 4, 3)`$ in that order
   (final state 1).
4. $`**r = 1`$: where the word can go.** Track the 2-adic exponent backwards from the
   final state, with consumption 2, 4 and $`-1`$ for $`d = 2`$, 4 and 3.
   - Every step is admissible unless the $`d = 3`$ step is last: the state before it
     would then be $`9\cdot 2^{-1}`$.
   - So the word occupies any 3 of the first $`\ell - 1`$ positions: $`C(\ell -1, 3)`$
     placements.

V4 confirms the formula on all 65 maximal-depth entries of the frozen v005 table
$`(k \le 64)`$. An independent pruned recursion confirms it for every $`k \le 221`$.

## BIA-52 — Endpoint law of the depth spectrum

**Status: PROVED.** For rational $`\alpha = 1/2 - \eta`$ with $`6/13 \le \alpha < 1/2`$,

```math
\alpha H_{2}(6\eta /\alpha ) \le s(\alpha ) \le \alpha H_{2}(6\eta /\alpha ) + 6\eta \log_{2} \max (1, C_{u}) + 2u\eta \qquad (\text{ any } u > 1),
```

where H2 is the binary entropy and $`C_{u} = \sum_{d\ge 3} (4(d-1)/d^{2})^{u}`$. With $`u = 26/5`$,
$`C_{u} \le 0.973117 < 1`$, so the middle term vanishes. Consequently

```math
s(1/2 - \eta ) = 6\eta \log_{2} (1/\eta ) + O(\eta ) \qquad (\eta \downarrow 0),
```

and $`s`$ is continuous at $`\alpha = 1/2`$.

Proof.
1. **Lower bound.** Place $`r = k - 2\ell`$ copies of $`(4, 4, 3)`$, in order, in any $`3r`$ of the
   first $`\ell - 1`$ positions, with $`d = 2`$ elsewhere. The 2-adic bookkeeping of BIA-51
   shows that every such placement is admissible when the last step is $`d = 2`$. Hence
   $`A_{k,\ell} \ge C(\ell -1, 3r)`$. Then $`(1/k) \log_{2} C(\ell -1, 3r) \to \alpha H_{2}(3(1-2\alpha )/\alpha )`$, with
   $`3(1-2\alpha ) = 6\eta`$.
2. **Upper bound.**
   - $`J \le 3r`$ positions are exceptional (BIA-50), and their labels satisfy
     $`\sum \varepsilon \le r`$. Rankin's bound gives at most $`2^{ur} C_{u}^{j}`$ label words of length $`j`$.
   - Hence $`A_{k,\ell} \le 2^{ur} \sum_{j\le 3r} C(\ell , j) C_{u}^{j}`$.
   - For $`3r \le \ell /2`$ this is at most $`(3r+1) 2^{ur} \max (1, C_{u})^{3r} 2^{\ell H_{2}(3r/\ell )}`$.
3. **Asymptotic form.** For $`p \le 1/2`$, $`p \log_{2} (1/p) \le H_{2}(p) \le p \log_{2} (1/p) + p \log_{2} e`$,
   which gives the $`6\eta \log_{2} (1/\eta )`$ form.

V5 checks the construction by building every placement for five $`(k, \ell )`$. V6 checks
the finite upper bound on 169 table entries. results/endpoint_spectrum.csv
tabulates both bounds for the 47 rationals in $`[6/13, 1/2)`$ with denominator $`\le 64`$.
Close to 1/2 they improve both v006 envelopes. For example:

| $`\alpha`$ | v006 bounds | v007 bounds |
|---|---|---|
| 31/64 | $`[0.3245, 0.5485]`$ | $`[0.3433, 0.5058]`$ |
| 27/55 | $`[0.2063, 0.4480]`$ | $`[0.2471, 0.3416]`$ |

## BIA-53 — Pressure at large positive weighting

**Status: PROVED**, with explicit constants. Let

- $`c_{-} = 6/(13 e \ln 2) = 0.244955\ldots`$
- $`c_{+} = 2^{u/3}/(2 \ln 2) = 2.398446\ldots (u = 26/5)`$

Then

```math
\begin{aligned}
& \Psi (\theta ) - \theta /2 \ge c_{-} 2^{-\theta /6} \qquad \text{ for } \theta \ge 0, \\
& \Psi (\theta ) - \theta /2 \le c_{+} 2^{-\theta /6} \qquad \text{ for } \theta \ge 40.23.
\end{aligned}
```

So $`\Psi (\theta ) = \theta /2 + \Theta (2^{-\theta /6})`$.

Proof.
1. **Variational form.** $`\Psi (\theta ) - \theta /2 = \sup_{\eta} [ s(1/2 - \eta ) - \theta \eta ]`$ (v006 BIA-45).
2. **Bounds on $`s`$ for $`\eta \le 1/26`$.** BIA-52 gives
   $`6\eta \log_{2} (1/\eta ) + K_{-} \eta \le s(1/2 - \eta ) \le 6\eta \log_{2} (1/\eta ) + K_{+} \eta`$, with
   $`K_{-} = 6 \log_{2} (1/13)`$ and $`K_{+} = 6 \log_{2} (e/12) + 2u`$.
3. **The supremum.** The supremum over $`\eta > 0`$ of $`6\eta \log_{2} (1/\eta ) + K\eta - \theta \eta`$ equals
   $`(6/(e \ln 2)) 2^{(K-\theta )/6}`$. It is attained at $`\eta^{*} = e^{-1} 2^{(K-\theta )/6}`$, which is at
   most 1/26 for the lower constant when $`\theta \ge 0`$.
4. **Large $`\eta`$.** For $`\eta > 1/26`$, $`s \le 1.547`$ gives at most $`1.547 - \theta /26 \le 0`$ once
   $`\theta \ge 40.23`$.

The exponent 1/6 is $`1/(2\cdot 3)`$: each unit of defect buys 3 exceptional steps, and each
step of depth lost costs 2 units of $`k`$. Values: results/pressure_asymptotics.csv.

## BIA-54 — Fixed-defect polynomial laws

**Status: PROVED.**

(a) For every fixed $`r \ge 0`$ there is a polynomial $`P_{r}`$ of degree exactly $`3r`$ with
leading coefficient $`\mathrm{FC}(r)/(3r)`$!, where $`\mathrm{FC}(r) = C(3r, r)/(2r+1)`$ is the Fuss–Catalan
number, such that

```math
A_{2\ell +r, \ell} = P_{r}(\ell ) \qquad \text{ for all } \ell \ge (r+2)(3r+1) + 3r.
```

Proof.
1. **Finitely many words.** Write a history as a word $`w`$ of $`J \le 3r`$ exceptional
   labels interleaved with $`\ell - J`$ steps $`d = 2`$. Every label has $`\varepsilon (d) \le r`$, so
   $`\log_{2} d < r + 2`$. Hence only finitely many words are possible.
2. **Odd-part conditions** ($`d^{2}`$ must divide the odd part of the state) depend only
   on $`w`$.
3. **2-adic conditions.** Let $`g_{i}`$ be the number of $`d = 2`$ steps after the i-th
   exceptional step, so $`N = \ell - J \ge g_{1} \ge \ldots \ge g_{J} \ge 0`$.
   - The final exponent $`e_{f} = r + 2J - \sum_{w} c(d)`$, with $`c(d) = 2v2(d) - v_{2}(d-1)`$, does
     not depend on $`\ell`$.
   - Each exceptional step requires $`g_{i} \ge \tau_{i}`$.
   - Each nonempty gap of $`d = 2`$ steps requires $`g_{i+1} \ge \tau '_{i}`$.
   - All thresholds are at most $`T = (r+2)(J+1)`$, since $`\vert c(d) \vert \le 2 \log_{2} d < 2(r+2)`$.
4. **Counting.** Split each configuration at the last index $`m`$ with $`g_{m} \ge T`$. The
   count becomes $`\sum_{m} c_{m} C(N - T + m, m)`$, which is a polynomial in $`N`$ for $`N \ge T - 1`$.
5. **Leading term.** Words of length $`3r`$ are exactly the FC(r) ballot words of
   BIA-50(c). Each contributes leading term $`N^{3r}/(3r)`$!.

(b) For $`r \le 4`$ the polynomials are determined. In the basis $`C(\ell , j)`$:

```math
\begin{aligned}
& P_{0} = 1 \qquad (\ell \ge 0) \\
& P_{1} = C(\ell ,1) - C(\ell ,2) + C(\ell ,3) = 1 + C(\ell -1, 3) \qquad (\ell \ge 1) \\
& P_{2} = 4 - 2C(\ell ,1) + 3C(\ell ,2) - 2C(\ell ,3) + 3C(\ell ,4) - 3C(\ell ,5) + 3C(\ell ,6) \qquad (\ell \ge 1)
\end{aligned}
```

$`P_{3}`$ (valid for $`\ell \ge 4`$) and $`P_{4}`$ (valid for $`\ell \ge 4`$) are in
results/fixed_defect_polynomials.csv.

This is rigorous:
- The pruned recursion computes $`A_{2\ell +r,\ell}`$ for $`\ell \le 110`$. It agrees with the v005
  table for $`k \le 64`$.
- The values match $`P_{r}`$ from the stated start through $`\ell = 110`$.
- For every $`r \le 4`$, that range extends more than $`3r + 1`$ points past the threshold of
  (a). So $`P_{r}`$ is the eventual polynomial, and smaller $`\ell`$ are checked directly.

The 3r-th differences are 1, 1, 3, 12, $`55 = \mathrm{FC}(r)`$. V7 checks everything, including
the ballot-word counts by brute force.

The review proposed this as an investigation; it is proved here.

## BIA-55 — Shallow-depth endpoint

**Status: OPEN.** What is $`s(\alpha )`$ as $`\alpha \downarrow 0`$, and what is $`\lim_{\theta \to -\infty} \Psi (\theta )`$? The defect
method does not apply: at small depth the budget $`r = k - 2\ell`$ is large and
unconstrained. The v006 envelope gives only $`g(0+) = 1`$. The rigorous lower bounds
$`s(1/64) \ge 0.0781`$ and $`s(1/16) \ge 0.2726`$ (v006) are consistent with $`s(\alpha ) \to 0`$.

## BIA-56 — Unique typical depth and the spectral maximum

**Status: OPEN** (carries v006 BIA-46 and BIA-47, with the corrected logical form).

```math
\Psi \text{ differentiable at } 0 \iff \bar{s} \text{ has a unique } maximiser \alpha^{*} \Longrightarrow L_{k}/k \to \alpha^{*} \text{ in probability }.
```

The last implication is BIA-42. Its converse is not established. Known:
- $`\alpha^{*} \in (0.0103, 0.4336)`$ (v006 BIA-43 d);
- $`E_{0}[L_{64}]/64 = 0.3283`$.

## BIA-57 — Enumerative history code and information revealed by observation

**Status: PROVED** (constructive).

(a) Order the histories of x as follows: the empty history first, then the branches
in increasing $`d`$, each branch as a block of $`F(x_{d})`$ consecutive indices, recursively.
This gives a bijection

```math
rank: \{histories \text{ of } x\} \to \{0, 1, \ldots , F(x) - 1\}.
```

Its inverse, unrank, follows the recurrence $`F(x) = 1 + \sum_{d} F(x_{d})`$. Neither direction
lists the history population. Each needs at most one pass over the predecessors of
each state on the path, plus the $`F`$ values. This is enumerative coding (Cover, 1973)
applied to the ancestry recurrence.

A history known to end at x is therefore recorded losslessly in $`\lceil \log_{2} F(x)\rceil`$ bits.
This is the minimum for a fixed-length code. For $`2^{64}`$ it is 56 bits
$`(\log_{2} F = 55.1042)`$. V9 checks:
- rank is a bijection with inverse unrank for every $`k \le 20`$;
- 200 random indices of $`2^{64}`$ decode to admissible histories and re-encode to the same
  index.

Examples are in results/history_code_examples.csv. The four histories of 16 have
indices:
- 0: empty;
- 1: $`16 \leftarrow 4`$;
- 2: $`16 \leftarrow 4 \leftarrow 1`$;
- 3: $`16 \leftarrow 3`$.

(b) **Observations.** If $`R`$ is any further observation of the history,
$`S(W \mid X, R) = S(W \mid X) - I(W; R \mid X)`$. Two examples for the uniform law on the
histories of $`2^{k}`$:
- **Depth.** The depth $`L`$ is a function of $`W`$, so observing it removes exactly
  $`H(L_{k}) \le \log_{2} (\lfloor k/2\rfloor + 1)`$ bits. At $`k = 64`$, $`H(L_{64}) = 3.0842`$ of the 55.1042 bits.
- **First step.** Observing the first step removes the branch entropy of v006
  BIA-41(c), 2.2436 bits at $`k = 64`$.

Depth, the coarsest structural observation, reveals only $`O(\log k)`$ of the $`\Theta (k)`$ bits.
Almost all ancestry information sits in the arrangement of the labels.

---

## Open problems

- **BIA-O8** (v004): the value of $`\lambda`$, with $`2.11 \le \lambda \le 2.9221`$.
- **BIA-O9** (v005): $`\lambda = \sup_{B} \beta^{*}(B)`$?
- **BIA-O11** (v006): the right endpoint is resolved by BIA-52; the left endpoint
  is BIA-55.
- **BIA-O12** (v006): depth-weighted certificates.
- **BIA-O13.** Second-order endpoint term. Determine the $`O(\eta )`$ term in BIA-52.
  Equivalently, find the generating function $`\sum_{r} P_{r}(\ell ) z^{r}`$ near $`z = 0`$, which
  BIA-54 makes concrete.
- **BIA-O6, BIA-O7** (local fields) remain deferred.

BIA-48 to BIA-57 use classical tools (Rankin's bound, binary-entropy estimates,
Fuss–Catalan counting, enumerative coding) on the UNNS ancestry recurrence. Their
literature priority has not been investigated.
