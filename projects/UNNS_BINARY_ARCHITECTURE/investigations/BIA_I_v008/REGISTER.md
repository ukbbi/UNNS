# BIA-I v008 — Theorem and evidence register

**Binary generative information and exact endpoint asymptotics**

Setting as in v005 to v007. A history of $`2^{k}`$ of length $`\ell`$ is a sequence of steps
$`x \leftarrow x(d-1)/d^{2} (d \ge 2, d^{2} \mid x)`$, determined by its labels $`d_{1}`$, …, $`d_\ell`$. Notation:

- $`A_{k,\ell}`$: number of histories by length.
- $`r = k - 2\ell`$: defect.
- $`\varepsilon (d) = \log_{2} (d^{2}/(4(d-1)))`$: excess cost.
- $`J`$: number of labels $`d \ne 2`$.
- $`\Delta (d) = v_{3}(d-1) - 2v3(d)`$: change of the 3-adic valuation under step $`d`$.
- $`b = (1/3 - \varepsilon (3))/2`$.
- $`g(d) = \varepsilon (d) - 1/3 - b\Delta (d)`$: slack (v007 BIA-50). $`g(3) = g(4) = 0`$, and $`g(d) > 0`$ otherwise.
- $`P_{r}(\ell ) = A_{2\ell +r,\ell}`$: the fixed-defect polynomial (v007 BIA-54).
- $`\mathrm{FC}(r) = C(3r, r)/(2r+1)`$: Fuss–Catalan numbers.
- $`s(\alpha )`$: depth spectrum (v006 BIA-44).
- $`\Psi (\theta )`$: pressure (v006 BIA-40).

Two constants appear throughout:

```math
\begin{aligned}
& \kappa = 2^{-2/3} + 2^{1/3} = 3\cdot 2^{-2/3} = 1.889881574842\ldots , \qquad \kappa^{3} = 27/4, \\
& \gamma = 3 \log_{2} (25/16) = 6 \log_{2} 5 - 12 = 1.931568569\ldots
\end{aligned}
```

Numbering continues from v007 (BIA-48 to BIA-57). v001 to v007 are frozen.
- All eight proposals of the UNNS Research Collective review of v007 are adopted.
- Four are sharpened:
  - BIA-60: $`o(\eta )`$ becomes $`O(\eta^{\gamma})`$.
  - BIA-61: an explicit two-sided law with remainder $`O((4/5)^{\theta})`$.
  - BIA-63: $`1 - O(1/\ell )`$ becomes $`1 - O(\ell^{-3})`$, with exact constants.
  - BIA-65: a conditional code is constructed, and label content is measured.

---

## BIA-58 — Saturated histories and the all-word Fuss–Catalan lower bound

**Status: PROVED.**

(a) **Characterisation.** Let $`r \ge 1`$. A history of $`2^{2\ell +r}`$ of length $`\ell`$ has $`J = 3r`$
exactly when all three of the following hold ($`n_{d}`$ counts the labels equal to $`d`$ in
the part of the word considered):
- its labels lie in {2, 3, 4}, with $`2r`$ fours and $`r`$ threes;
- every suffix (read from the end) has $`n_{4} \le 2\cdot n_{3}`$;
- every suffix has $`2\cdot n_{2} + 4\cdot n_{4} - n_{3} \ge 0`$.

Such histories end at 1. $`S_{r}(\ell )`$ denotes their number.

Proof.
1. By v007 BIA-50(c), $`J = 3r`$ forces labels in {2, 3, 4}, final state 1, and a ballot
   word of $`2r`$ fours and $`r`$ threes. So every state is $`2^{a} 3^{b}`$.
2. **3-adic condition.** Step 4 adds one to the 3-adic exponent and step 3 removes
   two. The exponent starts at 0 and must stay $`\ge 0`$; a step 3 needs exponent $`\ge 2`$
   before it. Both are the prefix condition $`n_{4} \ge 2\cdot n_{3}`$, which, given the totals, is
   the suffix condition $`n_{4} \le 2\cdot n_{3}`$.
3. **2-adic condition.** The 2-adic exponent before step $`i`$ equals the consumption
   of the suffix starting at $`i`$, with weights 2, 4, $`-1`$ for $`d = 2`$, 4, 3. A step $`d = 2`$
   or 4 needs exponent $`\ge 2`$ or $`\ge 4`$ before it. A step 3 needs an integral result.
   Together these say exactly that every suffix has nonnegative consumption.

