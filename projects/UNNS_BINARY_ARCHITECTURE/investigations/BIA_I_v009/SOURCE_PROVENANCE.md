# BIA-I v009 — Source provenance

Authorship: UNNS Research Collective. Reference repository ukbbi/UNNS at commit
1b732b25ad0e939e9e444a68e273368023f1b157 (read-only):
https://github.com/ukbbi/UNNS/tree/1b732b25ad0e939e9e444a68e273368023f1b157

Internal inputs (frozen):

- BIA_I_v005/results/ancestry_polynomials.csv: the exact layers $`A_{k,\ell}, k \le 64`$,
  read through the v006 module.
- BIA_I_v008/results/endpoint_spectrum.csv and pressure_bounds.csv: the v008
  bounds, compared in this release's results.
- BIA_I_v008/results/label_content.csv: quoted in BIA-72; not recomputed.
- Code imported through the v008 module (which reads v007, v006, v005, v004 and
  v001):
  - predecessor steps and histories;
  - the saturated-count recursion $`S_{r}(\ell )`$;
  - binary entropy and the v008 constants.
- Results used: v008 BIA-58, BIA-59, BIA-60, BIA-61; v007 BIA-48; v006 BIA-40,
  BIA-44, BIA-45; v005 $`F(2^{k})`$.

Independent computations in this release:

- Exact rational checks of every per-history identity and weight inequality for
  all histories of $`2^{k}, k \le 24`$.
- Exhaustive enumeration of the reserved-block construction in five cases, and
  exact hypergeometric tails.
- The multi-prime series $`W(u; c_{3}, c_{5})`$ in 40-digit arithmetic, with a rigorous tail.
- The saturated pressure $`P_{0}`$ and the upper root $`P_{+}`$ by 60-digit bisection, with
  the strict inequality confirmed.

Classical tools:

- $`W`$. Hoeffding, Probability inequalities for sums of bounded random variables,
  $`J`$. Amer. Statist. Assoc. 58 (1963) 13–30, Section 6 (sampling without
  replacement) (BIA-68).
- Fuss–Catalan numbers and the cycle lemma: $`G`$. $`N`$. Raney, Functional composition
  patterns and power series reversion, Trans. Amer. Math. Soc. 94 (1960) 441–451.
- Exponential-weight counting: $`R`$. A. Rankin, The difference between consecutive
  prime numbers, $`J`$. London Math. Soc. 13 (1938) 242–247 (BIA-66).
- Gibbs' inequality and binary entropy: $`T`$. $`M`$. Cover and $`J`$. A. Thomas, Elements of
  Information Theory, 2nd ed., Wiley 2006 (BIA-70).
- Størmer's theorem on consecutive smooth numbers: $`C`$. Størmer, Quelques théorèmes
  sur l'équation de Pell $`x^{2} - Dy^{2} = \pm 1`$ et leurs applications, Skrifter
  Videnskabs-selskabet, Christiania, 1897 (BIA-71).

Arithmetic:
- Counts and identities use exact integers and fractions.
- Logarithms, series and roots are computed in decimal at 40–60 digits.
- Bounds are rounded outward.
- The series $`W`$ is summed for $`d \le 20{,}000`$, and its tail is bounded by an integral.

Literature priority of BIA-66 to BIA-72 has not been investigated.
