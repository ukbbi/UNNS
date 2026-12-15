# AXA-I v004 — Theorem and evidence register

**Comparative axiomatic regimes of positive-integer nesting**

Authorship: UNNS Research Collective. Numbering continues from v003 (AXA-T17 to AXA-T24, AXA-O13 to AXA-O18). v001, v002 and v003 are frozen and unchanged; refinements of v003 are in CORRECTIONS.md.

## Governing question

AXA-I v003 separated each elementary axiom into four domains: routes $`\mathsf R`$, multipliers $`\mathsf M`$, the partial action $`\mathsf A`$ and the binary operation $`\mathsf B`$. v004 asks how these realizations change across the architectures of the Substrate, starting with the positive-integer family of nesting degree $`k\ge2`$. Its central result is an exact **infinite-to-finite transition of persistent two-label generation** (AXA-T26).

## Setting

Degree-$`k`$ nesting, $`k\ge2`$:

```math
x\perp_kN=x\,r^{(k)}_N,\qquad r^{(k)}_N=\frac{(N+1)^k}{N^{k-1}},\qquad N^{k-1}\mid x\ \text{(admissibility)} .
```

A word $`w=(N_1,\dots,N_\ell)`$ has prefix multipliers $`P_j=\prod_{i\le j}r_{N_i}`$ and final multiplier $`\rho_k(w)=P_\ell`$. $`v_p`$ is the $`p`$-adic valuation; for a label $`N`$ write $`a=v_p(N)`$ and $`c=v_p(N+1)`$ (so $`a>0\Rightarrow c=0`$), whence

```math
v_p\bigl(r^{(k)}_N\bigr)=k\,c-(k-1)\,a=k\,(c-a)+a .
```

A pair $`(N,M)`$ with $`N\le M`$ is **$`k`$-integral** if $`r^{(k)}_Nr^{(k)}_M\in\mathbb Z`$; $`\mathcal P_k`$ is the set of these pairs. The quadratic case is as in v003 ($`r_N=(N+1)^2/N`$).

Inherited, not re-audited (NOT_RERUN; see SOURCE_PROVENANCE.md): IAS-I v001 T3 (no elementary multiplier equals a product of two or more multipliers) and T5 (common refinement and the collision identity). Only finite checks and the elementary identity of AXA-T26.3 are verified here. No theorem below depends on them.

Illustrative examples are methodology, not novelty claims; identifiers remain provisional (AXA-O13).

---

## AXA-T25 — Integral pairs are the integer solutions of a Markov-type equation; the conserved quantity

**Statement.** For $`N,M\ge1`$ put

```math
K(N,M)=\frac{N^2+M^2+2N+2M+1}{NM}=\frac{N(N+2)+(M+1)^2}{NM}.
```

1. $`r_Nr_M\in\mathbb Z`$ (quadratic) if and only if $`K(N,M)\in\mathbb Z`$.
2. The Vieta step $`(N,M)\mapsto(M,M')`$, $`M'=(M+1)^2/N`$, preserves $`K`$, and $`M'=KM-N-2`$.
3. $`K`$ takes exactly the values $`7,6,4,3`$ on the four chains of AXA-T22, with roots $`(1,1),(1,2),(2,3),(4,5)`$ respectively. Hence

```math
K\in\{3,4,6,7\}\ \text{on every integral pair, and}\ N^2+M^2+2N+2M+1=K\,NM .
```

4. Along a chain $`a_{n+2}=Ka_{n+1}-a_n-2`$. With $`b_n=a_n-\tfrac{2}{K-2}`$ one has $`b_{n+2}=Kb_{n+1}-b_n`$, characteristic equation $`z^2-Kz+1=0`$, and

```math
\lim_{n\to\infty}\frac{a_{n+1}}{a_n}=\lambda_K=\frac{K+\sqrt{K^2-4}}2 ,
```

