# BIA-I v011 — Corrections

v001 to v010 are frozen. Nothing in them is changed by this release.

## 1. v010 BIA-74: an equality that is an inequality

The proof of the buffer theorem ends with "total failure probability at most $`6k \exp (-B^{2}/(18k)) =`$
$`6k \exp (-k^{1/3}/18)"`$ for $`B = \lceil k^{2/3}\rceil`$. Because $`B \ge k^{2/3}`$ the correct relation is

```math
6k \exp (-B^{2}/(18k)) \le 6k \exp (-k^{1/3}/18),
```

with strict inequality for most $`k`$ (BIA-I v011 check V6: strict for 386 of the 392 values $`k = 8..399`$). The conclusion
(failure probability tends to 0) is unchanged. The v010 CORRECTIONS.md already says "at most".
Thanks to the UNNS Research Collective review of v010.

## 2. v010 BIA-80(c): the second root equals 2 at $`d = 2`$

v010 states that the other root of $`y d^{2} - x d + x = 0`$ is $`d/(d-1) < 2`$. This holds for $`d > 2`$. At $`d = 2`$ the two roots
coincide (both equal 2), because $`d/(d-1) = d`$ exactly when $`d = 2`$. The label is still recovered as the larger root,
so recoverability is unaffected (check V6: roots $`d`$ and $`d/(d-1)`$ verified for $`2 \le d < 2000`$).

## 3. v010 BIA-73(c): completeness of the list of ten labels

v010 derives the list {2, 3, 4, 5, 6, 9, 10, 16, 25, 81} from Størmer's theorem and a search below $`2\cdot 10^{6}`$.
Finiteness together with a bounded search does not by itself prove completeness. Completeness follows from
Lehmer's explicit form of Størmer's theorem ($`D. H`$. Lehmer, On a problem of Størmer, Illinois $`J`$. Math. 8 (1964) 57–79,
Theorem 1): all pairs $`(n, n+1)`$ of P-smooth numbers are of the form $`((x-1)/2, (x+1)/2)`$ for one of the first
$`\max (3, (p+1)/2)`$ solutions (x, y) of $`x^{2} - 2q y^{2} = 1`$, $`q`$ running over the squarefree P-smooth numbers, $`p`$ the largest
prime of $`P`$. For $`P = \{2, 3, 5\}`$ this is three solutions for each of the seven equations with $`q \mid 30`$, $`q \ne 2`$ (for $`q = 2`$ the equation $`x^{2} - 4y^{2} = 1`$ has no solution with $`y > 0`$).
results/stormer_lehmer.csv lists them; the candidates give exactly the ten pairs
$`(1,2) (2,3) (3,4) (4,5) (5,6) (8,9) (9,10) (15,16) (24,25) (80,81)`$, that is the labels $`d = n + 1`$ above.
Using twelve solutions per equation gives the same set. The search below $`3\cdot 10^{5}`$ in check V6 agrees.

## 4. v010 BIA-80: equality of the state count proved; table of conventions

v010 observed $`t^{2} + d - 2`$ reachable residuals for $`2 \le d \le 60`$. BIA-81 proves it for all $`d \ge 2`$ and
BIA-83 proves minimality. The count $`t^{2} + d - 2`$ is that of the residual machine on $`x' = x/2^{2e}`$ (the machine
of v010); the complete synchronised relation $`d^{2} y = (d-1) x`$ has $`d^{2} + d - 2`$ live states, which for even $`d`$ includes
the delay of $`2e`$ digits (BIA-81, Corollary 3).

## 5. v010 BIA-79: reading of the data

v010 BIA-79(c) offered two readings of the nondecaying tail share $`H(M\mid C)/H(W)`$ (labels $`d \ge 7`$): slow decay, or a
positive constant near 0.1. BIA-86 shows that the part of the content carried by labels up to $`k^{1+o(1)}`$ has
vanishing share, so a positive limit can only come from larger labels. At $`k = 40`$ the labels above $`k`$ carry only
$`H(L_{k})/H(W) = 0.0428`$ (decreasing from $`k = 20`$), while the labels up to $`k`$ carry almost all of the measured content
$`(H(C_{k})/H(W) = 0.4226 \text{ of } H(M)/H(W) = 0.4242)`$. The v010 statement (a) (fixed alphabets) is superseded by BIA-86.
The wording "no visible decay" of the data was correct; the decay of $`H(C_{k})/H(W)`$ is slow at the rate of
BIA-86 and cannot be seen below $`k = 40`$.

## 6. The review of v010: statements as adopted

- **Exact state count (section 2).** Correct. The proof is made complete: the interval for $`X`$ has length at least $`L/a`$ and the
  residue class is fixed because $`\gcd (a, b) = 1`$ (BIA-81). The depth bound $`\lceil \log_{2} ((d-1)t^{2})\rceil`$ is adopted; the review's 149 checks
  $`(d = 2..150)`$ are reproduced independently, and the generator extends them to $`d = 200`$.
- **Minimality (section 3).** Correct. The two-case argument is replaced by one argument with accepted suffixes.
  The review's table of minimal sizes, including $`S(33) = 1120`$ and $`S(65) = 4288`$, is reproduced. The words "deterministic, least
  significant bit first, one output bit per input bit residual machine" matter: the full relation has $`d^{2} + d - 2`$ states.
- **Nonregularity (section 4).** Correct. The words $`p_{i} q_{j}`$ and the Myhill–Nerode argument are verified for $`1 \le i, j \le 64`$.
  The finite-label statement is verified by constructing the union automata $`(N = 2..40)`$.
- **Growing alphabet (section 5).** Correct; the explicit bound shows that the decay is slow
  (explicit bound $`/ k`$ is 0.50 at $`k = 10^{6}`$ and 0.14 at $`k = 10^{30}`$).
- **Large-label budget (section 7).** Correct; stated with an explicit error term $`O(k \log \log k / \log k)`$. The cross-entropy
  argument is checked numerically for $`k \le 40`$ (check V8).
- **Section 9.** The three refinements are items 1 to 3 above. The review's external reference for the ten smooth pairs is not
  used; Lehmer's theorem is cited instead.
- **Section 10.** BIA-81 to BIA-87 are proved, BIA-88 is open with a conditional theorem, and BIA-89 is an investigation
  with a proved composition law and invariant.

Thanks to the UNNS Research Collective review of v010 for the automata programme.
