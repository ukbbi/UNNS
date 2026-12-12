# BIA-I v008 — Corrections

v001 to v007 are frozen. Nothing in them is changed by this release.

## 1. v007 BIA-57(b): where the information lies

v007 BIA-57(b) ends: "Almost all ancestry information sits in the arrangement of the
labels." That does not follow from what precedes it. The depth and first-step
results show only that those observations leave most of the information
unrevealed. They say nothing about how the remainder splits between label content
and label arrangement.

The statement is also false at computed sizes. For the uniform law on the
histories of $`2^{40}`$, the label multiset carries 12.93 of the 30.49 bits (42%;
BIA-65 b).

The correct statements are:
- coarse observations reveal a vanishing fraction of the information (BIA-62);
- at fixed defect, the information is asymptotically all arrangement (BIA-64);
- for the full ancestry law the limiting share is open (BIA-O15).

Thanks to the UNNS Research Collective review of v007 for the qualification.

## 2. v007 BIA-O13: resolved, and its "equivalently" withdrawn

BIA-60 and BIA-61 determine the $`O(\eta )`$ term of the endpoint spectrum and the exact
pressure constant. v007 called this "equivalently" the problem of the
generating function $`\sum_{r} P_{r}(\ell ) z^{r}`$ near $`z = 0`$. That equivalence was not
established. The second-order term is obtained without the generating function,
which remains a separate question (BIA-O16).

## 3. v007 BIA-52 and BIA-53: bounds superseded

The v007 endpoint bounds and pressure constants remain valid. They are superseded
by BIA-60 (narrower intervals at all 47 tabulated rationals) and BIA-61 (convergent
two-sided bounds with limit 1.363261…).

## 4. Review of v007: statements as adopted

- **BIA-58.** The all-word lower bound $`\mathrm{FC}(r) C(\ell - \lceil r/2\rceil , 3r)`$ and its proof are
  correct. "Sufficiently small defect density" is made explicit: $`\ell \ge 3r + \lceil r/2\rceil`$, i.e.
  $`\alpha \ge 7/16`$. The saturated histories are characterised exactly, and the bound is an
  equality for $`r \le 2`$.
- **BIA-59.** Correct as proposed. The weight $`a^{\sum \Delta}`$ must be at least 1, since
  histories need not end at 1; the review's use of $`\sum \Delta \ge 0`$ handles this. The bound
  is stated as $`W(u, c)`$ for all $`c \ge 1`$, and $`B(u) \to \kappa`$ is proved through the
  efficiencies $`\rho_{d}`$.
- **BIA-60.** Correct. The $`o(\eta )`$ remainder is sharpened to $`O(\eta^{\gamma})`$, with
  $`\gamma = 6 \log_{2} 5 - 12 = 1.9316`$.
- **BIA-61.** The constant $`6/(2^{8/3} \ln 2) = 1.363261\ldots`$ is confirmed. It is obtained
  directly from the weighted bound, with the remainder $`O((4/5)^{\theta})`$ and explicit
  bounds for $`\theta \ge 3`$.
- **BIA-62.** Correct as proposed. The exact values at $`k = 64`$ are tabulated.
- **BIA-63.** $`P(J = 3r) = 1 - O(1/\ell )`$ is correct but not sharp. No history has
  $`3r - 3 < J < 3r`$, so $`P(J = 3r) = 1 - O(\ell^{-3})`$, with exact limits
  $`\ell^{3}(1 - P) \to 6`$, 40, 126, 288 for $`r = 1`$ to 4.
- **BIA-64.** Correct, with $`H(M) = O(\ell^{-3} \log \ell )`$.
- **The example at $`\ell = 7`$, $`r = 2`$.** The three histories are admissible. They are all
  the saturated histories of $`2^{16}`$ of length 7, but only 3 of the $`A_{16,7} = 46`$.
  Saturation dominates only for larger $`\ell`$: $`P(J = 6) \ge 0.99`$ from $`\ell = 22`$.
- **BIA-65.** Proposed as an investigation. Part (a), a conditional code given
  depth, is proved. Part (b) records exact content shares for $`k \le 40`$.
