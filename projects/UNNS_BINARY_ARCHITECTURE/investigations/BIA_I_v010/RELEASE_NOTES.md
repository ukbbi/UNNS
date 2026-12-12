# BIA-I v010 — Release notes

Release date 2026-12-11. UNNS Research Collective.

Status: locally validated research release, verifier 12/12 PASS.

New results:

- **BIA-73.** Five-label resource conservation: multiplicities $`(\ell -3r+5b, r-4b, 2r-4b, b, 2b)`$;
  the complete 5-smooth label set {2, 3, 4, 5, 6, 9, 10, 16, 25, 81} (proved).
- **BIA-74.** Multi-resource buffer realisation theorem, with explicit failure probability
  (proved).
- **BIA-75.** Five-label multinomial entropy spectrum; new lower bounds on $`(7/18, 3/7]`$
  (proved).
- **BIA-76.** Optimal prime-5 density: $`\xi^{3} = m_{3}^{4} m_{4}^{4}/(4 m_{2}^{5})`$, unique, $`\xi^{*} \sim 32\eta^{8/3}`$
  (proved).
- **BIA-77.** $`s(1/2 - \eta ) = M(\eta ) + (96/\ln 2) \eta^{8/3} + O(\eta^{2.8441})`$ (proved; resolves v009
  O17).
- **BIA-78.** Third pressure coefficient $`3/(2^{19/9} \ln 2) = 1.001816\ldots`$, remainder
  $`O(2^{-0.474\theta})`$ (proved).
- **BIA-79.** Content versus arrangement: fixed-label content share vanishes (proved); the
  tail share stays near 0.105 for $`k \le 40`$ (investigation).
- **BIA-80.** Digit-level finite-state model of the nesting step, at most $`t^{2} + d - 2`$ states,
  label recovery from the binary pair (investigation, with proved size bound).

Checks V1–V12:

| check | subject |
|---|---|
| V1 | constants: $`\gamma , \kappa_{5}, 96/\ln 2`$, $`3/(2^{19/9} \ln 2)`$ |
| V2 | label table, conservation identities, all five-label histories with $`k \le 24`$, 5-smooth labels |
| V3 | exact five-label counts against brute force, the multinomial and $`S_{r}`$ |
| V4 | buffer blocks on integers; random middles with and without reserves |
| V5 | weighted bound on the frozen table; the 5, 6 terms of $`W`$ |
| V6 | optimal density equation and the entropy gain |
| V7 | rigorous squeeze of the $`\eta^{8/3}`$ coefficient |
| V8 | third pressure correction |
| V9 | content by label class against v008 |
| V10 | transducer model on all histories with $`k \le 20`$ |
| V11 | summary consistency |
| V12 | five-label bounds against the rigorous upper bounds |

Corrections: v009 O17 status; v009 BIA-71 conjecture reading (CORRECTIONS.md).

Frozen: v001 to v009 unchanged.
