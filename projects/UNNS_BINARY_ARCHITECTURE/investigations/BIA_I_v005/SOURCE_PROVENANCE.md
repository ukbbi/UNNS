# BIA-I v005 source provenance

Reference baseline: ukbbi/UNNS at commit 1b732b25ad0e939e9e444a68e273368023f1b157
(read-only).

| Used in | Source record |
|---|---|
| Backward nesting step and histories | [SIB-I v001 register](https://github.com/ukbbi/UNNS/blob/1b732b25ad0e939e9e444a68e273368023f1b157/projects/UNNS_INDUCED_STRUCTURES/investigations/SEQUENCES/SIB_I_v001/REGISTER.md) |
| Baselines | BIA-I v004 (frozen): BIA-23 to BIA-29, power_history_totals.csv, scripts/bia4_common.py, scripts/certify.c. BIA-I v001 (frozen): factorisation routine. |
| BIA-30 to BIA-32 (concatenation, supermultiplicativity, existence by Fekete's lemma), BIA-35 recurrence, verification refinements | UNNS Research Collective review of v004 (2026-12-11); proofs checked and generalised here |

Standard mathematics used without proof:

- $`M`$. Fekete, "Über die Verteilung der Wurzeln bei gewissen algebraischen
  Gleichungen mit ganzzahligen Koeffizienten", Math. $`Z`$. 17 (1923), 228–249:
  subadditive (superadditive) lemma.
- Perron–Frobenius theory of irreducible nonnegative matrices (BIA-33 (b)).
- Python decimal module: ln and exp are correctly rounded (General Decimal
  Arithmetic Specification).