(b) **Lower bound.** For $`\ell \ge 3r + \lceil r/2\rceil`$,

```math
A_{2\ell +r,\ell} \ge S_{r}(\ell ) \ge \mathrm{FC}(r) \cdot C(\ell - \lceil r/2\rceil , 3r).
```

Proof. Make the last $`\lceil r/2\rceil`$ steps $`d = 2`$. Place any of the FC(r) ballot words, in
order, in any $`3r`$ of the first $`\ell - \lceil r/2\rceil`$ positions; put $`d = 2`$ elsewhere.
- Every suffix that reaches into the free part contains all reserved twos. Its
  consumption is at least $`2\lceil r/2\rceil - n_{3} \ge r - r = 0`$.
- Suffixes inside the reserved block consist of twos only.
- The suffix 3-adic condition holds because the word is a ballot word.

By (a) every such word is a history, and different choices give different words.

(c) **Spectrum.** For rational $`\alpha = 1/2 - \eta`$ with $`7/16 \le \alpha < 1/2`$,

```math
s(\alpha ) \ge (\alpha - \eta ) H_{2}( 6\eta /(\alpha - \eta ) ) + 2\eta \log_{2} (27/4).
```

Proof. Take $`k = nq`$ and $`\ell = np`$. Then $`r/k \to 2\eta`$ and $`(\ell - \lceil r/2\rceil )/k \to \alpha - \eta`$. Also
$`(1/r) \log_{2} \mathrm{FC}(r) \to 3 H_{2}(1/3) = \log_{2} (27/4)`$. The range condition $`6\eta \le \alpha - \eta`$ is
$`\alpha \ge 7/16`$.

**Checks.**
- V2: the 1,331 saturating histories with $`k \le 24`$ are exactly those described
  in (a). In addition, 6,864 words in $`\{2,3,4\}^\ell (r \le 3, \ell \le 10)`$ are admissible exactly
  when the suffix conditions hold.
- V3: (b) holds for $`r \le 4`$ and $`\ell \le 110`$. The 915 reserved placements built for
  $`r \le 3`$ all reach 1.
- For $`r \le 2`$ the bound is exact: $`S_{1}(\ell ) = C(\ell -1, 3)`$ and $`S_{2}(\ell ) = 3C(\ell -1, 6)`$. $`S_{3}`$ and $`S_{4}`$
  are in results/saturated_polynomials.csv.

## BIA-59 — Prime-resource weighted upper bound

**Status: PROVED.**

(a) For $`u \ge 0`$ and $`c \ge 1`$ put

```math
W(u, c) = \sum_{d\ge 3} (4(d-1)/d^{2})^{u} \cdot c^{\Delta (d)},
```

which is finite when $`u - \log_{3} c > 1`$. Then for all $`k`$ and $`\ell`$,

```math
A_{k,\ell} \le 2^{ur} (1 + W(u, c))^\ell , \qquad r = k - 2\ell .
```

Proof.
1. Fix a history. Then $`\sum \varepsilon (d_{i}) = r - \log_{2} x_\ell`$ (v007 BIA-48), and $`\sum \Delta (d_{i}) = v_{3}(x_\ell ) \ge 0`$.
2. Since $`(4(d-1)/d^{2})^{u} = 2^{-u \varepsilon (d)}`$, the product of the weights
   $`(4(d_{i}-1)/d_{i}^{2})^{u} c^{\Delta (d_i)}`$ along the history equals
   $`2^{-ur} x_\ell^{u} c^{v_{3}(x_\ell )} \ge 2^{-ur}`$.
3. Summing over all words of length $`\ell`$ (label 2 has weight 1) gives $`(1 + W)^\ell \ge A_{k,\ell} 2^{-ur}`$.

The weight $`c`$ must be at least 1, because a history need not end at 1. The review's
form, $`a^{\sum \Delta}`$ with $`a = 2^{1/3}`$ and slack weights $`2^{-ug}`$, is this bound with
$`c = 2^{1/3 + ub}`$.

(b) **Spectrum and pressure.** For rational $`\alpha = 1/2 - \eta`$, for $`\theta \ge 0`$, and for every
admissible $`(u, c)`$:

```math
\begin{aligned}
& s(\alpha ) \le 2\eta u + \alpha \log_{2} (1 + W(u, c)), \\
& \Psi (\theta ) \le \theta /2 + \tfrac12 \log_{2} (1 + W(\theta /2, c)).
\end{aligned}
```

Proof. The first follows directly from (a). For the second, use $`r \ge 0`$:

```math
Z_{k}(\theta ) 2^{-\theta k/2} = \sum_\ell A_{k,\ell} 2^{-\theta r/2} \le \sum_{\ell \le k/2} (1 + W(\theta /2, c))^\ell .
```

(c) **Label efficiencies.** Put $`c(u) = (2\cdot (32/27)^{u})^{1/3}`$, which equals $`2^{1/3+ub}`$.
Then

```math
W(u, c(u)) = \sum_{d\ge 3} 2^{\Delta (d)/3} \rho_{d}^{u}, \qquad \rho_{d} = (4(d-1)/d^{2})\cdot (32/27)^{\Delta (d)/3}.
```

The efficiencies are:
- $`\rho_{3} = \rho_{4} = 2^{-1/3}`$, the defect cycle of v007 BIA-49;
- $`\rho_{5} = 16/25`$;
- $`\rho_{d} < 16/25`$ for every other $`d`$.

Hence

```math
W(u, c(u)) = \kappa 2^{-u/3} + E(u), \qquad 0 \le E(u) \le E(u_{0}) (16/25)^{u-u_0} \qquad (u \ge u_{0} = 3).
```

The constant: the $`d = 3`$ and $`d = 4`$ terms are $`2^{-2/3}\rho_{3}^{u}`$ and $`2^{1/3}\rho_{4}^{u}`$, which sum
to $`\kappa 2^{-u/3}`$.

For the inequality on $`\rho_{d}`$:
- if $`\Delta (d) \le 0`$, then $`\rho_{d} \le 4(d-1)/d^{2} \le 16/25`$ for $`d \ge 5`$, with equality only at $`d = 5`$;
- if $`\Delta (d) \ge 1`$, then $`d \ge 7`$ and $`\rho_{d} \le 4 d^{-1+\log_{3} (32/27)/3}`$, which is 0.632 at $`d = 7`$ and
  decreasing (the exact value is $`\rho_{7} = 0.518335`$).

The bound on $`E`$ follows by taking out $`(\rho_{d}/\rho_{5})^{u-u_0} \le 1`$ term by term. As the
review states, $`B(u) = 2^{u/3} W(u, c(u)) \to \kappa = a^{-2} + a`$.

**Checks.**
- V1: $`\rho`$ values; max $`\rho_{d}`$ over $`6 \le d \le 20{,}000`$ is 0.518335.
- V5:
  - the exact weight inequality with $`u = 2`$, $`c = 3/2`$ on every history with $`k \le 24`$;
  - $`A_{k,\ell} \le 2^{ur}(1+W)^\ell`$ on all 1,089 nonzero entries of the frozen v005 table, for six
    values of $`u`$.
- $`W`$ is bounded rigorously in 40-digit arithmetic: $`d \le 20{,}000`$ exactly, plus the tail
  $`4^{u} N^{1-u'}/(u'-1)`$, with $`u' = u - \log_{3} c`$.

## BIA-60 — Second-order law of the depth spectrum

**Status: PROVED** (resolves v007 BIA-O13). Put $`\alpha = 1/2 - \eta`$ and

```math
M(\eta ) = \alpha H_{2}(6\eta /\alpha ) + 2\eta \log_{2} (27/4).
```

Then, as $`\eta \downarrow 0`$,

```math
\begin{aligned}
& s(1/2 - \eta ) = M(\eta ) + O(\eta^{\gamma}), \qquad \gamma = 6 \log_{2} 5 - 12 = 1.9316, \\
& = 6\eta \log_{2} (1/\eta ) + (6 \log_{2} e - 16) \eta + O(\eta^{\gamma}).
\end{aligned}
```

The second-order coefficient is $`6 \log_{2} e - 16 = -7.3438297547\ldots`$

Proof.
1. **Lower bound.** Use BIA-58(c). For $`x/m \le 1/2`$,
   $`d/dm [m H_{2}(x/m)] = -\log_{2} (1 - x/m) \le 2x/(m \ln 2)`$. Replacing $`\alpha`$ by $`\alpha - \eta`$ therefore
   costs at most $`12\eta^{2}/((\alpha -\eta ) \ln 2)`$. So $`s \ge M(\eta ) - O(\eta^{2})`$.
