# BIA-I v006 — Theorem and evidence register

**Binary ancestry pressure and the generative information spectrum**

Setting as in v005. $`A_{k,\ell}`$ is the number of backward nesting histories of $`2^{k}`$ of
length exactly $`\ell (0 \le \ell \le \lfloor k/2\rfloor ), F_{k} = \sum_\ell A_{k,\ell} = 1 + H(2^{k})`$, and
$`h_{\mathrm{BIA}} = \log_{2} \lambda`$ is the binary ancestry entropy rate of v005 BIA-34, with
$`\log_{2} (211/100) \le h_{\mathrm{BIA}} \le 1.547`$. For $`s > 1`$ put

```math
\sigma (s) = \sum_{d\ge 2} ((d-1)/d^{2})^{s},
```

which is finite exactly when $`s > 1`$. Numbering continues from v005 (BIA-30 to
BIA-38). v001 to v005 are frozen. The exact layers $`A_{k,\ell}, k \le 64`$, are read from
the frozen v005 table, whose hash V1 checks against the v005 manifest.

---

## BIA-39 — Depth-weighted ancestry partition function

**Status: DEFINITION.** For real $`\theta`$,

```math
Z_{k}(\theta ) = \mathbb{Q}_{2^k}(2^{\theta}) = \sum_\ell A_{k,\ell} 2^{\theta \ell}, \qquad P_{k}(\theta ) = \max_\ell A_{k,\ell} 2^{\theta \ell},
```

and the depth-weighted law of the history length $`L_{k}`$ is
$`p_{k,\theta}(\ell ) = A_{k,\ell} 2^{\theta \ell} / Z_{k}(\theta )`$. Negative $`\theta`$ favours short histories, $`\theta = 0`$ is
uniform counting $`(Z_{k}(0) = F_{k}, P_{k}(0) = P_{k})`$, and positive $`\theta`$ favours long
histories. Example: $`Q_{16}(t) = 1 + 2t + t^{2}`$, so $`Z_{4}(0) = 4`$ and the uniform law on
the four histories of 16 has depth probabilities 1/4, 1/2, 1/4.

## BIA-40 — Existence of the ancestry pressure

**Status: PROVED.** For every real $`\theta`$ the limit

```math
\Psi (\theta ) = \lim_{k\to \infty} (1/k) \log_{2} Z_{k}(\theta ) = \lim (1/k) \log_{2} P_{k}(\theta ) = \sup_{k\ge 1} (1/k) \log_{2} P_{k}(\theta )
```

exists and is finite, and $`\Psi (0) = h_{\mathrm{BIA}}`$.

Proof.

1. Multiplying the layer inequality $`A_{k+m, \ell +r} \ge A_{k,\ell} A_{m,r}`$ (v005 BIA-31) by
   $`2^{\theta (\ell +r)}`$ gives $`P_{k+m}(\theta ) \ge P_{k}(\theta ) P_{m}(\theta )`$.
2. $`P_{k}(\theta ) \ge A_{k,0} = 1`$, so $`\log_{2} P_{k}(\theta )`$ is a finite superadditive sequence.
3. $`P_{k}(\theta ) \le F_{k} 2^{\max (\theta ,0) k/2} \le C 2^{(1.547 + \max (\theta ,0)/2) k}`$, by v004 BIA-29 and
   $`\ell \le k/2`$. Fekete's lemma gives the limit of $`(1/k) \log_{2} P_{k}(\theta )`$, equal to the
   supremum and finite.
4. $`P_{k}(\theta ) \le Z_{k}(\theta ) \le (\lfloor k/2\rfloor + 1) P_{k}(\theta )`$, and $`\log (k/2 + 1)/k \to 0`$.

At $`\theta = 0`$ this is v005 BIA-32. V3 checks the weighted supermultiplicativity
exactly on 14,112 inequalities $`(\theta \in \{-2, -1, -1/2, 0, 1/2, 1, 2\}, k + m \le 64)`$, and
the sandwich for integer $`\theta \in [-2, 2]`$. There are no failures.

