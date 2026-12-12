# BIA-I v009 — Theorem and evidence register

**Coupled prime resources and the higher-order information spectrum**

Setting as in v005 to v008. A history of $`2^{k}`$ of length $`\ell`$ is a sequence of steps
$`x \leftarrow x(d-1)/d^{2} (d \ge 2, d^{2} \mid x)`$, determined by its labels $`d_{1}`$, …, $`d_\ell`$, ending at
$`x_\ell`$. Notation:

- $`A_{k,\ell}`$: number of histories by length; $`r = k - 2\ell`$: defect.
- $`\varepsilon (d) = \log_{2} (d^{2}/(4(d-1)))`$: excess cost.
- $`\Delta_{p}(d) = v_{p}(d-1) - 2v_{p}(d)`$: change of the p-adic valuation under step $`d`$, for an
  odd prime $`p`$. (v008 wrote $`\Delta`$ for $`\Delta_{3}`$.)
- $`\kappa = 3\cdot 2^{-2/3}, \kappa^{3} = 27/4`$; $`\mathrm{FC}(r) = C(3r, r)/(2r+1)`$.
- $`S_{r}(\ell )`$: number of saturated histories of $`2^{2\ell +r}`$ of length $`\ell`$ (v008 BIA-58).
- $`M(\eta ) = \alpha H_{2}(6\eta /\alpha ) + 2\eta \log_{2} (27/4)`$, $`\alpha = 1/2 - \eta`$.
- $`s(\alpha )`$: depth spectrum (v006 BIA-44); $`\Psi (\theta )`$: pressure (v006 BIA-40).

New constants:

```math
\begin{aligned}
& \beta = (144/125)^{1/3} (32/27)^{2/9} = 1.088632000139\ldots \qquad (\text{ prime }-5 \text{ weight per unit } u) \\
& \rho^{*} = 2^{-8/9} = 0.540029869446\ldots \qquad (\text{ second efficiency level }) \\
& -48/\ln 2 = -69.249361962671\ldots \qquad (\text{ quadratic coefficient }) \\
& -\kappa^{2}/(3 \ln 2) = -1.717601719182\ldots \qquad (\text{ second pressure coefficient })
\end{aligned}
```

Numbering continues from v008 (BIA-58 to BIA-65). v001 to v008 are frozen.

All seven proposals of the UNNS Research Collective review of v008 are adopted.
Four are sharpened:

- BIA-67: the review's prime-5 weight 9/8 is replaced by the optimal weight $`\beta`$. The
  remainder exponent becomes 8/3 instead of $`3 \log_{2} (5/3) = 2.2109`$.
- BIA-68: the saturated spectrum is proved on $`3/7 < \alpha < 1/2`$ instead of $`4/9 < \alpha < 1/2`$.
- BIA-69: the quadratic law holds with remainder $`O(\eta^{8/3})`$.
- BIA-70: the remainder is $`O(2^{-4\theta /9})`$. This needs a generating-function form of
  the upper bound (BIA-66 b); the v008 form is not sharp at second order.

---

## BIA-66 — General multi-prime resource inequality

**Status: PROVED** (deductive, as proposed).

(a) Let $`\mathcal{P}`$ be a finite set of odd primes, $`c_{p} \ge 1`$ for $`p \in \mathcal{P}`$, and $`u \ge 0`$. Put

```math
W(u; c) = \sum_{d\ge 3} (4(d-1)/d^{2})^{u} \prod_{p\in \mathcal{P}} c_{p}^{\Delta_p(d)}.
```

If $`u' = u - \sum_{p} \log_{p} c_{p} > 1`$, then $`W`$ is finite, and for all $`k`$ and $`\ell`$

```math
A_{k,\ell} \le 2^{ur} (1 + W(u; c))^\ell .
```

Proof.
1. The state starts at $`2^{k}`$, so $`v_{p}(x_{0}) = 0`$. Each step changes $`v_{p}`$ by $`\Delta_{p}(d)`$, so
   $`\sum_{i} \Delta_{p}(d_{i}) = v_{p}(x_\ell ) \ge 0`$.
