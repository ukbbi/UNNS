# BIA-I v011 — Source provenance

Authorship: UNNS Research Collective. Reference repository ukbbi/UNNS at commit
1b732b25ad0e939e9e444a68e273368023f1b157 (read-only):
https://github.com/ukbbi/UNNS/tree/1b732b25ad0e939e9e444a68e273368023f1b157

Internal inputs (frozen):

- BIA_I_v010/scripts/bia10_common.py (which reads v009, v008, v007, v006, v005, v004 and v001): backward steps, histories,
  the residual transducer of BIA-80 and its label recovery.
- BIA_I_v008/scripts/bia8_common.py: label multisets of all histories of $`2^{k}`$ with their counts, used for the content, label
  density and budget tables $`(k \le 40)`$.
- Results used: v010 BIA-79, BIA-80; v008 BIA-58, BIA-65; v005 existence of the entropy rate.

Independent computations in this release:

- Carry automata, reachable sets, Moore minimisation and, in the verifier, table-filling minimisation (a different algorithm).
- Reachability layers for $`d \le 200`$ and for coprime pairs with $`a, b \le 14`$.
- Union automata of the elementary relations for $`N \le 40`$ (product construction, then minimisation).
- Lehmer's method with exact Pell solutions; brute-force list of consecutive 5-smooth numbers below $`3\cdot 10^{5}`$.
- Exact label multisets for $`k \le 40`$: content entropies, budget shares, label densities.
- Exhaustive tree walks for $`k \le 24`$ (composition profile) and $`k \le 22`$ (budget identity).

Classical tools:

- $`J`$. Myhill, Finite automata and the representation of events, WADD Technical Report 57-624 (1957); A. Nerode, Linear automaton
  transformations, Proc. Amer. Math. Soc. 9 (1958) 541–544 (BIA-83 to BIA-85).
- $`E`$. $`F`$. Moore, Gedanken-experiments on sequential machines, Automata Studies, Princeton University Press (1956) 129–153; $`G`$. $`H`$. Mealy,
  A method for synthesizing sequential circuits, Bell System Tech. $`J`$. 34 (1955) 1045–1079 (BIA-81, BIA-83).
- $`C`$. Størmer, Quelques théorèmes sur l'équation de Pell $`x^{2} - D y^{2} = \pm 1 et`$ leurs applications, Skrifter Videnskabs-selskabet,
  Christiania (1897), and $`D`$. $`H`$. Lehmer, On a problem of Størmer, Illinois $`J`$. Math. 8 (1964) 57–79 (BIA-73 $`c`$, corrected).
- Gibbs' inequality and the bound $`\log_{2} \binom{n}{J} \le J \log_{2} (e n/J)`$: $`T`$. $`M`$. Cover and $`J`$. A. Thomas, Elements of Information Theory,
  2nd ed., Wiley (2006) (BIA-86, BIA-87).

Arithmetic:
- Automata and counts use exact integers; entropies and bounds use double precision, compared with a tolerance of $`2\cdot 10^{-6}`$.
- The tail of the zeta sum $`Z`$ in BIA-87 is bounded above by an integral.

Literature priority of BIA-81 to BIA-89 has not been investigated.