## BIA-41 — Shape of the pressure, finite-k identities and the Shannon decomposition

**Status: PROVED.**

(a) **Shape.**
- $`\Psi`$ is convex and continuous.
- $`\Psi`$ is nondecreasing, and $`\Psi (\theta ) - \theta /2`$ is nonincreasing, so both one-sided
  derivatives lie in $`[0, 1/2]`$.
- For every $`\theta`$:

  ```math
  \max (0, \theta /2, h_{\mathrm{BIA}} + \min (0, \theta /2)) \le \Psi (\theta ) \le \min ( 1.547 + \max (0, \theta /2), \inf_{s>1} [ s + \tfrac12 \max (0, \log_{2} \sigma (s) + \theta ) ] ).
  ```

  Proof.
  - Convexity: each $`(1/k) \log_{2} Z_{k}`$ is convex (it is a log-sum-exp), and pointwise
    limits of convex functions are convex. A finite convex function on $`\mathbb{R}`$ is
    continuous.
  - Monotonicity: $`Z_{k}`$ is nondecreasing in $`\theta`$, and $`Z_{k}(\theta ) 2^{-\theta \lfloor k/2\rfloor}`$ is
    nonincreasing in $`\theta`$.
  - Lower bound: $`A_{k,0} = 1`$ and $`A_{k,\lfloor k/2\rfloor} \ge 1 (V2)`$ give 0 and $`\theta /2`$. The bound
    $`h_{\mathrm{BIA}} + \min (0, \theta /2)`$ follows from the two monotonicity statements.
  - Upper bound: use $`Z_{k}(\theta ) \le \sum_\ell 2^{sk} (\sigma (s) 2^{\theta})^\ell`$ (BIA-43 a) with $`\ell \le k/2`$.

  results/pressure.csv tabulates rigorous lower and upper envelopes on
  $`\theta \in [-4, 4]`$. The lower envelope uses every finite $`k \le 64`$, through the Fekete
  supremum. The upper envelope uses rigorous decimal bounds on $`\sigma`$ at 116 values of $`s`$.
  At $`\theta = 0`$ the envelope is $`[1.077242, 1.547]`$.

(b) **Finite-k identities.**

```math
d/d\theta \log_{2} Z_{k}(\theta ) = E_{\theta}[L_{k}], \qquad d^2/d\theta^2 \log_{2} Z_{k}(\theta ) = \ln 2 \cdot Var_{\theta}(L_{k}).
```

Differentiate under the finite sum. V4 checks both at $`k \in \{16, 32, 64\}`$,
$`\theta \in \{-1, 0, 1\}`$, to relative error $`2\cdot 10^{-24}`$.

(c) **Shannon branch decomposition.** For any x, give each of its $`F(x)`$ histories
(the empty one included) probability $`1/F(x)`$. Write $`x_{d} = x(d-1)/d^{2}`$. The first
step is:

- termination, with probability $`p_\varnothing = 1/F(x)`$; or
- $`d`$, with probability $`p_{d} = F(x_{d})/F(x)`$.

Given $`d`$, the rest of the history is uniform on the $`F(x_{d})`$ histories of $`x_{d}`$.
Shannon's chain rule then gives

```math
\begin{aligned}
& \log_{2} F(x) = H_{\mathrm{branch}}(x) + \sum_{d} p_{d} \log_{2} F(x_{d}), \\
& H_{\mathrm{branch}}(x) = -p_\varnothing \log_{2} p_\varnothing - \sum_{d} p_{d} \log_{2} p_{d}.
\end{aligned}
```

On $`x = 2^{k}`$ the branches are $`d = 2^{j}`$, with $`x_{d} = 2^{k-2j}(2^{j} - 1)`$. V8 checks
$`F(2^{k}) = 1 + \sum_{j} F(2^{k-2j}(2^{j} - 1))`$ exactly for $`2 \le k \le 64`$, and the entropy
identity to $`5\cdot 10^{-48}`$.

