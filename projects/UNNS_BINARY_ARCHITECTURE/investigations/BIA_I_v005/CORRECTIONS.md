# Corrections to frozen releases

v001 to v004 are frozen. The corrections below concern the verification record
of v004 only. No value, certificate or theorem changes. Earlier corrections stand.

## 1. BIA-I v004, V9 — the check was vacuous

v004 verify_bia4.py compared the ancestry inequality only for $`k \ge 3 \cdot 26 = 78`$,
which is beyond the exact table $`(k \le 72)`$. It therefore made no comparison, and
its PASS carried no information. The register sentence in v004 BIA-25 ("V9
checks the inequality for $`L = 3`$ against the exact totals") is incorrect as a
description of what was checked.

Replacement (v005 V6): each closed walk of length 3 or 4 at the core 1 in
$`C_{200001}`$ now carries its exact realisation threshold, the least $`k`$ from which
every step is admissible. The two length-3 walks have thresholds 6 and 8. At
each $`k \le 72`$ the inequality is checked with exactly the walks admissible at that
$`k`$: 67 values of $`k`$, 0 failures. Every walk is also realised as a genuine history
from $`2^{\text{threshold}}`$. The mathematical statement of BIA-25 is unaffected.

## 2. BIA-I v004, V8 — floating-point evaluation of the series bound

v004 V8 evaluated $`\sum_{d\ge 2} ((d-1)/d^{2})^{1.547}`$ in binary floating point. The margin
(0.99817 against 1) is far larger than any rounding error, but the evaluation was
not itself rigorous. v005 V5 replaces it with correctly rounded 40-digit decimal
arithmetic, an explicit error allowance and an explicit tail bound
(v005 BIA-34). The upper bound $`2^{1.547}`$ of v004 BIA-29 is unchanged.

## 3. BIA-I v004, BIA-29 and BIA-O8 — status

The existence of $`\lambda`$, open in v004, is proved in v005 BIA-32. The v004 text is
retained as the record of the state at that release.

Source: UNNS Research Collective review of v004 (2026-12-11).