2. **Upper bound.**
   - Use BIA-59(b),(c) with $`t = 6\eta /\alpha`$ and $`u`$ chosen so that $`\kappa 2^{-u/3} = t/(1-t)`$.
   - With $`E = 0`$, the expression $`2\eta u + \alpha \log_{2} (1 + \kappa 2^{-u/3})`$ equals
     $`\alpha [H_{2}(t) + t \log_{2} \kappa^{3}/3] = M(\eta )`$; this choice of $`u`$ is its minimiser.
   - The $`E`$ term adds at most $`\alpha E(u)/\ln 2`$. Since $`2^{-u} = (t/(\kappa (1-t)))^{3}`$, this is
     $`O((16/25)^{u}) = O(\eta^{3 \log_{2} (25/16)}) = O(\eta^{\gamma})`$.
3. **Expansion.** With $`p = 6\eta /\alpha , M(\eta )`$ is computed as follows:
   - $`-\alpha p \log_{2} p = 6\eta \log_{2} (1/\eta ) - 6\eta \log_{2} 12 + O(\eta^{2})`$;
   - $`-\alpha (1-p) \log_{2} (1-p) = 6\eta \log_{2} e + O(\eta^{2})`$;
   - $`2 \log_{2} (27/4) - 6 \log_{2} 12 = -12`$.