results/entropy_decomposition.csv shows how small the first step's share is. At
$`k = 64`$, the first step carries 2.2436 of the 55.1042 bits, and the rest is
expected deeper ancestry. The most probable first step is $`d = 4`$ for all
$`16 \le k \le 64`$, with probability falling from $`0.390 (k = 16)`$ to $`0.326 (k = 64)`$.

More generally, if $`W`$ is a random history and $`X = W's`$ endpoint, then
$`H(W) = H(X) + H(W \mid X)`$, because $`X`$ is a function of $`W`$. $`H(W \mid X)`$ is the ancestry
information that the endpoint does not reveal.

## BIA-42 — Concentration of depth at every weighting

**Status: PROVED.** This strengthens the conditional law of large numbers proposed
in the review.

Let $`\theta`$ be real and write $`\Psi '_{-}(\theta ) \le \Psi '_{+}(\theta )`$ for the one-sided derivatives. For every
$`\varepsilon > 0`$ there are $`c > 0`$ and $`k_{0}`$ such that, for $`k \ge k_{0}`$,

```math
P_{\theta}( L_{k}/k \notin (\Psi '_{-}(\theta ) - \varepsilon , \Psi '_{+}(\theta ) + \varepsilon ) ) \le 2^{-ck}.
```

Hence $`E_{\theta}[L_{k}]/k`$ has all its limit points in $`[\Psi '_{-}(\theta ), \Psi '_{+}(\theta )]`$. Where $`\Psi`$ is
differentiable, $`L_{k}/k \to \Psi '(\theta )`$ exponentially fast and $`E_{\theta}[L_{k}]/k \to \Psi '(\theta )`$. A finite
convex function is differentiable outside a countable set, so this holds for all
but countably many $`\theta`$.

Proof (Chernoff). For $`\eta > 0`$ and $`a = \Psi '_{+}(\theta ) + \varepsilon`$,

```math
P_{\theta}(L_{k} \ge ak) \le 2^{-\eta ak} E_{\theta}[2^{\eta L_k}] = 2^{-\eta ak} Z_{k}(\theta + \eta ) / Z_{k}(\theta ),
```

whose exponent per unit $`k`$ tends to $`\Psi (\theta + \eta ) - \Psi (\theta ) - \eta a`$. Since
$`\Psi (\theta + \eta ) - \Psi (\theta ) = \eta \Psi '_{+}(\theta ) + o(\eta )`$, choose $`\eta`$ small enough that this exponent is at
most $`-\eta \varepsilon /2`$. The lower tail is the same with $`\eta < 0`$. The bound on the mean follows
because $`0 \le L_{k}/k \le 1/2`$.

The uniform-history case is $`\theta = 0`$. Whether $`\Psi`$ is differentiable there is BIA-46.

## BIA-43 — Layer upper bound, spectrum envelope and depth localization

**Status: PROVED.**

(a) For every $`s > 1`$, every positive integer x and every $`\ell \ge 0`$,

```math
A_{x,\ell} \le x^{s} \sigma (s)^\ell .
```

This holds for the actual counts; no divisibility condition is relaxed. Proof by
induction on $`\ell`$. The case $`\ell = 0`$ is $`1 \le x^{s}`$. For the step,

```math
A_{x,\ell} = \sum_{d^2\vert x} A_{x_d, \ell -1} \le \sigma^{\ell -1} \sum_{d^2\vert x} x^{s} ((d-1)/d^{2})^{s} \le x^{s} \sigma^\ell .
```

V6 checks all 3,264 layer values with $`k \le 64`$ at $`s \in \{1.015, 1.547, 3.88\}`$.

(b) **Spectrum envelope.** $`(1/k) \log_{2} A_{k,\ell} \le s + (\ell /k) \log_{2} \sigma (s)`$. Consequently
$`s(\alpha ) \le g(\alpha )`$ for the depth spectrum of BIA-44, where