2. $`\sum \varepsilon (d_{i}) = r - \log_{2} x_\ell`$ (v007 BIA-48). Hence the product of the weights
   $`(4(d_{i}-1)/d_{i}^{2})^{u} \prod c_{p}^{\Delta_p(d_i)}`$ along a history equals
   $`2^{-ur} x_\ell^{u} \prod c_{p}^{v_p(x_\ell )}`$, which is at least $`2^{-ur}`$.
3. Label 2 has weight 1. Summing over all words of length $`\ell`$ gives
   $`(1 + W)^\ell \ge A_{k,\ell} 2^{-ur}`$.
4. Finiteness: $`\prod c_{p}^{\Delta_p(d)} \le \prod c_{p}^{v_p(d-1)} \le (d-1)^{\sum \log_p c_p}`$, so the d-th
   term is at most $`4^{u} d^{-u'}`$.

(b) **Generating-function form.** For $`P > 0`$, put $`Z_{k}(\theta ) = \sum_\ell A_{k,\ell} 2^{\theta \ell}`$. Then

```math
\sum_{k} 2^{-Pk} Z_{k}(\theta ) \le (1 - 2^{-P})^{-1} \sum_\ell [2^{\theta -2P} (1 + W(P; c))]^\ell .
```

Hence $`\Psi (\theta ) \le P`$ whenever $`2^{\theta -2P}(1 + W(P; c)) < 1`$.

Proof.
1. Write $`2^{-Pk} = 2^{-2P\ell} x_\ell^{-P} \prod (4(d_{i}-1)/d_{i}^{2})^{P}`$.
2. By step 1 of (a), the product is at most $`\prod w_{P}(d_{i})`$, where
   $`w_{P}(d) = (4(d-1)/d^{2})^{P} \prod c_{p}^{\Delta_p(d)}`$.
3. Fix a word. Its admissible $`k`$ are those for which $`x_\ell = 2^{k} \prod (d_{i}-1)/d_{i}^{2}`$ is an
   integer. Consecutive admissible $`k`$ double $`x_\ell`$, and $`x_\ell \ge 1`$, so
   $`\sum_{k} x_\ell^{-P} \le 1/(1 - 2^{-P})`$.
4. Sum over words of length $`\ell`$, then over $`\ell`$.

This form is sharper than v008 BIA-59(b), which used $`\ell \le k/2`$ term by term.

**Checks.**
- V3: for all 112,351 histories of $`2^{k}`$ with $`1 \le k \le 24`$, checked exactly:
  - $`\prod 4(d-1)/d^{2} = x_\ell 2^{-r}`$;
  - $`\sum \Delta_{p} = v_{p}(x_\ell )`$ for $`p = 3`$, 5, 7;
  - both per-history weight inequalities with $`u = P = 2`$ and $`c_{3}, c_{5}, c_{7} = 3/2`$, 5/4, 7/6.
- V4: the bound on all 1,089 nonzero entries of the frozen v005 table, with the
  BIA-67 weights.

## BIA-67 — Coupled prime-3/prime-5 efficiency separation

**Status: PROVED.** The review's version is proved, and the optimal weighting is
determined.

Take $`c_{3} = c_{3}(u) = 2^{1/3}(32/27)^{u/3}`$ (v008) and $`c_{5} = w^{u}`$ with $`w \ge 1`$. Then

```math
W(u; c) = \sum_{d\ge 3} 2^{\Delta_3(d)/3} \tilde{\rho}_{d}(w)^{u}, \qquad \tilde{\rho}_{d}(w) = (4(d-1)/d^{2})(32/27)^{\Delta_3(d)/3} w^{\Delta_5(d)}.
```

$`\tilde{\rho}_{3} = \tilde{\rho}_{4} = 2^{-1/3}`$ for every $`w`$, and their terms sum to $`\kappa 2^{-u/3}`$.

