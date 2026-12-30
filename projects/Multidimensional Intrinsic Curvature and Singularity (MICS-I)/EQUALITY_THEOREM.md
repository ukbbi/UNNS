# MICS-I: equality in the sharp lower bound

**UNNS Research Collective.** Supplement to version 012.1, 30 December 2026.

Theorem 12.18 of [version 012.1](MICS-I_v012.1/mics_i_v0121.pdf) bounds the critical exponent of every singular integer member of the basis-plus-one-direction family from below:

```math
q^*(d) \ge 1 + \frac{1}{2A}, \qquad A = \max_i |d_i| .
```

Corollary 12.20 gives a sufficient condition for equality, and Observation 12.21 leaves the converse open. This note gives the necessary and sufficient condition.

## Theorem

Let $`d`$ be a singular integer member of the family, with any fixed positive factorized weights, and let $`\nu`$ be the number of its nonzero entries. Let $`a`$ be the list of the $`\nu`$ numbers $`|d_i| \ne 0`$ followed by one extra entry $`1`$.

**$`q^*(d) = 1 + 1/(2A)`$ if and only if, after one entry equal to $`A`$ is removed from $`a`$, three of the remaining entries have a signed sum equal to $`+1`$ or $`-1`$.**

The three entries are taken at distinct positions; their values may coincide. The observable is the operator norm.

## Notation

The notation is that of Theorem 12.16. Put $`n = \nu + 1`$. After the sign normalisation all nonzero entries of $`d`$ are positive, and $`a`$ has $`n`$ entries with $`a_n = 1`$. For a sign vector $`\sigma`$ and an index $`m`$ write $`b_l = \sigma_l a_l`$ and

```math
P(\sigma,m) = \Big\lbrace L \in [0,1]^n : L_m = 1,\ \sum_l b_l L_l = 0 \Big\rbrace, \qquad V(L) = \tfrac12 \Big( \sum_l L_l - 1 \Big).
```

The number $`\rho(L)`$ is the largest of $`0`$ and the following candidates, all indices being different from $`m`$:

- $`D_{ij} = L_i + L_j - 1`$, for $`i \ne j`$ with $`b_i + b_j + b_m \ne 0`$;
- $`M_{ijk} = L_i + (L_j + L_k)/2 - 1`$, for distinct $`i, j, k`$.

By Theorem 12.16, $`q^*(d)`$ is the minimum of $`V/\rho`$ over the vertices $`L`$ with $`\rho(L) > 0`$ of all the polytopes $`P(\sigma,m)`$. A vertex has at most one coordinate strictly between $`0`$ and $`1`$. Every candidate is at most $`1`$, so $`\rho \le 1`$.

## Proof

### The case A = 1

All nonzero entries of $`d`$ have absolute value $`1`$. A singular member then has $`\nu \ge 3`$ (Theorem 12.22), so $`a`$ consists of at least four entries $`1`$. Removing one leaves three, and $`1 + 1 - 1 = 1`$, so the condition holds. The lower bound is $`3/2`$ (Theorem 12.18) and so is the upper bound (Theorem 12.22). Hence equality holds.

### Necessity for A > 1

Let $`L`$ be a vertex that attains $`q^*`$. Let $`c`$ be the number of coordinates other than $`L_m`$ that equal $`1`$, and let $`x`$ be the fractional coordinate, if there is one.

| Case | Estimate | Compared with $`1 + 1/(2A)`$ |
|---|---|---|
| $`c \ge 3`$ | $`V \ge 3/2`$ and $`\rho \le 1`$, so $`V/\rho \ge 3/2`$ | strictly larger |
| $`c = 2`$, no $`x`$ | $`\rho \le 1/2`$ and $`V = 1`$, so $`V/\rho \ge 2`$ | strictly larger |
| $`c = 2`$, with $`x`$ | $`V = 1 + x/2`$ and $`\rho \le 1`$ | equality possible |
| $`c = 1`$, with $`x`$ | $`\rho \le x`$ and $`V = (1 + x)/2`$ | strictly larger |
| $`c = 1`$ without $`x`$, or $`c = 0`$ | $`\rho = 0`$ | does not occur |

Two lines of the table need an argument.

**Case $`c = 2`$, no $`x`$.** Let $`i`$ and $`j`$ be the two further full coordinates. The balance relation reads $`b_m + b_i + b_j = 0`$, which excludes the candidate $`D_{ij}`$. Every other candidate is at most $`1/2`$.

**Case $`c = 1`$, with $`x`$.** Let $`i`$ be the further full coordinate and $`k`$ the fractional one. Then $`D_{ik} = x`$, and every other candidate is at most $`x`$. Since $`x`$ is a multiple of $`1/a_k`$ and $`a_k \le A`$, we have $`x \le 1 - 1/A`$. Therefore

```math
\frac{V}{\rho} \ge \frac{1+x}{2x} \ge 1 + \frac{1}{2(A-1)} > 1 + \frac{1}{2A}.
```

