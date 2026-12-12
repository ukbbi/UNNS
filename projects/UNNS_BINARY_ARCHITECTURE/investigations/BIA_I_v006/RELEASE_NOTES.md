# BIA-I v006 — Release notes

Release date 2026-12-11. UNNS Research Collective.

Status: locally validated research release, verifier 9/9 PASS.

New results:

- BIA-39: depth-weighted partition function $`Z_{k}(\theta ) = \mathbb{Q}_{2^k}(2^{\theta})`$ (definition).
- BIA-40: existence of the pressure $`\Psi (\theta )`$ for every real $`\theta`$ (proved).
- BIA-41: shape of $`\Psi`$, rigorous envelopes, finite-k derivative identities, and the
  Shannon branch decomposition (proved).
- BIA-42: depth concentration on $`[\Psi '_{-}(\theta ), \Psi '_{+}(\theta )]`$ at every $`\theta`$, with no
  differentiability assumption (proved).
- BIA-43: $`A_{x,\ell} \le x^{s} \sigma (s)^\ell`$, the spectrum envelope $`g`$, localization
  $`(0.0103, 0.4336)`$ of uniform depths, and $`\partial \Psi (0) \subset (0.0103, 0.4336)`$ (proved).
- BIA-44: rational-depth entropy spectrum $`s(\alpha )`$ (proved).
- BIA-45: $`\Psi (\theta ) = \sup_{\alpha} (s(\alpha ) + \theta \alpha )`$ and Legendre inversion (proved).
- BIA-46 and BIA-47: uniqueness and value of the typical depth, central limit
  theorem (open).

Checks V1–V9:

- V1: layer table integrity against v005.
- V2: realisability of every depth.
- V3: weighted supermultiplicativity and the sandwich.
- V4: derivative identities.
- V5: rigorous localization margins (the review's and the sharpened).
- V6: layer upper bound on all exact layers.
- V7: envelope consistency and recomputation.
- V8: Shannon decomposition.
- V9: summary consistency.

Frozen: v001 to v005 unchanged. No new large computation; the C3 certificate of
v005 is used as a recorded result.