(a) **Review weight $`w = 9/8`$.**
- The review's argument is correct and verified in exact rationals (V2):
  - $`(32/27)^{4} < 3`$ and $`(9/8)^{12} < 5`$, so $`a = \log_{3} (32/27)/3 + \log_{5} (9/8) < 1/6`$;
  - $`\tilde{\rho}_{d} \le 4(d-1)^{1+a}/d^{2} < 4\cdot 10^{-5/6} < 3/5`$ for $`d \ge 10`$;
  - $`d = 5`$, …, 9 are checked by cubing.
- Hence $`\sup_{d\ge 5} \tilde{\rho}_{d} \le 3/5 < 2^{-2/3}`$.
- The exact supremum is smaller. It is attained at $`d = 6`$:
  $`\tilde{\rho}_{6}(9/8) = (5/8)(27/32)^{2/3} = 0.5580707`$, then $`\tilde{\rho}_{7} = 0.5183350`$ and
  $`\tilde{\rho}_{5} = 0.5056790`$.

(b) **Optimal weight.**
- $`\tilde{\rho}_{5}(w) = (16/25) w^{-2}`$ decreases in $`w`$, and $`\tilde{\rho}_{6}(w) = (5/9)(27/32)^{2/3} w`$ increases.
- They are equal exactly when $`w^{3} = (144/125)(32/27)^{2/3}`$, that is $`w = \beta`$.
- At $`w = \beta`$:

  ```math
  \tilde{\rho}_{5} = \tilde{\rho}_{6} = \rho^{*} = 2^{-8/9}, \qquad \text{ since } \tilde{\rho}_{5}^{9} = (16/81)^{3} (27/32)^{4} = 2^{-8} \text{ exactly }.
  ```

- For $`d \ge 7`$, $`\tilde{\rho}_{d} < \rho^{*}`$:
  - next are $`\tilde{\rho}_{7} = (24/49)(32/27)^{1/3} = 0.518335`$ and $`\tilde{\rho}_{8} = 7/16`$;
  - for $`d \ge 10`$, $`\tilde{\rho}_{d} < 4\cdot 10^{a-1} = 0.5086`$, with $`a = \log_{3} (32/27)/3 + \log_{5} \beta = 0.104315`$.
- So, with $`c_{3}`$ fixed as above, no choice of $`w`$ makes $`\sup_{d\ge 5} \tilde{\rho}_{d}`$ smaller than $`\rho^{*}`$,
  and $`w = \beta`$ attains it.

(c) **Cycle reading.**
- $`2^{-8/9}`$ is the $`c_{3}\text{-weighted}`$ efficiency of the 5-adic cycle {6, 6, 5}: two steps
  $`d = 6`$ create $`5^{2}`$, and $`d = 5`$ consumes it. On the cycle the 5-weights cancel.
- The cycle is realised by histories:
  - the label multiset {4, 4, 4, 4, 6, 6, 5} takes $`2^{k}`$ to $`2^{k-18}`$ for every $`k \ge 20`$, in
    exactly three orders, the first being $`(4, 4, 4, 4, 6, 6, 5)`$;
  - it is inadmissible from $`2^{18}`$ and $`2^{19}`$;
  - the excess is 4 over 7 steps.
- Example from $`2^{20}`$: $`2^{20} \to 3^{4}\cdot 2^{4} \to 180 \to 25 \to 4`$.

(d) **Consequence.** Put $`E(u) = W(u; c_{3}(u), \beta^{u}) - \kappa 2^{-u/3}`$. Then

```math
0 \le E(u) \le E(u_{0}) \cdot 2^{-8(u-u_0)/9} \qquad (u \ge u_{0} = 3).
```

This holds term by term, because $`\tilde{\rho}_{d} \le \rho^{*}`$ for $`d \ge 5`$.

**Checks.**
- V1: $`\beta`$, the cubed identities, and $`\tilde{\rho}_{5} = \tilde{\rho}_{6} = \rho^{*}`$ to 45 digits.
- V2:
  - the review's inequalities in exact rationals;
  - the tail constant;
  - the direct maximum over $`5 \le d \le 2{,}000`$.