| Root | $`K`$ | $`\lambda_K`$ | value |
|---|---:|---|---:|
| $`(1,1)`$ | 7 | $`(7+3\sqrt5)/2`$ | 6.854102 |
| $`(1,2)`$ | 6 | $`3+2\sqrt2`$ | 5.828427 |
| $`(2,3)`$ | 4 | $`2+\sqrt3`$ | 3.732051 |
| $`(4,5)`$ | 3 | $`(3+\sqrt5)/2`$ | 2.618034 |

**Proof.** 1. If $`r_Nr_M\in\mathbb Z`$ then (AXA-T22) $`\gcd(N,M)=1`$, $`N\mid(M+1)^2`$, $`M\mid(N+1)^2`$. The numerator $`N(N+2)+(M+1)^2`$ is divisible by $`N`$, and the same numerator equals $`M(M+2)+(N+1)^2`$, divisible by $`M`$; coprimality gives $`NM\mid`$ numerator. Conversely $`NM\mid N(N+2)+(M+1)^2`$ gives $`N\mid(M+1)^2`$ and, symmetrically, $`M\mid(N+1)^2`$; a common prime $`p`$ of $`N,M`$ would divide $`(M+1)^2`$ and $`M`$, hence $`1`$; so $`\gcd=1`$ and $`(N,M)`$ is integral by AXA-T22.
2. With $`NM'=(M+1)^2`$, $`K(N,M)=N(N+2+M')/(NM)=(N+M'+2)/M`$. In the pair $`(M,M')`$ the numerator is $`M'(M'+2)+(M+1)^2=M'(M'+2+N)`$, so $`K(M,M')=M'(M'+2+N)/(MM')=(N+M'+2)/M`$ as well. Hence $`K(M,M')=K(N,M)`$ and $`M'=KM-N-2`$.
3. By AXA-T22 every chain starts at a root and $`K`$ is constant along it; $`K(1,1)=7`$, $`K(1,2)=6`$, $`K(2,3)=4`$, $`K(4,5)=3`$.
4. The recurrence is 2 rewritten; the affine shift removes the constant. The general solution is $`b_n=\alpha\lambda^n+\beta\lambda^{-n}`$ with $`\lambda=\lambda_K>1`$; since $`a_n\to\infty`$, $`\alpha>0`$ and the ratio tends to $`\lambda`$. $`\square`$

Evidence: part 1 for $`N,M\le2000`$ (generator) and $`<700`$ (verifier V2a), 0 mismatches; $`K`$ invariance, the recurrence, integrality of every ascent and $`\gcd(N,M')\mid K+2`$ along all four chains to $`10^{60}`$ (73, 79, 105, 143 terms; results/vieta_chains.csv); growth ratios to 9 digits; verifier V2b, V2c.

**Reading.** The infinite persistent populations of quadratic nesting are four orbits of a single Diophantine symmetry, labelled by an integer invariant.

## AXA-T26 — Infinite-to-finite transition of persistent two-label generation

**Statement.**

```math
\mathcal P_2=\text{the four Vieta chains},\qquad
\mathcal P_3=\{(1,1),(1,2),(2,3),(3,8),(8,27)\},\qquad
\mathcal P_k=\{(1,1),(1,2),(2,3)\}\ \ (k\ge4).
```

So the number of $`k`$-integral unordered pairs is $`\infty`$ for $`k=2`$, exactly $`5`$ for $`k=3`$ and exactly $`3`$ for every $`k\ge4`$. The three pairs of $`\mathcal P_k`$, $`k\ge4`$, have multipliers $`r_1r_1=2^{2k}`$, $`r_1r_2=2\cdot3^k`$, $`r_2r_3=3\cdot2^{k+1}`$ for every $`k\ge2`$.