So equality forces $`c = 2`$ with a fraction. Then $`V/\rho \ge 1 + x/2 \ge 1 + 1/(2A)`$, with equality only if $`\rho = 1`$ and $`x = 1/A`$. Let $`i, j`$ be the further full coordinates and $`k`$ the fractional one. The balance relation is

```math
b_m + b_i + b_j + b_k x = 0 .
```

Here the sum of the first three terms is an integer, so $`x = p/a_k`$ for a positive integer $`p`$. From $`p/a_k = 1/A`$ and $`a_k \le A`$ it follows that $`p = 1`$ and $`a_k = A`$. Hence the signed sum of $`a_m, a_i, a_j`$ is $`+1`$ or $`-1`$.

### Sufficiency for A > 1

Let $`a_k = A`$, and let $`h, i, j`$ be three other positions with signs such that $`s = \varepsilon_h a_h + \varepsilon_i a_i + \varepsilon_j a_j`$ is $`+1`$ or $`-1`$. Give $`h, i, j`$ the level $`1`$ with these signs, give $`k`$ the level $`1/A`$ with sign $`-s`$, and give all other positions the level $`0`$. The balance relation holds, since $`s - s \cdot A \cdot (1/A) = 0`$. With $`m = h`$ this is a vertex of $`P(\sigma,h)`$, because only one coordinate is fractional. The candidate $`D_{ij}`$ equals $`1`$ and is admitted, since $`b_h + b_i + b_j = s \ne 0`$. Therefore $`\rho = 1`$ and

```math
V = \tfrac12 \Big( 3 + \tfrac1A - 1 \Big) = 1 + \frac{1}{2A}.
```

The lower bound of Theorem 12.18 gives equality. ∎

**A minimising ray.** In the coordinates of the family the profile above is the ray $`x = t u`$, where $`u_l`$ equals $`\varepsilon_l`$ for $`l \in \lbrace h, i, j \rbrace`$, equals $`-s/A`$ for $`l = k`$, and is $`0`$ otherwise, the positions $`l`$ running over $`1`$ to $`\nu`$. The logit at position $`n`$ then takes its prescribed value automatically.

## Consequences

**Three nonzero entries.** For $`a \le b \le c`$ (the absolute values), equality holds exactly when $`b - a = 0`$ or $`2`$, with no restriction on the size of the entries. Indeed, after removing $`c`$ the list is $`(a, b, 1)`$, and $`|\pm a \pm b \pm 1| = 1`$ is possible only in those two cases. This proves for all heights what Observation 12.21 records for entries up to $`14`$.

**Relation to Corollary 12.20.** When one of the three entries is the extra $`1`$, the condition says that the other two differ by $`0`$ or $`2`$. This is Corollary 12.20. The remaining cases are signed sums of three coefficients of $`d`$.

**Two nonzero entries.** After the removal only two entries remain, so the bound is never attained.

**Examples.**

| $`d`$ | signed sum | $`q^*`$ |
|---|---|---|
| $`(2,3,6,6)`$ | $`2 + 3 - 6 = -1`$ | $`13/12`$, on $`u = (1, 1, -1, 1/6)`$ |
| $`(4,7,10,20)`$ | $`4 + 7 - 10 = 1`$ | $`41/40`$, on $`u = (1, 1, -1, -1/20)`$ |
| $`(6,6,17)`$ | $`6 - 6 + 1 = 1`$ | $`35/34`$ |
| $`(3,4,13)`$ | none | $`14/13`$, above $`27/26`$ |

## Exact checks

The criterion was compared with the formula of Theorem 12.16, in exact rational arithmetic, on all sorted positive directions in the following ranges.

| $`\nu`$ | entries up to | singular directions | equality cases | disagreements |
|---|---|---|---|---|
| 2 | 40 | 818 | 0 | 0 |
| 3 | 30 | 4960 | 871 | 0 |
| 4 | 14 | 2380 | 1768 | 0 |
| 5 | 8 | 792 | 791 | 0 |

The frozen circuit evaluator, which does not use Theorem 12.16, returns $`27/26`$, $`14/13`$ and $`35/34`$ for $`(3,5,13)`$, $`(3,4,13)`$ and $`(6,6,17)`$ with unit weights, as the criterion predicts.

To repeat the comparison, run the following from `MICS-I_v012.1/code` (standard library only):

```python
import itertools
from fractions import Fraction
from thresh import q_star

def criterion(d):
    a = list(d) + [1]
    a.remove(max(d))
    return any(abs(x + s*y + t*z) == 1
               for x, y, z in itertools.combinations(a, 3)
               for s in (1, -1) for t in (1, -1))

for nu, top in ((2, 40), (3, 30), (4, 14), (5, 8)):
    singular = equal = bad = 0
    for d in itertools.combinations_with_replacement(range(1, top + 1), nu):
        q = q_star(d)
        if q is None:
            continue
        hit = q == 1 + Fraction(1, 2 * max(d))
        singular += 1
        equal += hit
        bad += hit != criterion(d)
    print(nu, top, singular, equal, bad)
