# BIA-I v010 — Binary resource entropy and information composition

Tenth research release of UNNS_BINARY_ARCHITECTURE. v009 left one question open about the
endpoint law: is the prime-5 cycle only a better upper bound, or does it contribute to the
entropy? v010 shows that it contributes, finds the exact coefficient, and then looks at how
the information splits into content and arrangement.

Answers:

- **Five-label system.** Labels 2, 3, 4, 5, 6 conserve the three prime coordinates. Every
  history that uses them and ends at 1 has multiplicities
  (ℓ−3r+5b, r−4b, 2r−4b, b, 2b), one parameter b (BIA-73).
- **Admissibility is free.** For positive label densities, reserving blocks of size
  O(k^{2/3}) at both ends makes almost every arrangement admissible. The growth rate is
  exactly the multinomial entropy G (BIA-74, BIA-75). The construction also gives new lower
  bounds on s below the saturated range, e.g. s(2/5) ≥ 0.7196.
- **Prime-5 density.** The best density of labels 5 is the unique root of
  ξ^3 = m_3^4 m_4^4/(4 m_2^5), and ξ* = 32η^{8/3}(1 + 70η/3 + …) (BIA-76).
- **Exact fractional term.** s(1/2 − η) = M(η) + (96/ln 2) η^{8/3} + O(η^{2.8441}). The
  lower and upper bounds meet at 96/ln 2 = 138.4987 (BIA-77). This resolves v009 BIA-O17.
- **Third pressure term.** Ψ(θ) = θ/2 + 1.363261·2^{−θ/6} − 1.717602·2^{−θ/3} +
  1.001816·2^{−4θ/9} + O(2^{−0.474θ}) (BIA-78).
- **Content versus arrangement.** The content share of any fixed set of labels tends to 0
  (proved). The share of the tail labels d ≥ 7 stays near 0.105 for k ≤ 40, so whether the
  total content share vanishes remains open (BIA-79).
- **Digit-level model.** Each step is a finite-state transducer on binary digits with at most
  t^2 + d − 2 states, and the label is recovered from the binary pair (BIA-80).

Run with Python 3.10+ from this folder. It needs only the standard library, and it reads the
sibling BIA_I_v001 and v004 to v009 folders. The generator takes about five minutes and the
verifier under a minute:

    python scripts/run_bia10.py
    python scripts/verify_bia10.py

Or double-click RUN_BIA.bat on Windows.

## Files

- REGISTER.md: BIA-73 to BIA-80 with proofs; open problems.
- CORRECTIONS.md: v009 O17 status, v009 BIA-71 conjecture, the review's statements as adopted.
- scripts/bia10_common.py: five-label densities and entropy, the optimal density, rigorous
  weighted bounds with the constant 2^{5/9}, exact five-label counts, the transducer model.
- scripts/run_bia10.py, scripts/verify_bia10.py: generator and checks V1–V12.
- results/:
  - five_label_counts.csv
  - five_label_spectrum.csv
  - optimal_density.csv
  - eta83_squeeze.csv
  - pressure_third.csv
  - content_by_class.csv
  - transducer_states.csv
  - summary.json
  - verification.json
- reports/RESULTS.md: tables.
- SOURCE_PROVENANCE.md: inputs and classical references.
- MANIFEST.json: SHA-256 of every file, with the v001 to v009 manifest hashes.
