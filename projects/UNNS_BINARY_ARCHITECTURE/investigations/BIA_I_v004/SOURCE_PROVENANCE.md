# BIA-I v004 source provenance

Reference baseline: ukbbi/UNNS at commit 1b732b25ad0e939e9e444a68e273368023f1b157
(read-only).

| Used in | Source record |
|---|---|
| Backward nesting step, histories, powers-of-two fibre | [SIB-I v001 register](https://github.com/ukbbi/UNNS/blob/1b732b25ad0e939e9e444a68e273368023f1b157/projects/UNNS_INDUCED_STRUCTURES/investigations/SEQUENCES/SIB_I_v001/REGISTER.md) |
| Baselines | BIA-I v001 (frozen): BIA-03, power_history_totals.csv $`(k \le 48)`$, BIA-O2, Pollard-rho factorisation in scripts/bia_common.py. BIA-I v003 (frozen): BIA-16, BIA-22 (corrected wording). |
| BIA-23 to BIA-27 (programme, C0 certificate, values for $`k = 50`$ to 60) | UNNS Research Collective review of v003 (2026-12-11); every value is recomputed here |

Standard mathematics used without proof:

- $`L`$. Kalmár, "Über die mittlere Anzahl der Produktdarstellungen der Zahlen",
  Acta Sci. Math. (Szeged) 5 (1931), 95–107: the Dirichlet-series exponent method
  behind the upper bound of BIA-29.
- Perron–Frobenius theory of nonnegative matrices, used only to choose the gauge
  vectors. The certificates themselves do not depend on it.
