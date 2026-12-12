# BIA-I v006 — Corrections and clarifications

v001 to v005 are frozen. Nothing in them is changed by this release.

## 1. v005: description of the C3 graph (clarification, no file change)

The review points out that the C3 certificate's odd-core cutoff is $`B = 16{,}000{,}001`$,
while the strongly connected component used has 367,936 vertices and 2,906,796
edges. The v005 files already state this correctly (v005 REGISTER.md, BIA-38).
The summary that accompanied the v005 delivery described the cutoff as the number
of vertices. That was wrong; the register is correct.

## 2. v005: BIA-O10 restated

v005 BIA-O10 asked whether the normalised mean depth converges. v006 BIA-42 shows
that the uniform depth law concentrates on the subdifferential $`\partial \Psi (0)`$. BIA-43(d)
places that set inside $`(0.0103, 0.4336)`$. The question that remains is now BIA-46
(is $`\partial \Psi (0)`$ a single point?) and BIA-47 (its value, and fluctuations).

## 3. Statements in the review of v005, as adopted here

- **Layer bound.** The review introduced $`A_{k,\ell} \le 2^{sk} \sigma (s)^\ell`$ as "ignoring the
  divisibility constraints temporarily". The inequality holds for the actual counts
  of every integer x, with no relaxation. Divisibility only makes the true counts
  smaller (BIA-43 a).
- **Law of large numbers.** The review proved concentration at $`\theta`$ wherever $`\Psi`$ is
  differentiable. The same Chernoff argument gives concentration on
  $`[\Psi '_{-}(\theta ), \Psi '_{+}(\theta )]`$ at every $`\theta`$, without assuming differentiability (BIA-42).
- **Localization.** The interval $`(0.01, 0.45)`$ is confirmed. It is sharpened to
  $`(0.0103, 0.4336)`$ (BIA-43 c). Both versions have small decay rates. At the review's
  $`s = 1.02`$ the suppression is $`1.11\cdot 10^{-3}`$ bits per unit $`k`$, so it is rigorous but not
  visible at the exact sizes $`k \le 64`$.
- **Spectrum.** The existence of $`s(\alpha )`$ needs $`A_{k,\ell} \ge 1`$ for every $`\ell \le \lfloor k/2\rfloor`$. This
  holds through the chain of $`d = 2`$ steps (BIA-44, V2).
- **Pressure–spectrum identity.** The review's form is proved, together with the
  Legendre inversion at interior rationals (BIA-45).
