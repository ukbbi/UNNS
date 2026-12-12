# BIA-I v010 — Source provenance

Authorship: UNNS Research Collective. Reference repository ukbbi/UNNS at commit
1b732b25ad0e939e9e444a68e273368023f1b157 (read-only):
https://github.com/ukbbi/UNNS/tree/1b732b25ad0e939e9e444a68e273368023f1b157

Internal inputs (frozen):

- BIA_I_v005/results/ancestry_polynomials.csv: the exact layers $`A_{k,\ell}, k \le 64`$, read through
  the v006 module.
- BIA_I_v008/results/label_content.csv: label-content entropies, compared in
  results/content_by_class.csv.
- Code imported through the v009 module (which reads v008, v007, v006, v005, v004 and v001):
  - predecessor steps and histories;
  - the saturated-count recursion $`S_{r}(\ell )`$;
  - the rigorous weighted series W2 and the saturated pressure $`P_{0}`$;
  - label-multiset enumeration (v008).
- Results used: v009 BIA-66, BIA-67, BIA-68, BIA-69, BIA-70, BIA-71; v008 BIA-58, BIA-59,
  BIA-65; v006 BIA-45.

Independent computations in this release:

- Exact five-label counts by sparse dynamic programming over $`(v_{2}, v_{3}, v_{5}, n_{5})`$, checked
  against brute-force enumeration of all histories with $`k \le 22`$ and against $`S_{r}`$.
- The weighted series $`W`$ with $`c_{5}(u) = \gamma \beta^{u}`$ in 60-digit arithmetic, with a rigorous tail and a
  slack of $`10^{-50}`$.
- The optimal density by bisection on a strictly increasing function, in 80-digit
  arithmetic; the stationarity equation is checked to 60 digits.
- A Monte Carlo simulation of the buffer construction (seeded) and exact execution of the
  reserved blocks on integers.
- The finite-state transducer, checked on all 65,377 steps of all histories with $`k \le 20`$.

Classical tools:

- $`W`$. Hoeffding, Probability inequalities for sums of bounded random variables, $`J`$. Amer.
  Statist. Assoc. 58 (1963) 13–30, Section 6 (sampling without replacement) (BIA-74).
- Stirling-type bounds for multinomial coefficients: $`T`$. $`M`$. Cover and $`J`$. A. Thomas, Elements of
  Information Theory, 2nd ed., Wiley 2006 (BIA-75).
- Exponential-weight counting: $`R`$. A. Rankin, The difference between consecutive prime
  numbers, $`J`$. London Math. Soc. 13 (1938) 242–247 (BIA-77, BIA-78).
- Størmer's theorem on consecutive smooth numbers: $`C`$. Størmer, Quelques théorèmes sur
  l'équation de Pell $`x^{2} - Dy^{2} = \pm 1`$ et leurs applications, Skrifter Videnskabs-selskabet,
  Christiania, 1897 (BIA-73 c). The list of labels is obtained by direct search below $`2\cdot 10^{6}`$.
- Finite-state transducers: $`G`$. $`H`$. Mealy, A method for synthesizing sequential circuits, Bell
  System Tech. $`J`$. 34 (1955) 1045–1079 (BIA-80).

Arithmetic:
- Counts and identities use exact integers and fractions.
- Logarithms, series and roots are computed in decimal at 50–80 digits.
- Upper bounds are rounded up and lower bounds down, with the slack stated above.
- The series $`W`$ is summed for $`d \le 20{,}000`$, and its tail is bounded by an integral.

Literature priority of BIA-73 to BIA-80 has not been investigated.
