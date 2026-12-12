# BIA-I v006 — Source provenance

Authorship: UNNS Research Collective. Reference repository ukbbi/UNNS at commit
1b732b25ad0e939e9e444a68e273368023f1b157 (read-only):
https://github.com/ukbbi/UNNS/tree/1b732b25ad0e939e9e444a68e273368023f1b157

Internal inputs (frozen):

- BIA_I_v005/results/ancestry_polynomials.csv: the exact layers $`A_{k,\ell}, k \le 64`$.
  V1 checks its SHA-256 against the v005 manifest and recomputes it.
- BIA_I_v005/scripts/bia5_common.py: rigorous decimal bound for $`\sigma (s)`$, layer
  recursion. It in turn uses BIA_I_v004/scripts/bia4_common.py (odd-core recursion).
- v005 BIA-38: the C3 certificate, giving $`h_{\mathrm{BIA}} \ge \log_{2} (211/100)`$.

Classical tools:

- $`M`$. Fekete, Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen
  mit ganzzahligen Koeffizienten, Math. $`Z`$. 17 (1923) 228–249 (superadditive limits).
- $`C`$. $`E`$. Shannon, A mathematical theory of communication, Bell System Technical
  Journal 27 (1948) 379–423 and 623–656 (entropy, chain rule).
- $`H`$. Chernoff, A measure of asymptotic efficiency for tests of a hypothesis based on
  the sum of observations, Ann. Math. Statist. 23 (1952) 493–507 (exponential
  moment bounds).
- $`R`$. $`T`$. Rockafellar, Convex Analysis, Princeton University Press, 1970: continuity of
  convex functions (Theorem 10.1), conjugacy and Fenchel–Moreau (Theorem 12.2),
  subgradients and the Fenchel equality (Theorem 23.5).
- $`J`$. Gärtner, Theory Probab. Appl. 22 (1977) 24–39, and $`R`$. $`S`$. Ellis, Ann. Probab. 12
  (1984) 1–12: the pressure/concentration framework of which BIA-42 uses the
  elementary upper-bound half.

Arithmetic: Python decimal at 40–50 significant digits with correctly rounded ln
and exp, exact integers and fractions elsewhere. Literature priority of the
UNNS-specific statements BIA-39 to BIA-45 has not been investigated.