```math
g(\alpha ) = \inf_{s>1} [ s + \alpha \log_{2} \sigma (s) ].
```

$`g`$ is concave and upper semicontinuous, being an infimum of affine functions of $`\alpha`$.

(c) **Depth localization.** Under the uniform law on the histories of $`2^{k}`$,

```math
P(L_{k} \le 0.0103 k) \to 0 \qquad \text{ and } \qquad P(L_{k} \ge 0.4336 k) \to 0,
```

both exponentially fast. Hence $`P(0.0103 < L_{k}/k < 0.4336) \to 1`$.

Proof.
1. $`\sum_{\ell \le \alpha k} A_{k,\ell} \le (\alpha k + 1) 2^{sk} \sigma (s)^{\alpha k}`$ when $`\sigma (s) \ge 1`$.
2. $`\sum_{\ell \ge \alpha k} A_{k,\ell} \le (k/2 + 1) 2^{sk} \sigma (s)^{\alpha k}`$ when $`\sigma (s) < 1`$.
3. $`F_{k} \ge C (211/100)^{k}`$ by the C3 certificate (v005 BIA-38).
4. With rigorous decimal upper bounds for $`\sigma`$:
   - $`s = 1.015`$, $`\alpha = 0.0103`$ gives the rate $`\le 1.0771684 < \log_{2} (211/100) = 1.0772429989\ldots`$
     (margin $`7.47\cdot 10^{-5}`$ bits per unit k);
   - $`s = 3.88`$, $`\alpha = 0.4336`$ gives $`\le 1.0768598`$ (margin $`3.83\cdot 10^{-4}`$).

The review's interval $`(0.01, 0.45)`$ is confirmed by V5. Its choice $`s = 1.02`$ has
margin $`1.11\cdot 10^{-3}`$, and $`\sigma (4) \le 0.009351 < 0.01`$ gives margin 0.111. The margins are
the decay rates, so the suppression is rigorous but becomes numerically visible only
for very large $`k`$. At $`k = 64`$ the uniform mass outside $`(0.0103, 0.4336)`$ is
$`9.4\cdot 10^{-5}`$, an observation and not a consequence of the theorem.

(d) **Subdifferential at uniform weighting.** Every $`\alpha \in \partial \Psi (0)`$ satisfies
$`g(\alpha ) \ge h_{\mathrm{BIA}} \ge \log_{2} (211/100)`$. Hence

```math
\partial \Psi (0) \subset (0.0103, 0.4336).
```

Proof.
1. Let $`\alpha \in \partial \Psi (0)`$. Then $`\Psi (\theta ) - \theta \alpha \ge \Psi (0) = h_{\mathrm{BIA}}`$ for all $`\theta`$.
2. By BIA-45 and (b), $`\Psi (\theta ) \le \sup_{\beta \in [0,1/2]} (g(\beta ) + \theta \beta )`$.
3. By Fenchel–Moreau for the concave upper semicontinuous $`g`$ on $`[0, 1/2]`$,
   $`\inf_{\theta} [ \sup_{\beta} (g(\beta ) + \theta \beta ) - \theta \alpha ] = g(\alpha )`$. Hence $`g(\alpha ) \ge h_{\mathrm{BIA}}`$.
4. For $`\alpha \le 0.0103`$, $`g(\alpha ) \le 1.015 + \alpha \log_{2} \sigma (1.015) \le 1.0771684 < \log_{2} (211/100)`$,
   since $`\sigma (1.015) > 1`$. For $`\alpha \ge 0.4336`$, $`g(\alpha ) \le 3.88 + \alpha \log_{2} \sigma (3.88) \le 1.0768598`$,
   since $`\sigma (3.88) < 1`$. So every $`\alpha \in \partial \Psi (0)`$ lies strictly between 0.0103 and 0.4336.
   $`\partial \Psi (0)`$ is nonempty because $`\Psi`$ is finite and convex.