**Proof.**
*Step 1 (reduction to the quadratic family).* If $`r^{(k)}_Nr^{(k)}_M\in\mathbb Z`$ then $`\gcd(N,M)=1`$ (a common prime $`p`$ has $`v_p=-(k-1)(a+b)<0`$), so $`N^{k-1}\mid(M+1)^k`$ and $`M^{k-1}\mid(N+1)^k`$. Hence $`v_p(N)\le\frac k{k-1}v_p(M+1)\le2v_p(M+1)`$, i.e. $`N\mid(M+1)^2`$, and likewise $`M\mid(N+1)^2`$. Thus $`\mathcal P_k\subseteq\mathcal P_2`$ and $`\mathcal P_{k+1}\subseteq\mathcal P_k`$ (the ratio $`k/(k-1)`$ decreases).
*Step 2 (a uniform bound for $`k=3`$).* Let $`(N,M)\in\mathcal P_3`$, $`K=K(N,M)`$, $`M'=(M+1)^2/N`$, $`g=\gcd(N,M')`$. From $`NM'=(M+1)^2`$, $`g^2\mid(M+1)^2`$ so $`g\mid M+1`$. From $`N+M'+2=KM`$ and $`g\mid N+M'`$: $`g\mid KM-2`$, and $`M\equiv-1\pmod g`$ gives $`g\mid K+2`$. Cubic integrality requires $`N^2\mid(M+1)^3`$, so for every prime $`p`$, $`2v_p(N)\le\frac32\bigl(v_p(N)+v_p(M')\bigr)`$, i.e. $`v_p(N)\le3v_p(M')`$. Hence $`v_p(N)\le3\min(v_p(N),v_p(M'))=3v_p(g)`$, so $`N\mid g^3\mid(K+2)^3`$. The pair is symmetric in the roles of $`N`$ and $`M`$ ($`K(N,M)=K(M,N)`$), so $`M\mid(K+2)^3`$.
*Step 3 (finite check).* On each chain only finitely many pairs have both labels dividing $`(K+2)^3`$: $`K=7`$ (bound $`729`$): $`(1,1)`$; $`K=6`$ ($`512`$): $`(1,2)`$; $`K=4`$ ($`216`$): $`(2,3),(3,8),(8,27)`$; $`K=3`$ ($`125`$): none. All five survivors have integral cubic multiplier: $`8\cdot8`$, $`8\cdot\frac{27}4=54`$, $`\frac{27}4\cdot\frac{64}9=48`$, $`\frac{64}9\cdot\frac{729}{64}=81`$, $`\frac{729}{64}\cdot\frac{28^3}{27^2}=343`$.
*Step 4 ($`k\ge4`$).* $`\mathcal P_k\subseteq\mathcal P_3`$. For $`(3,8)`$ and $`(8,27)`$ the 2-adic valuation of $`r_8^{(k)}r_3^{(k)}`$ and $`r_8^{(k)}r_{27}^{(k)}`$ is $`2k-3(k-1)=3-k<0`$ for $`k\ge4`$ (this is AXA-T29 with $`k_{\max}=3`$). The three remaining pairs are integral for all $`k`$ by the stated formulas. $`\square`$

Evidence: direct enumeration of $`k`$-integral pairs, $`N\le M<3000`$, $`k=2,\dots,8`$ (generator) and $`<1200`$, $`k=2,\dots,6`$ by Fraction products (verifier V3a to V3g): $`\mathcal P_2`$ equals the chains, $`\mathcal P_3`$ has five pairs, $`\mathcal P_{4..8}`$ have three; nesting $`\mathcal P_{k+1}\subseteq\mathcal P_k`$; the finite check of Step 3 reproduced; multipliers of the three pairs verified for $`k=2,\dots,40`$ (results/integral_pairs_by_degree.csv).

**Reading.** The same nesting principle, the same numerical commutativity, associativity of routes and cancellation, but different admissibility mechanisms: persistent two-label generation is organized in infinite chains at $`k=2`$, a five-pair residue at $`k=3`$ and a three-pair stable core for $`k\ge4`$. The algebraic laws are stable across $`k`$; their admissible dynamical realizations are not.

## AXA-T27 — The elementary laws for every nesting degree

**Statement.** For every $`k\ge2`$:

1. (Identity, acyclicity.) $`r^{(k)}_N=N(1+1/N)^k>1`$; every admissible step strictly increases the state, the multiplier identity $`1`$ is represented only by the empty word, and the graph is acyclic.
2. (Associator.) If $`M^{k-1}\mid N`$ and $`K:=N\perp_kM=N(M+1)^k/M^{k-1}`$, and both $`(x\perp_kN)\perp_kM`$ and $`x\perp_kK`$ are defined, then