- V9: the realisations.
- results/coupled_efficiencies.csv tabulates all three weightings. The suprema over
  $`5 \le d \le 20{,}000`$ are:

| weighting | supremum |
|---|---|
| v008 (prime 3 only) | 16/25 at $`d = 5`$ |
| 9/8 | 0.558071 at $`d = 6`$ |
| $`\beta`$ | 0.540030 at $`d = 5`$ and $`d = 6`$ |

## BIA-68 — Exact saturated-history spectrum

**Status: PROVED.** The range is extended from the review's $`4/9 < \alpha`$ to $`3/7 < \alpha`$.

Let $`\alpha = p/q \in (3/7, 1/2)`$ be rational, and take $`k = qn`$, $`\ell = pn`$, $`r = k - 2\ell`$. Then

```math
\lim_{n\to \infty} (1/k) \log_{2} S_{r}(\ell ) = M(1/2 - \alpha ).
```

Consequently $`s(\alpha ) \ge M(1/2 - \alpha )`$ on $`(3/7, 1/2)`$.

Proof.
1. **Upper bound.** Saturated histories are words with $`r`$ labels 3, $`2r`$ labels 4, and 2
   elsewhere (v008 BIA-58). So $`S_{r}(\ell ) \le C(\ell , 3r) C(3r, r)`$. Since $`r/k \to 2\eta`$ and
   $`3r/\ell \to 6\eta /\alpha`$, this gives the exponent $`M`$.
2. **Construction.** Put $`B = \lceil \sqrt{\ell}\rceil`$. Reserve the last $`B`$ positions for label 2. Place $`r`$
   labels 3, $`2r`$ labels 4 and $`\ell - B - 3r`$ labels 2 uniformly at random in the first $`\ell - B`$
   positions. Such a word is saturated if both of these hold:
   - (i) every suffix of its 3/4 subsequence has $`n_{4} \le 2n_{3}`$;
   - (ii) every suffix has $`2n_{2} + 4n_{4} - n_{3} \ge 0`$.
3. **Condition (i).** It holds with probability exactly $`1/(2r+1)`$, by the cycle lemma.
4. **Condition (ii).** Consider a suffix that reaches $`m`$ free positions, with $`X`$ labels 3
   among them.
   - Then $`2n_{2} + 4n_{4} \ge 2B + 2(m - X`$).
   - So (ii) can fail only if $`X > 2(m + B)/3`$.
   - $`X`$ is hypergeometric with mean $`m\cdot r/(\ell - B) \le m/3`$, because $`3r \le \ell - B`$.
   - By Hoeffding's inequality for sampling without replacement, the probability is at
     most $`\exp (-2(m + 2B)^{2}/(9m)) \le \exp (-2m/9 - 8B/9)`$.
   - Summing over $`m \ge 1`$ gives at most $`4.02 e^{-8B/9}`$.
5. **Combination.** Therefore

   ```math
   S_{r}(\ell ) \ge C(\ell - B, 3r) C(3r, r) (1/(2r+1) - 5 e^{-8B/9}).
   ```

   The bracket is positive for large $`\ell`$, and $`B = o(\ell )`$, so the exponent is again $`M`$.
6. **Range.** $`3/7 < \alpha`$ is exactly $`6\eta < \alpha`$, i.e. $`3r < \ell`$ asymptotically.
7. **Remark.** The review's version bounds the failure by $`2^{m}(1/4)^{2m/3}`$. That bound
   is correct, but it needs $`\alpha > 4/9`$.

**Evidence** (results/saturated_spectrum.csv). $`S_{r}(\ell )`$ is computed exactly by the
v008 suffix recursion along five rays. The values of $`(1/k) \log_{2} S_{r}`$ increase towards
$`M`$ along every ray. At the largest computed point:

| $`\alpha`$ | $`n`$ | $`(1/k) \log_{2} S_{r}`$ | $`M(\eta )`$ | Hoeffding bound |
|---|---|---|---|---|
| 10/23 | 20 | 0.524197 | 0.563244 | 0.402294 |
| 4/9 | 40 | 0.622240 | 0.666667 | 0.549261 |
| 7/15 | 30 | 0.611370 | 0.643432 | 0.585030 |
| 15/32 | 10 | 0.585966 | 0.627314 | 0.556701 |
| 31/64 | 5 | 0.394929 | 0.429433 | 0.380946 |

**Observation** (not claimed). The ratio $`S_{r}(\ell )/(\mathrm{FC}(r) C(\ell , 3r))`$ seems to tend to a
positive constant along each ray: 0.0804, 0.2217, 0.5601, 0.5908, 0.8053 at the last
computed points.

**Checks.**
- V5:
  - the reserved-block construction is enumerated exhaustively in five cases: the
    ballot share is exactly $`1/(2r+1)`$, failures lie within the Hoeffding sum, and the
    construction gives at most $`S_{r}(\ell )`$;
  - 310 exact hypergeometric tails are checked against the exponential bound;
  - the ray rows are recomputed.

## BIA-69 — Quadratic endpoint entropy law

**Status: PROVED.** The remainder is sharpened from $`O(\eta^{2.2109})`$ to $`O(\eta^{8/3})`$.

As $`\eta \downarrow 0`$,

```math
\begin{aligned}
& s(1/2 - \eta ) = M(\eta ) + O(\eta^{8/3}), \qquad 0 \le s - M, \\
& = 6\eta \log_{2} (1/\eta ) + (6 \log_{2} e - 16) \eta - (48/\ln 2) \eta^{2} + O(\eta^{8/3}).
\end{aligned}
```

Proof.
1. **Lower bound.** $`s \ge M`$ by BIA-68.
2. **Upper bound.** Use BIA-66(a) with the weights of BIA-67. This gives
   $`s \le 2\eta u + \alpha \log_{2} (1 + \kappa 2^{-u/3} + E(u))`$.
   - Take $`t = 6\eta /\alpha`$ and $`u = 3 \log_{2} (\kappa (1 - t)/t)`$.
   - Without $`E`$, the expression equals $`M(\eta )`$ (v008 BIA-60).
   - $`E`$ adds at most $`\alpha E(u)/\ln 2 = O(2^{-8u/9}) = O(t^{8/3}) = O(\eta^{8/3})`$.
3. **Expansion.** Write $`h(x) = x \log_{2} x`$. Then

   ```math
   \alpha H_{2}(6\eta /\alpha ) = -h(6\eta ) - h(1/2 - 7\eta ) + h(1/2 - \eta ).
   ```

   - With $`h'(1/2) = 1/\ln 2 - 1`$ and $`h''(1/2) = 2/\ln 2`$,
     $`-h(1/2 - 7\eta ) + h(1/2 - \eta ) = 6\eta (1/\ln 2 - 1) + (1 - 49)\eta^{2}/\ln 2 + O(\eta^{3})`$.
   - $`-h(6\eta ) = 6\eta \log_{2} (1/\eta ) - 6\eta \log_{2} 6`$.
   - Adding $`2\eta \log_{2} (27/4)`$, the linear coefficient is $`6 \log_{2} e - 16`$, and the quadratic
     coefficient is $`-48/\ln 2`$.