By BIA-42, the uniform depth law concentrates on $`[\Psi '_{-}(0), \Psi '_{+}(0)]`$, which lies
inside this interval.

## BIA-44 — Rational-depth entropy spectrum

**Status: PROVED.** For rational $`\alpha = p/q \in [0, 1/2]`$ the limit

```math
s(\alpha ) = \lim_{n\to \infty} (1/(nq)) \log_{2} A_{nq, np} = \sup \{ (1/k) \log_{2} A_{k,\ell} : \ell /k = \alpha \}
```

exists, does not depend on the representation $`p/q`$, and satisfies $`0 \le s(\alpha ) \le g(\alpha )`$.
Also $`s(0) = s(1/2) = 0`$, and $`s`$ is concave under rational convex combinations.

Proof.
1. **Realisability.** $`A_{k,\ell} \ge 1`$ for all $`0 \le \ell \le \lfloor k/2\rfloor`$: repeat $`d = 2`$, so that
   $`2^{k} \leftarrow 2^{k-2} \leftarrow \ldots`$. (V2.)
2. **Limit.** By BIA-31, $`n \mapsto \log_{2} A_{nq,np}`$ is finite and superadditive, so
   Fekete's lemma gives the limit, equal to its supremum.
3. **Representation independence.** Two representations of $`\alpha`$ have sequences that
   are subsequences of the sequence over common multiples. So both limits equal the
   supremum over all $`(k, \ell )`$ with $`\ell /k = \alpha`$.
4. **Endpoints.** $`A_{k,0} = 1`$. For even $`k, A_{k,k/2} = 1`$ (the longest history is
   unique; v005 BIA-36).
5. **Concavity.** Take rational $`\alpha , \beta`$ and rational $`\lambda \in [0, 1]`$. Choose $`K`$ with $`\lambda K`$,
   $`\alpha \lambda K`$ and $`\beta (1-\lambda )K`$ integers. BIA-31 gives
   $`A_{K, (\lambda \alpha + (1-\lambda )\beta )K} \ge A_{\lambda K, \alpha \lambda K} A_{(1-\lambda )K, \beta (1-\lambda )K}`$. Take suprema over
   multiples of $`K`$.

results/spectrum_bounds.csv gives, for all 631 rationals $`\alpha \in [0, 1/2]`$ with
denominator $`\le 64`$:

- a rigorous lower bound $`\max_{k \le 64, \alpha k \in \mathbb{Z}} (1/k) \log_{2} A_{k,\alpha k}`$;
- the rigorous upper bound $`g(\alpha )`$, over 116 values of $`s`$.

The largest lower bound is $`s(21/64) \ge 0.8238`$. Two examples:

- $`s(1/3) \in [0.8204, 1.4543]`$;
- $`s(1/4) \in [0.7624, 1.5442]`$.

## BIA-45 — Pressure–spectrum variational identity and Legendre inversion

**Status: PROVED.**

(a) For every real $`\theta`$,

```math
\Psi (\theta ) = \sup_{\alpha \in \mathbb{Q} \cap [0,1/2]} ( s(\alpha ) + \theta \alpha ), \qquad \text{ in particular } \qquad h_{\mathrm{BIA}} = \sup_{\alpha} s(\alpha ).
```

Proof. By BIA-40,
$`\Psi (\theta ) = \sup_{k} (1/k) \log_{2} P_{k}(\theta ) = \sup_{k,\ell} [ (1/k) \log_{2} A_{k,\ell} + \theta \ell /k ]`$. Group the
pairs $`(k, \ell )`$ by $`\alpha = \ell /k`$ and use BIA-44.

(b) For rational $`\alpha \in (0, 1/2)`$,

```math
s(\alpha ) = \inf_{\theta} ( \Psi (\theta ) - \theta \alpha ).
```

Proof.
1. $`s`$ is bounded and concave under rational combinations. So for rationals $`a < b < c`$
   its chord slopes decrease, and $`s`$ is Lipschitz on the rationals of every compact
   subinterval of $`(0, 1/2)`$.
