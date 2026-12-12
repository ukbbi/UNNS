# BIA-I v007 — Corrections

v001 to v006 are frozen. Nothing in them is changed by this release.

## 1. v006 BIA-46: logical form of the differentiability question

v006 BIA-46 listed three statements as equivalent:

1. $`\Psi`$ is differentiable at 0.
2. The spectrum $`\bar{s}`$ has a unique maximiser $`\alpha^{*}`$.
3. The uniform depth law obeys $`L_{k}/k \to \alpha^{*}`$.

Statements 1 and 2 are equivalent by convex duality (v006 BIA-45 c), and they imply
3 (v006 BIA-42). The converse implication from 3 to 1 was not proved. A depth law
can concentrate at one value while a second population, smaller by a
subexponential factor, makes the limiting pressure nondifferentiable. The correct
form is

```math
\Psi \text{ differentiable at } 0 \iff \text{ unique } maximiser \Longrightarrow L_{k}/k \to \alpha^{*}.
```

It is recorded as BIA-56. The concentration theorem v006 BIA-42 is unaffected.
Thanks to the UNNS Research Collective review of v006 for identifying this.

## 2. v006 BIA-O11, right endpoint: resolved

v006 left open whether $`s(\alpha ) \to 0`$ as $`\alpha \uparrow 1/2`$; the envelope there gave only
$`s(1/2) \le 0.3081`$. BIA-52 shows $`s(1/2 - \eta ) = 6\eta \log_{2} (1/\eta ) + O(\eta )`$, so $`s`$ is
continuous at 1/2. The left endpoint remains open (BIA-55).

## 3. v006 README: dependency list

The v006 README says its scripts read the sibling BIA_I_v004 and BIA_I_v005
folders. They also need BIA_I_v001: the v004 module imports its factorisation
routine from v001. A copy of v006 without v001 fails on import. Keep all earlier
release folders side by side, as in the project layout.

## 4. Review of v006: statements as adopted

- The exceptional-step bound $`J \le 3r`$, its proof, and the maximal-depth formula
  $`1 + C(\ell -1, 3)`$ are correct as proposed (BIA-50, BIA-51).
- The endpoint law is stated with explicit two-sided bounds valid for
  $`6/13 \le \alpha < 1/2`$, rather than "sufficiently close to $`1/2"`$ (BIA-52).
- The pressure law $`\Psi (\theta ) = \theta /2 + \Theta (2^{-\theta /6})`$ is stated with explicit constants
  0.2449 and 2.3985 and explicit ranges of $`\theta`$ (BIA-53).
- The fixed-defect classification, proposed as an investigation, is proved:
  polynomials of degree exactly $`3r`$ with Fuss–Catalan leading coefficients, and
  explicit polynomials for $`r \le 4`$ (BIA-54).
