# BIA-I v009 — Coupled prime resources and the higher-order information spectrum

Ninth research release of UNNS_BINARY_ARCHITECTURE. v008 found the second-order
law of binary ancestry near maximal depth. Its error term was set by label 5, the
most efficient step after 3 and 4. v009 couples a 5-adic resource to the 3-adic
one, which settles the next order exactly. It also finds the second pressure
coefficient. No graph expansion is made; the work is analytic, with exact checks.

Answers:

- **Several primes.** Every finite set of odd primes gives a weighted bound
  $`A_{k,\ell} \le 2^{ur}(1+W)^\ell`$. A generating-function form bounds the pressure
  directly (BIA-66).
- **Second efficiency level.** With the optimal prime-5 weight
  $`\beta = (144/125)^{1/3}(32/27)^{2/9}`$, labels 5 and 6 share efficiency $`2^{-8/9}`$. All
  other labels $`d \ge 5`$ are below it. This is the efficiency of the 5-adic cycle
  {6, 6, 5}, which histories realise (BIA-67).
- **Saturated spectrum.** $`(1/k) \log_{2} S_{r}(\ell ) \to M(\eta )`$ exactly for $`3/7 < \alpha < 1/2`$. The
  proof uses the cycle lemma and Hoeffding's inequality (BIA-68).
- **Quadratic law.** The spectrum satisfies
  $`s(1/2 - \eta ) = 6\eta \log_{2} (1/\eta ) + (6 \log_{2} e - 16)\eta - (48/\ln 2)\eta^{2} + O(\eta^{8/3})`$. The
  bounds narrow at all 47 tabulated rationals; e.g. $`s(31/64) \in [0.42943, 0.43475]`$
  (BIA-69).
- **Pressure.** $`\Psi (\theta ) = \theta /2 + 1.363261 \cdot 2^{-\theta /6} - 1.717602 \cdot 2^{-\theta /3} + O(2^{-4\theta /9})`$.
  The saturated pressure $`P_{0}`$ is an exact lower bound (BIA-70).
- **Hierarchy.** The $`(p+1, p+1, p)`$ cycles give efficiency levels $`2^{-1/3}, 2^{-8/9}`$
  and $`2^{-10/9}`$ for $`p = 3`$, 5, 7. Only $`p = 3`$, 5, 7, 17 have both neighbours
  3-smooth (BIA-71, investigation).
- **Content share.** Whether label content carries a vanishing share of the full
  ancestry information remains open (BIA-72).

Run with Python $`3.10+`$ from this folder. It needs only the standard library, and it
reads the sibling BIA_I_v001 and v004 to v008 folders. The generator takes about two
and a half minutes and the verifier under a minute:

    python scripts/run_bia9.py
    python scripts/verify_bia9.py

Or double-click RUN_BIA.bat on Windows.

## Files

- REGISTER.md: BIA-66 to BIA-72 with proofs; open problems.
- CORRECTIONS.md: v008 O14 status, the v008 remainders and pressure upper form, and
  the review's statements as adopted.
- scripts/bia9_common.py: multi-prime weights, rigorous $`W(u; c_{3}, c_{5})`$, saturated
  rays, spectrum and pressure bounds.
- scripts/run_bia9.py, scripts/verify_bia9.py: generator and checks V1–V10.
- results/:
  - coupled_efficiencies.csv
  - prime_cycles.csv
  - saturated_spectrum.csv
  - endpoint_spectrum.csv
  - endpoint_asymptotics.csv
  - pressure_bounds.csv
  - summary.json
  - verification.json
- reports/RESULTS.md: tables.
- SOURCE_PROVENANCE.md: inputs and classical references.
- MANIFEST.json: SHA-256 of every file, with the v001 to v008 manifest hashes.