2. It therefore extends uniquely to a continuous concave function on $`(0, 1/2)`$.
   Write $`\bar{s}`$ for its upper semicontinuous concave extension to $`[0, 1/2]`$.
3. By (a), $`\Psi`$ is the convex conjugate of $`-\bar{s}`$ (extended by $`-\infty`$ outside [0, 1/2]); the
   supremum over rationals equals the supremum over $`[0, 1/2]`$ by continuity along
   segments.
4. Fenchel–Moreau gives $`\bar{s}(\alpha ) = \inf_{\theta} (\Psi (\theta ) - \theta \alpha )`$, and $`\bar{s} = s`$ at interior rationals.

(c) Consequently $`\partial \Psi (0) = argmax \bar{s}`$. The uniform ancestry population sits at the
depth (or depths) of largest spectral entropy.

## BIA-46 — Differentiability at uniform weighting

**Status: OPEN.**

Is $`\Psi`$ differentiable at $`\theta = 0`$? By BIA-45(c), the following are equivalent:

- $`\Psi`$ is differentiable at $`\theta = 0`$;
- the spectrum $`\bar{s}`$ attains its maximum $`h_{\mathrm{BIA}}`$ at a single depth $`\alpha^{*}`$;
- the uniform depth law obeys $`L_{k}/k \to \alpha^{*} (\text{ BIA }-42)`$.

Known: $`\alpha^{*}`$ (or the set of maximisers) lies in $`(0.0103, 0.4336)`$ (BIA-43 d). Finite-k
evidence:

- $`(1/64) \log_{2} Z_{64}`$ has derivative $`E_{0}[L_{64}]/64 = 0.328265`$ at $`\theta = 0`$.
- $`Var_{0}(L_{64})/64 = 0.0665`$, decreasing in $`k`$.

## BIA-47 — Exact typical depth and a central limit theorem

**Status: OPEN.**

The question is whether $`\alpha^{*} = 1/3`$, and whether $`(L_{k} - \alpha^{*} k)/\sqrt{k}`$ has a Gaussian limit
under the uniform law. Exact data:

| $`k`$ | mean/k | sd | $`sd/\sqrt{k}`$ |
|---|---|---|---|
| 48 | 0.3253 | 1.866 | 0.269 |
| 60 | 0.3278 | 2.014 | 0.260 |
| 64 | 0.3283 | 2.063 | 0.258 |

The mean ratio is increasing and below 1/3, and $`sd/\sqrt{k}`$ is slowly decreasing. Neither
the value 1/3 nor a $`\sqrt{k}`$ fluctuation scale is established.

---

## Open problems

- **BIA-O8** (v004): the value of $`\lambda`$. The bounds are $`2.11 \le \lambda \le 2.9221`$.
- **BIA-O9** (v005): does $`\lambda = \sup_{B} \beta^{*}(B)`$?
- **BIA-O10** (v005) is now made precise as BIA-46 and BIA-47.
- **BIA-O11.** Is $`s`$ continuous at the endpoints, for example $`s(\alpha ) \to 0`$ as $`\alpha \downarrow 0`$?
  The envelope $`g`$ gives only $`g(0+) = 1`$. What is $`\lim_{\theta \to -\infty} \Psi (\theta )`$?
- **BIA-O12.** Depth-weighted certificates. Lower bounds on $`\Psi (\theta )`$ for $`\theta \ne 0`$ could
  be certified by the odd-core method with step weights $`\beta^{\delta} 2^{\theta}`$, sharpening the
  envelopes of BIA-41(a).
- **BIA-O6, BIA-O7** (local-field questions) remain deferred.

The statements BIA-39 to BIA-45 are deductions from classical tools (Fekete,
Chernoff, Fenchel–Moreau, Shannon's chain rule) applied to the UNNS ancestry
recurrence. Their literature priority has not been investigated.
