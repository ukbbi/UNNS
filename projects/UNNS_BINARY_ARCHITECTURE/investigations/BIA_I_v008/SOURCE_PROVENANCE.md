# BIA-I v008 — Source provenance

Authorship: UNNS Research Collective. Reference repository ukbbi/UNNS at commit
1b732b25ad0e939e9e444a68e273368023f1b157 (read-only):
https://github.com/ukbbi/UNNS/tree/1b732b25ad0e939e9e444a68e273368023f1b157

Internal inputs (frozen):

- BIA_I_v005/results/ancestry_polynomials.csv: the exact layers $`A_{k,\ell}, k \le 64`$,
  through the v006 module.
- BIA_I_v006/results/pressure.csv: v006 pressure bounds for $`\theta \le 4`$, compared in
  results/pressure_bounds.csv.
- BIA_I_v007/results/fixed_defect_counts.csv: $`A_{2\ell +r,\ell}`$ for $`r \le 4`$ and $`\ell \le 110`$.
- BIA_I_v007/results/endpoint_spectrum.csv: the v007 best bounds, compared in
  results/endpoint_spectrum.csv.
- Code imported through the v007 module (which reads v006, v005, v004 and v001):
  predecessor steps, pruned fixed-length counts, excess costs and binary entropy.
- Results used: v007 BIA-48, BIA-50, BIA-54; v006 BIA-40, BIA-44, BIA-45;
  v005 $`\lambda \ge 2.11`$.

Independent computations in this release:

- **Depth-resolved recursion.** It recounts every history of $`2^{k}`$ by length,
  reproduces the v005 rows for $`k \le 64`$, and supplies the conditional code.
- **Label-multiset recursions.** At fixed defect, and for all histories of $`2^{k}`$ with
  $`k \le 40`$. They are checked against brute-force enumeration for $`k \le 22`$.
- **Suffix-condition recursion.** It gives the saturated counts $`S_{r}(\ell )`$, checked
  against brute force over $`\{2,3,4\}^\ell`$.

Classical tools:

- Fuss–Catalan numbers, ballot words and the cycle lemma:
  - $`G`$. $`N`$. Raney, Functional composition patterns and power series reversion,
    Trans. Amer. Math. Soc. 94 (1960) 441–451;
  - $`R`$. $`L`$. Graham, $`D`$. $`E`$. Knuth and $`O`$. Patashnik, Concrete Mathematics, 2nd ed.,
    Addison-Wesley 1994, Section 7.5.
- Exponential-weight counting: $`R`$. A. Rankin, The difference between consecutive
  prime numbers, $`J`$. London Math. Soc. 13 (1938) 242–247 (BIA-59).
- Binary-entropy estimates for binomial coefficients and the chain rule:
  $`T`$. $`M`$. Cover and $`J`$. A. Thomas, Elements of Information Theory, 2nd ed., Wiley 2006.
- Enumerative coding: $`T`$. $`M`$. Cover, Enumerative source encoding, IEEE Trans. Inform.
  Theory 19 (1973) 73–77 (BIA-65 a).
- $`C`$. $`E`$. Shannon, A mathematical theory of communication (1948).

Arithmetic:
- Counts use exact integers and fractions.
- Logarithms, entropies and series are computed in decimal at 40–50 digits.
- Bounds are rounded outward.
- The series $`W(u, c)`$ is summed for $`d \le 20{,}000`$, and its tail is bounded by an integral.

Literature priority of BIA-58 to BIA-65 has not been investigated.