```math
\frac{(x\perp_kN)\perp_kM}{x\perp_k(N\perp_kM)}=\left[\frac{(N+1)(M+1)^k}{N(M+1)^k+M^{k-1}}\right]^{k}>1 .
```

3. (Commutation criterion and count.) For labels admissible at $`x`$, the word $`(N,M)`$ is admissible iff $`(M,N)`$ is iff $`(k-1)\bigl(v_p(N)+v_p(M)\bigr)\le v_p(x)`$ for every prime $`p`$. With $`q_p=\lfloor v_p(x)/(k-1)\rfloor`$ the number of ordered commuting label pairs at $`x`$ is $`\prod_p\binom{q_p+2}{2}`$.
4. (Elementary cancellation.) The reduced denominator of $`r^{(k)}_N`$ is exactly $`N^{k-1}`$, so $`N\mapsto r^{(k)}_N`$ is injective; $`x\mapsto x\perp_kN`$ is injective. For $`k\ge3`$ the multiplier is not monotone in the label ($`r_1^{(3)}=8>r_2^{(3)}=27/4`$); injectivity does not need monotonicity.

**Proof.** 1. $`(N+1)^k/N^{k-1}=N(1+1/N)^k`$. 2. $`\mathrm{lhs}/\mathrm{rhs}=r_Nr_M/r_K`$ with $`K+1=(N(M+1)^k+M^{k-1})/M^{k-1}`$; substituting,
$`r_K=\frac{(N(M+1)^k+M^{k-1})^k}{M^{k-1}N^{k-1}(M+1)^{k(k-1)}}`$ and $`r_Nr_M=\frac{(N+1)^k(M+1)^k}{N^{k-1}M^{k-1}}`$, whose quotient is the stated bracket to the power $`k`$; the bracket exceeds 1 because $`(N+1)(M+1)^k=N(M+1)^k+(M+1)^k>N(M+1)^k+M^{k-1}`$. 3. $`v_p(x\,r_N)=e+kc-(k-1)a`$. For $`p\mid N`$, $`c=0`$, and $`N^{k-1}\mid x`$ together with $`M^{k-1}\mid x\,r_N`$ give $`(k-1)(a+b)\le e`$; for $`p\nmid N`$ the condition $`(k-1)b\le e`$ is already implied. The condition is symmetric. Counting pairs $`(a,b)`$ with $`a+b\le q_p`$ gives $`\binom{q_p+2}2`$ per prime. 4. $`\gcd(N+1,N)=1`$. $`\square`$

Evidence: strict growth $`N\le2000`$, $`k\le8`$; associator: 4,557 cases ($`k=2,\dots,5`$), 0 equal, 0 formula mismatches; independent 1,921 cases ($`k=2,3,4`$); criterion and count for $`k=2,\dots,5`$, $`x\le1500`$ (generator) and $`k=2,3,4`$, $`x<600`$ (verifier V4b), 0 mismatches; injectivity and denominators $`N<1500`$ ($`k\le6`$), non-monotonicity observed.

**Generalized atlas $`\mathfrak A_1`$** (domains of v003; $`\checkmark`$ holds, $`\times`$ fails):

| Property | $`k=2`$ | $`k=3`$ | $`k\ge4`$ |
|---|:---:|:---:|:---:|
| Empty-route identity, strict growth | ✓ | ✓ | ✓ |
| Route and multiplier associativity | ✓ | ✓ | ✓ |
| Associativity of the binary operation (both sides defined) | × | × | × |
| Numerical commutativity | ✓ | ✓ | ✓ |
| Symmetric two-label admissibility criterion | ✓ | ✓ | ✓ |
| Cancellation of single steps | ✓ | ✓ | ✓ |
| Multiplier monotone in the label | ✓ | × | × |
| Unique factorization of composite multipliers | × | × | × |
| Number of integral two-label pairs | $`\infty`$ (4 chains) | 5 | 3 |