**Evidence** (results/endpoint_asymptotics.csv, $`\eta = 2^{-5}`$, …, $`2^{-30}`$).
- Normalise each bound as (bound $`- 6\eta \log_{2} (1/\eta ) - (6 \log_{2} e - 16)\eta )/\eta^{2}`$. At
  $`\eta = 2^{-30}`$ this gives:
  - lower bound: $`-69.249362`$;
  - upper bound: $`-69.249203`$;
  - $`-48/\ln 2 = -69.249362`$.
- (upper $`- M)/\eta^{8/3}`$ decreases monotonically from 441.3 to 167.0.

**Explicit bounds** (results/endpoint_spectrum.csv). All 47 rationals with
denominator $`\le 64`$ improve:

| $`\alpha`$ | v008 bounds | v009 bounds |
|---|---|---|
| 6/13 | $`[0.632465, 0.771504]`$ | $`[0.673452, 0.753309]`$ |
| 15/32 | $`[0.603217, 0.685074]`$ | $`[0.627313, 0.670068]`$ |
| 31/64 | $`[0.424494, 0.440705]`$ | $`[0.429432, 0.434744]`$ |
| 27/55 | $`[0.295582, 0.300627]`$ | $`[0.297142, 0.298215]`$ |
| 31/63 | $`[0.268255, 0.272051]`$ | $`[0.269430, 0.270153]`$ |

This resolves v008 BIA-O14 through the quadratic order.

## BIA-70 — Two-term pressure correction

**Status: PROVED.** The remainder is $`O(2^{-4\theta /9})`$, using the generating-function
upper bound.

(a) For $`\theta > 0`$ let $`P_{0}(\theta )`$ be the root of

```math
2^{2P-\theta} = 1 + \kappa 2^{-P/3}
```

(the saturated pressure). Then, for $`\theta \ge 3`$ (lower bounds rounded down and upper
bounds rounded up in the table below),

```math
P_{0}(\theta ) \le \Psi (\theta ) \le P_{0}(\theta ) + R(\theta )/(2 \ln 2), \qquad R(\theta ) = E(P_{0}(\theta )) = O(2^{-4\theta /9}).
```

(b) Consequently

```math
\begin{aligned}
& \Psi (\theta ) = \theta /2 + (\kappa /(2 \ln 2)) 2^{-\theta /6} - (\kappa^{2}/(3 \ln 2)) 2^{-\theta /3} + O(2^{-4\theta /9}) \\
& = \theta /2 + 1.363261387946 \cdot 2^{-\theta /6} - 1.717601719182 \cdot 2^{-\theta /3} + O(2^{-4\theta /9}).
\end{aligned}
```

Proof.
1. **Lower bound, inequality.** $`\Psi (\theta ) \ge s(\alpha ) + \theta \alpha \ge M(1/2 - \alpha ) + \theta \alpha`$ on $`(3/7, 1/2)`$,
   by v006 BIA-45 and BIA-68. By Gibbs' inequality,
   $`H_{2}(t) + t \log_{2} (\kappa 2^{-u/3}) \le \log_{2} (1 + \kappa 2^{-u/3})`$. Multiply by $`\alpha`$, and recall
   $`2\eta \log_{2} (27/4) = \alpha t \log_{2} \kappa`$. This gives, for every $`u`$,

   ```math
   M(\eta ) \le 2\eta u + \alpha \log_{2} (1 + \kappa 2^{-u/3}).
   ```

2. **Lower bound, value of the supremum.** At $`u = P_{0}`$,
   $`2\eta P_{0} + \alpha (\theta + \log_{2} (1 + \kappa 2^{-P_0/3})) = 2\eta P_{0} + 2\alpha P_{0} = P_{0}`$. So the bound in step 1
   gives $`\sup_{\alpha} (M + \theta \alpha ) \le P_{0}`$. Equality holds at $`t/(1 - t) = \kappa 2^{-P_0/3}`$, i.e. at
   $`\alpha^{*} = 1/(2 + t/3) \in (3/7, 1/2)`$. Rationals approach $`\alpha^{*}`$, so $`\Psi \ge P_{0}`$.
3. **Upper bound.**
   - Apply BIA-66(b) with $`c_{3}(P)`$ and $`\beta^{P}`$. For $`P \ge P_{0}`$, each term of $`E(P)`$ decreases
     in $`P`$, so $`E(P) \le R`$.
   - Put $`g(P) = 2^{2P-\theta} - 1 - \kappa 2^{-P/3}`$. Then $`g(P_{0}) = 0`$ and $`g'(P) \ge 2 \ln 2`$ for
     $`P \ge P_{0} \ge \theta /2`$.
   - So any $`P > P_{0} + R/(2 \ln 2)`$ satisfies $`2^{2P-\theta} > 1 + \kappa 2^{-P/3} + R`$, and hence
     $`\Psi \le P`$.
   - $`R = O(\rho^{*}\{\}^{P_0}) = O(2^{-8P_0/9}) \le O(2^{-4\theta /9})`$.
4. **Expansion.** Put $`P_{0} = \theta /2 + \delta`$ and $`z = \kappa 2^{-\theta /6}`$. Then
   $`2\delta \ln 2 = \ln (1 + z 2^{-\delta /3}) = z - (2/3)z^{2} + O(z^{3})`$. So
   $`\delta = z/(2 \ln 2) - z^{2}/(3 \ln 2) + O(2^{-\theta /2})`$.

**Evidence** (results/pressure_bounds.csv). At $`\theta = 3`$, …, 200 the computed bounds are:
- the rigorous lower bound, which equals $`P_{0}`$ up to rationalisation of $`\alpha^{*}`$;
- the rigorous upper bound, obtained by Decimal bisection and confirmed strictly.

| $`\theta`$ | $`\Psi`$ lower | $`\Psi`$ upper | width |
|---|---|---|---|
| 10 | 5.317601998 | 5.372208205 | $`5.5e-2`$ |
| 20 | 10.120821381 | 10.123866610 | $`3.0e-3`$ |
| 40 | 20.013255194 | 20.013262050 | $`6.9e-6`$ |
| 100 | 50.000013104102461 | 50.000013104102516 | $`5.4e-14`$ |
| 200 | 100.000000000125963 | 100.000000000125964 | $`7.4e-26`$ |

- width $`\cdot 2^{4\theta /9} \le 1.55`$ for $`20 \le \theta \le 150`$.
- The second coefficient $`(\Psi - \theta /2 - 1.363261 \cdot 2^{-\theta /6}) 2^{\theta /3}`$ equals $`-1.717602`$ at
  $`\theta = 200`$ for both bounds.
- Every interval lies inside the v008 interval.

**On the review's formulation.** The review states the expansion with remainder
$`O((3/5)^{\theta /2})`$. That remainder is correct as an order, given BIA-67(a). But the
upper bound must be taken in the form of BIA-66(b). The v008 form
$`\theta /2 + \tfrac12 \log_{2} (1 + W)`$ expands as $`z/(2 \ln 2) - z^{2}/(4 \ln 2)`$, so its second coefficient
is $`-\kappa^{2}/(4 \ln 2)`$, not $`-\kappa^{2}/(3 \ln 2)`$.

## BIA-71 — General prime-resource weighting hierarchy

**Status: INVESTIGATION** (exact facts are proved; the hierarchy as a whole is
conjectural).

1. **Cycles $`(p+1, p+1, p)`$.**
   - $`\Delta_{p}`$ sums to zero on the cycle, and the change of $`\Delta_{3}`$ is absorbed by the $`c_{3}`$
     weight. A prime $`q \ge 5`$ other than $`p`$ is moved exactly when $`q`$ divides $`p - 1`$ or
     $`p + 1`$; it cannot divide both, so these changes never cancel. When no such $`q`$
     exists, the $`c_{3}\text{-weighted}`$ efficiency is exactly a power of 2.
   - This happens exactly when $`p - 1`$ and $`p + 1`$ are both of the form $`2^{a} 3^{b}`$.
   - For $`p = 3`$, 5, 7, 17 the efficiencies satisfy $`\rho^{9} = 2^{-3}, 2^{-8}, 2^{-10}, 2^{-22}`$.
     These are orders 1, 8/3, 10/3 and 22/3 in units of $`3 \log_{2} (1/\rho )`$.
   - Integers $`n`$ with $`n \pm 1`$ both 3-smooth below $`10^{30}`$ are 2, 3, 5, 7, 17. Størmer's
     theorem makes the list finite.
   - results/prime_cycles.csv covers all primes $`p \le 47`$.
2. **Third level.**
   - Add a prime-7 weight $`w_{7}`$ per unit $`u`$, with $`w_{7}^{3} = (24/49)(32/27)^{1/3}/(7/16)`$,
     i.e. $`w_{7} = 1.0581425`$.
   - Then $`\tilde{\rho}_{7} = \tilde{\rho}_{8} = 2^{-10/9} = 0.4629374`$, the efficiency of the 7-cycle {8, 8, 7}.
   - The next label is $`d = 11`$, with $`\tilde{\rho}_{11} = 0.3598783`$ (computed for $`9 \le d \le 20{,}000`$).
3. **Ladder.** The efficiency levels are $`2^{-1/3}`$ (labels 3 and 4), $`2^{-8/9}`$ (labels 5
   and 6), $`2^{-10/9}`$ (labels 7 and 8), and then $`d = 11`$.
4. **Conjecture.** $`s - M`$ has an asymptotic expansion whose successive corrections
   are governed by these levels: $`\eta^{8/3}`$, then $`\eta^{10/3}`$, up to logarithmic factors.

## BIA-72 — Full ancestry content versus arrangement

**Status: OPEN** (BIA-O15 restated; no new computation).

For the uniform law on the histories of $`2^{k}`$:
- $`H(W) = \log_{2} F(2^{k})`$ grows linearly in $`k`$ (v005).
- $`H(M)`$, the entropy of the label multiset, is recorded in v008 results/label_content.csv:

| $`k`$ | 8 | 16 | 24 | 32 | 40 |
|---|---|---|---|---|---|
| $`H(M)`$ | 3.5725 | 6.3519 | 8.9339 | 11.0329 | 12.9329 |
| $`H(M)/H(W)`$ | 0.874 | 0.686 | 0.571 | 0.483 | 0.424 |

The increments of $`H(M)`$ per 8 steps of $`k`$ are 2.78, 2.58, 2.10 and 1.90. They are
decreasing, which is consistent with sublinear growth of $`H(M)`$, but it is not
evidence of a limit. The question is whether lim $`H(M)/H(W)`$ exists, and whether it is
0. It needs an analytic handle on the joint law of label counts, not larger
enumeration. Computing $`k = 48`$ exceeds the memory of the present method.

---

## Open problems

- **BIA-O8** (v004): the value of $`\lambda`$, $`2.11 \le \lambda \le 2.9221`$.
- **BIA-O9** (v005): $`\lambda = \sup_{B} \beta^{*}(B)`$?
- **BIA-O11 / BIA-55** (v006, v007): the shallow endpoint of the spectrum.
- **BIA-56** (v007): unique typical depth.
- **BIA-O12** (v006): depth-weighted certificates.
- **BIA-O14** (v008): resolved through the quadratic order by BIA-69.
- **BIA-O15**: content share; see BIA-72.
- **BIA-O16** (v008): the fixed-defect generating function $`\sum_{r} P_{r}(\ell ) z^{r}`$.
- **BIA-O17. Order of the first correction.** Is $`s(1/2 - \eta ) - M(\eta ) \asymp \eta^{8/3}`$?
  - The 5-cycle is realisable (BIA-67 c). Inserting it into saturated words should
    give a matching lower bound of order $`\eta^{8/3}`$.
  - This needs a count of saturated words with one extra cycle, uniform in the
    defect.
- **BIA-O18. Saturated constant.** Does $`S_{r}(\ell )/(\mathrm{FC}(r) C(\ell , 3r))`$ converge along rays?
  If so, to what (BIA-68 observation)?
- **BIA-O6, BIA-O7** (local fields): deferred.

BIA-66 to BIA-72 apply classical tools to the UNNS ancestry recurrence:
- weighted counting (Rankin's trick) with several primes;
- the cycle lemma;
- Hoeffding's inequality;
- Gibbs' inequality and Legendre duality;
- Størmer's theorem.

Their literature priority has not been investigated.