**Evidence.** results/endpoint_asymptotics.csv covers $`\eta = 2^{-5}`$, …, $`2^{-30}`$:
- the rigorous bounds bracket $`M(\eta )`$;
- (upper $`- M)/\eta^{\gamma}`$ stays below 46.7 and tends to 25.63;
- $`(M - \text{ lower })/\eta^{2}`$ stays below 24.7 and tends to 17.31;
- at $`\eta = 2^{-30}`$ both normalised bounds give $`(s - 6\eta \log_{2} (1/\eta ))/\eta = -7.343830`$.

The remainder exponent $`\gamma`$ comes from label 5, the most efficient label after 3 and 4.

**Explicit bounds** (results/endpoint_spectrum.csv). Every one of the 47 rationals
in $`[6/13, 1/2)`$ with denominator $`\le 64`$ has a narrower interval than in v007:

| $`\alpha`$ | v007 bounds | v008 bounds |
|---|---|---|
| 6/13 | $`[0.5095, 0.8509]`$ | $`[0.6324, 0.7716]`$ |
| 15/32 | $`[0.4922, 0.7714]`$ | $`[0.6032, 0.6851]`$ |
| 31/64 | $`[0.3433, 0.5058]`$ | $`[0.4244, 0.4408]`$ |
| 27/55 | $`[0.2470, 0.3416]`$ | $`[0.2955, 0.3007]`$ |
| 31/63 | $`[0.2257, 0.3083]`$ | $`[0.2682, 0.2721]`$ |

## BIA-61 — Exact pressure asymptotics

**Status: PROVED.**

(a) For $`\theta \ge 3`$, with $`z = \kappa 2^{-\theta /6}`$ and $`m = 1/2 - x/3`$,

```math
\sup_{0<x\le 3/8, x\in \mathbb{Q}} [ m H_{2}(x/m) + x \log_{2} z ] \le \Psi (\theta ) - \theta /2 \le \tfrac12 \log_{2} (1 + W(\theta /2, c(\theta /2))).
```

(b) Consequently

```math
\Psi (\theta ) = \theta /2 + \tfrac12 \log_{2} (1 + \kappa 2^{-\theta /6}) + O((4/5)^{\theta}),
```

```math
\lim_{\theta \to +\infty} 2^{\theta /6} (\Psi (\theta ) - \theta /2) = \kappa /(2 \ln 2) = 6/(2^{8/3} \ln 2) = 1.363261387946\ldots
```

Proof.
1. **Lower bound.** $`\Psi (\theta ) \ge s(\alpha ) + \theta \alpha`$ for rational $`\alpha`$ (v006 BIA-45). Insert BIA-58(c)
   with $`x = 6\eta`$; then $`\alpha = 1/2 - x/6`$ and $`\alpha - \eta = m`$.
2. At $`x = z/(2(1+z))`$, the expression with $`m`$ replaced by 1/2 equals
   $`\tfrac12 [H_{2}(p) + p \log_{2} z] = \tfrac12 \log_{2} (1+z)`$, where $`p = z/(1+z)`$.
3. Replacing 1/2 by $`m`$ costs $`O(x^{2})`$, and $`z^{2} = O(2^{-\theta /3}) = O((4/5)^{\theta})`$.
4. **Upper bound.** Use BIA-59(b),(c):

   ```math
   \tfrac12 \log_{2} (1 + \kappa 2^{-\theta /6} + E) \le \tfrac12 \log_{2} (1 + \kappa 2^{-\theta /6}) + E/(2 \ln 2),
   ```

   with $`E(\theta /2) = O((16/25)^{\theta /2}) = O((4/5)^{\theta})`$.

The review obtains the same constant by maximising its second-order spectrum over
$`\eta`$. Here the pressure bound follows directly from the weighted count.

**Explicit values** (results/pressure_bounds.csv). The normalised quantity
$`2^{\theta /6}(\Psi - \theta /2)`$ lies in:

| $`\theta`$ | bounds |
|---|---|
| 10 | $`[0.9247, 1.3673]`$ |
| 20 | $`[1.1818, 1.3367]`$ |
| 40 | $`[1.342489, 1.360520]`$ |
| 100 | $`[1.363241, 1.363264]`$ |
| 200 | 1.363261388 to nine digits |

The v007 constants 0.245 and 2.398 bracket all of these. At $`\theta = 3`$ and 4 the lower
bound slightly exceeds the v006 lower bound, e.g. $`\Psi (4) \ge 2.445533`$ against 2.401351.

The factor $`\tfrac12 \log_{2} (1 + \kappa 2^{-\theta /6})`$ has a direct reading:
- each unit of defect lowers depth by 1/2 and admits three exceptional steps;
- these steps can be arranged in $`\kappa^{3} = 27/4`$ ways per unit, asymptotically.

## BIA-62 — Vanishing relative information from coarse observations

**Status: PROVED** (deductive, as proposed).

Let $`W`$ be uniform on the histories of $`2^{k}`$. Let $`L`$ be its depth, and $`D_{1}`$ its first
step (or "none" for the empty history). Then $`L \in \{0, \ldots , \lfloor k/2\rfloor \}`$, and $`D_{1} \in \{\text{none}\} \cup \{2^{j} : 1 \le j \le k/2\}`$. Since both are functions of $`W`$,

```math
I(W; L, D_{1}) = H(L, D_{1}) \le 2 \log_{2} (\lfloor k/2\rfloor + 1),
```

while $`S(W) = \log_{2} F(2^{k}) = k \log_{2} \lambda + o(k)`$, with $`\lambda \ge 2.11`$ (v005). Hence
$`I(W; L, D_{1})/S(W) \to 0`$. The same holds for any observation taking at most poly(k)
values.

**Data** (results/coarse_observations.csv). The depth-resolved recursion recomputes
the v005 rows exactly (V10). At $`k = 64`$:

| quantity | bits |
|---|---|
| $`\log_{2} F`$ | 55.104191 |
| $`H(L)`$ | 3.084203 |
| $`H(D_{1})`$ | 2.243580 |
| $`H(L, D_{1})`$ | 5.296463 (bound 10.088788) |

The ratio $`H(L, D_{1})/\log_{2} F`$ falls from 0.806 at $`k = 8`$ to 0.096 at $`k = 64`$.

## BIA-63 — Saturated dominance at fixed defect, with a gap

**Status: PROVED.**

(a) **Gap.** For every history of $`2^{k}`$ with defect $`r \ge 1`$, either $`J = 3r`$ or $`J \le 3r - 3`$.

Proof.
1. By v007 BIA-50, $`J/3 + \sum g(d_{i}) + b\cdot v_{3}(x_\ell ) + \log_{2} x_\ell = r`$. Suppose $`J = 3r - j`$
   with $`j \in \{1, 2\}`$. Then the remaining terms sum to $`j/3 \le 2/3`$.
2. If $`x_\ell \ge 2`$, then $`\log_{2} x_\ell \ge 1`$, which is too large. So $`x_\ell = 1`$, and $`\sum g(d_{i}) = j/3`$.
3. **Slack values.**
   - $`g(5) = 0.310523`$ and $`g(7) = 0.614710`$.
   - $`g(6) = 0.678072`$, $`g(8) = 0.859312`$.
   - For $`3 \mid d \ge 9`$: $`g(d) \ge \varepsilon (9) - 1/3 + 2b = 1.169925`$.
   - For $`3 \nmid d \ge 10`$: $`g(d) > (1 - b/\log_{2} 3) \log_{2} d - 7/3 \ge 0.81`$.
   - So only labels 3, 4, 5 and 7 have $`g \le 2/3`$.
4. The possible nonzero sums $`\le 2/3`$ are $`g(5)`$, $`g(7)`$ and $`2g(5) = 0.621046`$. None equals
   1/3 or 2/3.

(b) **Next level.** Histories with $`J = 3r - 3`$ are exactly the saturated words of
defect $`r - 1`$ that end at 2 instead of 1.

Proof. Slack sums up to 1 from labels other than 3 and 4 never equal 1 exactly
(all sums of labels with $`g \le 1`$ are checked, V6). So $`x_\ell = 2`$, all labels lie in
{2, 3, 4}, and $`\sum \Delta = 0`$.

Hence, by the counting of v007 BIA-54, for every $`r \ge 1`$:
- $`P_{r} - S_{r}`$ has degree $`3r - 3`$ and leading coefficient $`\mathrm{FC}(r-1)/(3r-3)`$!;
- $`P(J = 3r) = 1 - O(\ell^{-3})`$, more precisely

  ```math
  \lim_{\ell \to \infty} \ell^{3} (1 - P(J = 3r)) = \mathrm{FC}(r-1)(3r)! / (\mathrm{FC}(r)(3r-3)!),
  ```

  which is 6, 40, 126 and 288 for $`r = 1`$ to 4.

The review's $`1 - O(1/\ell )`$ is correct but not sharp.

(c) **Data** (results/fixed_defect_saturation.csv, results/saturated_polynomials.csv).
- For $`r \le 4`$, $`P_{r} - S_{r}`$ has the degree and leading coefficient in (b) exactly (V6).
- $`P(J = 3r) \ge 0.99`$ from $`\ell = 11`$, 22, 34 and 46 for $`r = 1`$ to 4.
- At $`\ell = 110`$, $`P(J = 12) = 0.999659`$ for $`r = 4`$.
- For small $`\ell`$ saturation does not dominate. At $`(k, \ell ) = (16, 7)`$, the review's three
  histories 4434432, 4443432 and 4444332 are all the saturated ones, but they are
  only 3 of the $`A_{16,7} = 46`$ histories (V4).

## BIA-64 — Arrangement entropy at fixed defect

**Status: PROVED.** Let $`W`$ be uniform on the histories of $`2^{2\ell +r}`$ of length $`\ell`$, and let
$`M`$ be its label multiset. Then

```math
\begin{aligned}
& H(W) = \log_{2} P_{r}(\ell ) = 3r \log_{2} \ell + \log_{2} \mathrm{FC}(r) - \log_{2} (3r)! + O(1/\ell ), \\
& H(M) = O(\ell^{-3} \log \ell ),
\end{aligned}
```

so $`H(W \mid M) = H(W) - H(M) = H(W) - o(1)`$. In this regime the label content is
asymptotically fixed, with $`2s, 3s`$ and $`4s`$ in multiplicities $`\ell - 3r, r`$ and $`2r`$.
Essentially all the information lies in the arrangement.

Proof.
1. The first line is v007 BIA-54.
2. Labels are bounded $`(\varepsilon (d) \le r)`$, and $`\ell`$ is fixed, so $`M`$ takes at most $`N_{r}`$ values,
   independent of $`\ell`$.
3. With $`q = 1 - P(J = 3r) = O(\ell^{-3})`$ (BIA-63), $`H(M) \le h_{2}(q) + q \log_{2} N_{r}`$.

**Data at $`\ell = 110`$:**

| $`r`$ | $`H(W)`$ bits | $`H(M)`$ bits | multisets $`N_{r}`$ |
|---|---|---|---|
| 1 | 17.6796 | 0.0001 | 2 |
| 2 | 32.5003 | 0.0006 | 4 |
| 3 | 45.5402 | 0.0019 | 7 |
| 4 | 57.2584 | 0.0045 | 16 |

## BIA-65 — Conditional history coding under observations

**Status: (a) PROVED (constructive); (b) INVESTIGATION.**

(a) **Code given depth.**
- **Ranking.** Rank the histories of x of length $`\ell`$ by first step $`d`$ (increasing).
  Each branch is a block of $`A(x_{d}, \ell -1)`$ consecutive indices, recursively. This gives
  a bijection rank_len onto $`[0, A(x, \ell ))`$, with inverse unrank_len. Both are
  computed from the depth-resolved recurrence

  ```math
  A(x, \ell ) = \sum_{d} A(x_{d}, \ell -1).
  ```

- **Cost.** A decoder that already knows $`L`$ needs $`\lceil \log_{2} A(x, L)\rceil`$ bits.
- $`**2^{64}`$.** This averages 52.480662 bits, against 56 bits for the unconditional
  code of v007 BIA-57. The ideal is $`H(W \mid L) = 52.019988`$.
- **Without side information.** If $`L`$ must also be sent, the two-part code costs
  $`6 + 52.48 = 58.48`$ bits. Conditioning helps only when the observation is
  already known to the decoder.
- **Checks.** V11 checks the bijection for every $`k \le 18`$ and every $`\ell`$, and 60 random
  round trips with $`20 \le k \le 40`$. results/conditional_code.csv lists the
  per-depth code lengths at $`2^{64}`$ and examples.

(b) **Label content versus arrangement for the full ancestry law.** For $`W`$ uniform on
all histories of $`2^{k}`$, the multiset $`M`$ of labels splits $`S(W)`$ into content $`H(M)`$ and
arrangement $`H(W \mid M)`$. Exact values (results/label_content.csv):

| $`k`$ | multisets | $`H(W)`$ | $`H(M)`$ | $`H(M)/H(W)`$ |
|---|---|---|---|---|
| 8 | 13 | 4.0875 | 3.5725 | 0.874 |
| 16 | 133 | 9.2644 | 6.3519 | 0.686 |
| 24 | 1,411 | 15.6386 | 8.9339 | 0.571 |
| 32 | 14,291 | 22.8207 | 11.0329 | 0.483 |
| 40 | 143,596 | 30.4867 | 12.9329 | 0.424 |

- At $`k = 40`$ the label content still carries 42% of the information.
- The share decreases monotonically from $`k = 6`$ (V12).
- The number of multisets grows exponentially, so whether $`H(M_{k})/S(W_{k}) \to 0`$ is
  open (BIA-O15).

---

## Open problems

- **BIA-O8** (v004): the value of $`\lambda`$, $`2.11 \le \lambda \le 2.9221`$.
- **BIA-O9** (v005): $`\lambda = \sup_{B} \beta^{*}(B)`$?
- **BIA-O11 / BIA-55** (v006, v007): the shallow endpoint of the spectrum.
- **BIA-56** (v007): unique typical depth.
- **BIA-O12** (v006): depth-weighted certificates.
- **BIA-O13** (v007): resolved by BIA-60 and BIA-61.
- **BIA-O14. Next-order endpoint term.** BIA-60 bounds $`s - M(\eta )`$ between $`-O(\eta^{2})`$ and
  $`O(\eta^{\gamma})`$; the $`\eta^{\gamma}`$ comes from label 5. A step $`d = 5`$ needs 25 | state, and a factor 5
  is only created by steps such as $`d = 6`$, 11, 16. So $`\gamma`$ is probably not the true
  order. A weight for the prime 5, analogous to $`c`$ for the prime 3, should
  sharpen it: this is a coupled multi-prime resource problem.
- **BIA-O15. Content share.** Determine lim $`H(M_{k})/\log_{2} F(2^{k})`$ for the uniform
  ancestry law, if it exists. Values fall from 1 at $`k = 4`$ to 0.424 at $`k = 40`$.
- **BIA-O16** (from v007 O13). The fixed-defect generating function
  $`\sum_{r} P_{r}(\ell ) z^{r}`$. It is not needed for BIA-60 but remains of interest.
- **BIA-O6, BIA-O7** (local fields): deferred.

BIA-58 to BIA-65 apply classical tools to the UNNS ancestry recurrence:
- ballot words and Fuss–Catalan numbers (Raney's lemma);
- weighted counting (Rankin's trick);
- Legendre duality;
- enumerative coding.

Their literature priority has not been investigated.