## AXA-T28 — Iteration law for an arbitrary word

**Statement.** Let $`w=(N_1,\dots,N_\ell)`$, write $`P_j=a_j/b_j`$ in lowest terms, $`D_w=\operatorname{lcm}(b_1,\dots,b_\ell)`$ and $`\rho=\rho_k(w)`$. Then:

1. $`w`$ is admissible from $`x`$ iff $`D_w\mid x`$.
2. The number of complete rounds of $`w`$ from $`x`$ is $`0`$ if $`D_w\nmid x`$; $`\infty`$ if $`D_w\mid x`$ and $`\rho\in\mathbb Z`$; and otherwise

```math
R_w(x)=1+\min_{p:\;v_p(\rho)<0}\Bigl\lfloor\frac{v_p(x)-v_p(D_w)}{-v_p(\rho)}\Bigr\rfloor .
```

3. Hence indefinite repetition holds iff $`w`$ is initially admissible and $`\rho\in\mathbb Z`$. Permutations of $`w`$ have the same $`\rho`$ but in general different $`D_w`$, hence different admissibility domains and round counts.
4. (Integral pairs.) For an integral pair $`(N,M)`$ ($`k=2`$), $`D=N`$: the iteration of $`(N,M)`$ is infinite from $`x`$ iff $`N\mid x`$.

**Proof.** 1. $`xP_j`$ is an integer iff $`b_j\mid x`$ (lowest terms), and $`x\,P_j`$ integral given $`x\,P_{j-1}`$ integral is equivalent to $`N_j^{k-1}\mid xP_{j-1}`$ because $`\gcd(N_j,N_j+1)=1`$. 2. Round $`n`$ starts from $`x\rho^n`$ (an integer if the earlier rounds are admissible) and is admissible iff $`D_w\mid x\rho^n`$, i.e. $`v_p(x)+n\,v_p(\rho)\ge v_p(D_w)`$ for all $`p`$; this persists for $`v_p(\rho)\ge0`$ and holds exactly for $`n\le(v_p(x)-v_p(D_w))/(-v_p(\rho))`$ otherwise. 3. is 2. 4. $`P_1=r_N`$ has denominator $`N`$, $`P_2=\rho`$ is an integer. $`\square`$

The formula contains AXA-T21 as the case $`\ell=2`$, $`k=2`$.

Evidence: 108,000 random words ($`\ell\le5`$, $`k=2,3,4`$) generator and 18,000 independent exponent-vector cases (verifier V5a), 0 mismatches; pair case $`x<200`$, 0 mismatches; item 4 for the 8 smallest chain pairs, 69,000 cases (generator) and 8 pairs $`x<500`$ (verifier V5c), 0 mismatches. Order dependence: $`x=8`$, $`(1,8)`$ with $`D=2`$ runs 3 rounds, $`(8,1)`$ with $`D=8`$ runs 1 round, equal $`\rho`$.

## AXA-T29 — Threshold law: downward closure of integrality in the nesting degree

**Statement.** For a word $`w`$ and a prime $`p`$ put $`t_p=\sum_iv_p(N_i)`$ and $`s_p=\sum_i\bigl(v_p(N_i+1)-v_p(N_i)\bigr)=v_p\bigl(\prod(N_i+1)/N_i\bigr)`$. Then $`v_p(\rho_k(w))=k\,s_p+t_p`$, and

```math
\rho_k(w)\in\mathbb Z\iff k\le k_{\max}(w):=\min_{p:\,s_p<0}\Bigl\lfloor\frac{t_p}{-s_p}\Bigr\rfloor ,
```

with $`k_{\max}=\infty`$ when no $`s_p<0`$, i.e. when $`\prod(1+1/N_i)\in\mathbb Z`$. Thus the set of integral degrees of any word is an initial segment: $`\rho_k\in\mathbb Z\Rightarrow\rho_{k-1}\in\mathbb Z`$ for all $`k\ge3`$. Words with $`\prod(1+1/N_i)\in\mathbb Z`$ are integral at every degree (**$`k`$-stable**); every other word is integral only up to a finite degree (**$`k`$-fragile**).

