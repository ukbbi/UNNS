# BIA-I v008 — Binary generative information and exact endpoint asymptotics

Eighth research release of UNNS_BINARY_ARCHITECTURE. v007 found that near maximal
depth, binary ancestry is organised by a defect budget and by Fuss–Catalan words of
the steps 4 and 3. v008 turns that structure into exact asymptotic laws. It also
separates where the ancestry information resides.

Answers:

- **Saturated histories.** They are exactly the words in 2, 3, 4 satisfying a
  3-adic ballot condition and a 2-adic suffix condition. Every one of the FC(r)
  ballot words contributes, giving $`A_{2\ell +r,\ell} \ge \mathrm{FC}(r) C(\ell - \lceil r/2\rceil , 3r)`$ (BIA-58).
- **Upper bound.** A weight on the prime 3 gives $`A_{k,\ell} \le 2^{ur}(1+W)^\ell`$. Labels 3
  and 4 are the most efficient steps, with efficiency $`2^{-1/3}`$ each; label 5 is next
  at 16/25 (BIA-59).
- **Endpoint spectrum.** The spectrum near maximal depth is known to second order:
  $`s(1/2 - \eta ) = 6\eta \log_{2} (1/\eta ) + (6 \log_{2} e - 16)\eta + O(\eta^{1.93})`$. The two-sided bounds
  are much narrower than in v007; e.g. $`s(31/64) \in [0.4244, 0.4408]`$ (BIA-60).
- **Pressure.** The pressure has an exact asymptotic law,
  $`\Psi (\theta ) = \theta /2 + \tfrac12 \log_{2} (1 + \kappa 2^{-\theta /6}) + O((4/5)^{\theta})`$, with $`\kappa^{3} = 27/4`$. Hence
  $`2^{\theta /6}(\Psi - \theta /2) \to 6/(2^{8/3} \ln 2) = 1.363261`$ (BIA-61).
- **Coarse observations.** Depth and first step together reveal at most
  $`2 \log_{2} (\lfloor k/2\rfloor +1)`$ bits of the $`\Theta (k)`$ total; at $`2^{64}`$, 5.30 of 55.10 (BIA-62).
- **Fixed defect.** No history has $`3r - 3 < J < 3r`$, so non-saturated histories are
  a fraction $`O(\ell^{-3})`$. Their label content is asymptotically fixed, and the
  information is all arrangement (BIA-63, BIA-64).
- **Conditional code.** A history of $`2^{64}`$ can be coded given its depth in 52.48 bits
  on average.
- **Full ancestry law.** Label content still carries 42% of the information at
  $`2^{40}`$. Whether that share vanishes is open (BIA-65, BIA-O15).

Run with Python $`3.10+`$ from this folder. It needs only the standard library, and it
reads the sibling BIA_I_v001, v004, v005, v006 and v007 folders. The generator takes
about three minutes and the verifier under a minute:

    python scripts/run_bia8.py
    python scripts/verify_bia8.py

Or double-click RUN_BIA.bat on Windows.

## Files

- REGISTER.md: BIA-58 to BIA-65 with proofs; open problems.
- CORRECTIONS.md: the wording of v007 BIA-57(b); v007 O13; the review's
  statements as adopted.
- scripts/bia8_common.py: saturated counts, label-multiset and depth-resolved
  recursions, conditional code, rigorous $`W(u, c)`$, spectrum and pressure bounds.
- scripts/run_bia8.py, scripts/verify_bia8.py: generator and checks V1–V12.
- results/:
  - fixed_defect_saturation.csv $`(r \le 4, \ell \le 110)`$
  - saturated_polynomials.csv
  - endpoint_spectrum.csv
  - endpoint_asymptotics.csv
  - pressure_bounds.csv
  - coarse_observations.csv
  - conditional_code.csv
  - label_content.csv
  - summary.json
  - verification.json
- reports/RESULTS.md: tables.
- SOURCE_PROVENANCE.md: inputs and classical references.
- MANIFEST.json: SHA-256 of every file, with the v001 to v007 manifest hashes.
