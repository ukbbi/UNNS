# BIA-I v009 — Corrections

v001 to v008 are frozen. Nothing in them is changed by this release.

## 1. v008 BIA-O14: resolved through the quadratic order

BIA-O14 asked for the next-order endpoint term. BIA-69 resolves it:

```math
s(1/2 - \eta ) = M(\eta ) + O(\eta^{8/3}),
```

and $`M`$ has the quadratic coefficient $`-48/\ln 2`$. Whether $`\eta^{8/3}`$ is the true order of
$`s - M`$ is the new problem BIA-O17.

## 2. v008 BIA-58(c) and BIA-60: remainders superseded

These v008 statements remain valid:
- $`s \ge M(\eta ) - O(\eta^{2})`$ for $`\alpha \ge 7/16`$ (BIA-58 c);
- $`s = M + O(\eta^{\gamma})`$ with $`\gamma = 1.9316`$ (BIA-60).

They are superseded:
- BIA-68 gives $`s \ge M(\eta )`$ with no loss, on the larger range $`3/7 < \alpha < 1/2`$;
- BIA-69 gives the remainder $`O(\eta^{8/3})`$.

## 3. v008 BIA-61: the upper form is not sharp at second order

The v008 expansion $`\Psi = \theta /2 + \tfrac12 \log_{2} (1 + \kappa 2^{-\theta /6}) + O((4/5)^{\theta})`$ remains true. Its
remainder is coarser than $`2^{-\theta /3}`$, so the discrepancy below lies inside it.

The v008 upper bound $`\theta /2 + \tfrac12 \log_{2} (1 + W)`$ expands as
$`\theta /2 + z/(2 \ln 2) - z^{2}/(4 \ln 2) + \ldots`$, with $`z = \kappa 2^{-\theta /6}`$. The true second
coefficient is $`-\kappa^{2}/(3 \ln 2)`$ (BIA-70). So the v008 form cannot resolve the
second-order term. The generating-function bound BIA-66(b) replaces it. The
leading constant $`6/(2^{8/3} \ln 2)`$ is unchanged.

## 4. Review of v008: statements as adopted

- **BIA-66.** Correct as proposed. The generating-function form (b) is added; the
  pressure needs it.
- **BIA-67.** The review's inequality $`\sup_{d\ge 5} \tilde{\rho}_{d} \le 3/5 < 2^{-2/3}`$ and its proof
  with the weight 9/8 are correct. They were re-verified in exact rationals.
  - The exact supremum is $`\tilde{\rho}_{6} = (5/8)(27/32)^{2/3} = 0.558071`$, not attained at $`d = 5`$.
  - So the exponent available from the weight 9/8 is $`3 \log_{2} (1/0.558071) = 2.5244`$,
    better than the stated 2.2109.
  - The optimal weight $`\beta = (144/125)^{1/3}(32/27)^{2/9}`$ equalises labels 5 and 6 at
    $`2^{-8/9}`$, giving the exponent 8/3.
- **BIA-68.** The statement and the reserved-block proof are correct for
  $`4/9 < \alpha < 1/2`$. With Hoeffding's inequality for the hypergeometric suffix counts,
  the same construction covers $`3/7 < \alpha < 1/2`$.
- **BIA-69.** The expansion and the coefficient $`-48/\ln 2 = -69.2493619627`$ are
  confirmed. The remainder $`O(\eta^{2.2109})`$ is correct; it is sharpened to $`O(\eta^{8/3})`$.
- **BIA-70.** The saturated pressure equation, and the constants 1.363261387946 and
  1.717601719182, are confirmed.
  - The expansion holds with remainder $`O((3/5)^{\theta /2})`$ as stated, and with
    $`O(2^{-4\theta /9})`$ under the optimal weight.
  - It requires the upper bound in the generating-function form BIA-66(b). With the
    v008 form $`\tfrac12 \log_{2} (1 + W)`$, the second coefficient would come out as
    $`-\kappa^{2}/(4 \ln 2)`$.
- **BIA-71.** Adopted as an investigation. The $`(p+1, p+1, p)`$ cycles, the
  3-smooth-twin condition and the prime-7 level are recorded.
- **BIA-72.** Adopted as open (BIA-O15).

Thanks to the UNNS Research Collective review of v008 for the coupled-weight
programme.