**Proof.** $`v_p(r_N^{(k)})=k(c-a)+a`$, summed over the word. If $`s_p\ge0`$ the valuation is $`\ge0`$ for every $`k`$ ($`t_p\ge0`$). If $`s_p<0`$ it is $`\ge0`$ iff $`k\le t_p/(-s_p)`$. Intersect over the primes. $`\square`$

**Consequences.**
- For pairs, $`k`$-stable means $`(N+1)(M+1)/(NM)\in\mathbb Z`$, which holds exactly for $`(1,1),(1,2),(2,3)`$ ($`N\le M<500`$ checked; for pairs it forces $`N\mid M+1`$, $`M\mid N+1`$). The two fragile pairs of $`\mathcal P_3`$, $`(3,8)`$ and $`(8,27)`$, have $`k_{\max}=3`$ (2-adically $`t_2=3`$, $`s_2=-1`$); every other pair of the four chains has $`k_{\max}=2`$ (results/kmax_integral_pairs.csv). This is the mechanism behind AXA-T26.
- $`\mathcal P_{k+1}\subseteq\mathcal P_k`$ extends to words of any length.

Evidence: 100,000 random words (labels from a pool biased towards integral words, $`\ell\le5`$, $`k\le20`$): 0 initial-segment violations, 0 formula mismatches, $`k_{\max}`$ values $`1,2,3,4,5,6,7,8,\infty`$ all occurring; independent check on 6,000 words (verifier V6).

## Exploratory data (not theorems)

Integral words of length 3, $`a\le b\le c`$ (results/integral_triples_exploratory.csv):

| $`k`$ | labels $`\le`$ | integral triples | with no integral sub-word |
|---:|---:|---:|---:|
| 2 | 150 | 581 | 449 |
| 3 | 150 | 80 | 64 |
| 4 | 150 / 400 | 19 / 19 | 12 / 12 |
| 5 | 150 | 14 | 7 |
| 6 | 150 / 400 | 12 / 12 | 5 / 5 |

The $`k`$-stable triples ($`\prod(1+1/N_i)\in\mathbb Z`$) are exactly 12: $`(1,1,1),(1,1,2),(1,1,4),(1,2,3),(1,3,8),(1,4,5),(2,2,3),(2,4,15),(2,5,9),(2,6,7),(3,3,8),(3,4,5)`$; the finiteness is classical (bound each label in turn by $`(1+1/N_j)^{\ell-j+1}\ge R_j`$) and the list is exhaustive for the loop bounds used ($`a\le3`$, $`b<4000`$, $`c`$ solved). The integral triples at $`k=6`$ with labels $`\le400`$ coincide with these 12. Only two of them, $`(2,4,15)`$ and $`(2,6,7)`$, contain no integral sub-word.

---

## Open

- **AXA-O13.** Source-level comparison (partially addressed: IAS-I v001 T3 and T5 are taken from the independent review, not re-read here).
- **AXA-O19.** For fixed word length $`\ell`$, is $`\sup\{k_{\max}(w):k_{\max}<\infty\}`$ finite? Pairs: $`3`$; triples (labels $`\le400`$): seen $`\le5`$.
- **AXA-O20.** Classify the $`k=2`$ integral words of length 3 (581 with labels $`\le150`$); decide whether they form finitely many Vieta-type families.
- **AXA-O21.** Gaussian-integer nesting: admissibility, units, and the atlas of AXA-T27 under the actual definitions (strict growth is not available).
- **AXA-O22.** Dyadic (2-adic) architecture with completed relations: the atlas under its own definitions.
- **AXA-O23.** Generating set of the multiplier relation module (collisions such as $`r_2^{k(k-1)}r_3^{k^2}=r_1^{k^2+2k-1}`$, AXA-O14 for general $`k`$).
- **AXA-O24.** Intrinsic (relational, $`\{=,E\}`$) formulation of AXA-T19 and AXA-T28 (AXA-O17 extended).
