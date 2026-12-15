# AXA-I v002 — Theorem and evidence register

**Structural neighbourhood expansion and intrinsic succession**

Authorship: UNNS Research Collective. Numbering continues from v001 (AXA-T01 to AXA-T07, AXA-C01, AXA-K01 to AXA-K03, AXA-O01 to AXA-O06), which is frozen and unchanged. Corrections to v001 are in CORRECTIONS.md.

## Setting

As in v001. The primitive object is a directed graph $`\mathcal G=(V,E)`$ in the language $`\{=,E\}`$. For $`x\in V`$, $`\Gamma^{+}(x)=\{u:E(x,u)\}`$ and $`D(x)=|\Gamma^{+}(x)|`$. A **continuation** is a map $`s:V\to V`$; for a start state $`o`$ its orbit is $`O=\{s^{n}(o):n\ge 0\}`$. In the nesting graphs $`\mathcal G_k`$ $`(k\ge 2)`$ on the positive integers

```math
x \;\xrightarrow{\,N\,}\; x\,\frac{(N+1)^{k}}{N^{k-1}},\qquad N\ge 1,\; N^{k-1}\mid x ,
```

the label-$`1`$ continuation is $`s_k(x)=2^{k}x`$ and $`s=s_2:x\mapsto 4x`$. $`\tau`$ is the divisor function, $`v_p`$ the $`p`$-adic valuation, $`C_k(m)=\prod_{p\mid m}\bigl(1+\lfloor v_p(m)/(k-1)\rfloor\bigr)`$, and $`F(x)`$ the number of backward histories of $`x`$ (Binary Architecture convention).

Four structural conditions on a continuation $`s`$ at a state $`x`$:

| Symbol | Condition | Formula |
|---|---|---|
| P | neighbourhood preservation | $`E(x,u)\Rightarrow E(s(x),s(u))`$, i.e. $`s(\Gamma^{+}(x))\subseteq\Gamma^{+}(s(x))`$ |
| I | local injectivity | $`u\ne v`$ in $`\Gamma^{+}(x)`$ implies $`s(u)\ne s(v)`$ |
| X | strict extension | $`\exists w\,\bigl(E(s(x),w)\wedge\neg\exists u\,(E(x,u)\wedge s(u)=w)\bigr)`$ |
| F | finite outgoing neighbourhood | $`D(x)<\infty`$ |

Inherited without re-audit (see SOURCE_PROVENANCE.md; record NOT_RERUN): the intrinsic definability of $`s(x)=4x`$ in $`\mathcal G_2`$ and the composite-state coincidence result (Intrinsic Architecture, IAS-I v003 T2), the failure of parameter-free first-order identification of origins for $`k\ge 3`$ (IAS-I v003 T6), the locality theorem (IAS-I v004 T3), the existence of the history growth rate $`\lambda`$ (Binary Architecture).

Numbering: AXA-T (theorems), AXA-L (inherited lemma verified here), AXA-C (counterexamples), AXA-O (open).

---

## AXA-T08 — Structural rhythm law

**Statement.** Let $`k\ge 2`$, $`x=2^{a}m`$ with $`m`$ odd, $`C=C_k(m)`$ and $`x_n=2^{kn}x`$. Then

```math
D_k(x_n)=C\Bigl(1+n+\Bigl\lfloor\frac{a+n}{k-1}\Bigr\rfloor\Bigr),\qquad
\Delta_n:=D_k(x_{n+1})-D_k(x_n)=C\cdot\begin{cases}2,& a+n\equiv k-2 \pmod{k-1},\\ 1,&\text{otherwise.}\end{cases}
```

For $`k=2`$ every increment is $`2C`$. For $`k\ge 3`$ the increments are periodic of minimal period $`k-1`$, with $`k-2`$ increments equal to $`C`$ and one equal to $`2C`$ per period. Consequently, from the degree sequence along the trajectory:

1. if all increments are equal, $`k=2`$ and $`C=\Delta/2`$;
2. otherwise $`C=\min_n\Delta_n`$, $`k-1`$ is the distance between two consecutive doubled increments, and $`a\bmod (k-1)\equiv k-2-n_0`$ where $`n_0`$ is the index of the first doubled increment.

**Proof.** By AXA-T05, $`D_k(2^{a'}m)=C\,(1+\lfloor a'/(k-1)\rfloor)`$. With $`a'=a+kn=a+n+(k-1)n`$ this equals $`C\,(1+n+\lfloor (a+n)/(k-1)\rfloor)`$. Subtracting consecutive terms gives $`\Delta_n=C\,(1+\lfloor (a+n+1)/(k-1)\rfloor-\lfloor (a+n)/(k-1)\rfloor)`$, and the floor difference is $`1`$ exactly when $`k-1\mid a+n+1`$, that is $`a+n\equiv k-2`$. For $`k=2`$ every integer is $`\equiv 0 \pmod 1`$. The recovery statements read off these formulas: a doubled increment occurs exactly at $`n\equiv k-2-a \pmod{k-1}`$. $`\square`$

**Interpretation.** By AXA-T14, $`\Delta_n`$ is the number of continuations of $`x_{n+1}`$ outside the transported neighbourhood of $`x_n`$: the rhythm is the rhythm of strict extension. The reconstruction is observational: the observer is given the trajectory and its degree sequence. The nesting exponent, the divisor-count invariant $`C`$ of the odd part and the class of the binary valuation modulo $`k-1`$ are recoverable although individual states are not first-order identifiable for $`k\ge 3`$ (architectural identity as against individual identity).

Normalised increments for $`a=0`$: $`k=2`$: 2, 2, … (period 1); $`k=3`$: 1, 2, 1, 2, …; $`k=4`$: 1, 1, 2, …; $`k=5`$: 1, 1, 1, 2, …; $`k=6`$: 1, 1, 1, 1, 2, … (results/rhythm.csv).

Evidence: closed form against degrees from the factorization of $`x_n`$ for $`k=2,\dots,8`$, six pairs $`(a,m)`$, $`n\le 14`$ (0 mismatches); against plain label counting (100 cases, 0 mismatches) and independently (verifier V1); recovery of $`(k,C,a\bmod (k-1))`$ in 6400 generator cases and 420 verifier cases, all correct.

## AXA-T09 — Exact degree-tie criterion on the carrier

**Statement.** Let $`x=4^{n}`$. Its admissible labels are $`N=2^{j}`$, $`0\le j\le 2n`$, with continuations $`y_{j}=2^{2n-j}(2^{j}+1)^{2}`$; $`y_0=4^{n+1}=s(x)`$ and $`D(s(x))=2n+3`$. For $`1\le j\le 2n`$ put $`t_j=\tau\bigl((2^{j}+1)^{2}\bigr)=\prod_{q}(2e_q+1)`$ over the prime powers $`q^{e_q}\,\Vert\,2^{j}+1`$. Then $`D(y_j)=(2n-j+1)\,t_j`$, and $`y_j`$ has the same degree as $`s(x)`$ if and only if

```math
(2n-j+1)\,t_j=2n+3 \iff n=n_j:=\frac{(j-1)\,t_j+3}{2\,(t_j-1)} .
```

Consequently: (a) each label exponent $`j`$ produces a tie at **at most one** carrier index $`n_j`$, and only when $`2(t_j-1)`$ divides $`(j-1)t_j+3`$; (b) the tie is realized (that is, $`j\le 2n_j`$) if and only if $`t_j\le j+3`$.

**Proof.** $`2^{j}+1`$ is odd, so it is coprime to $`2^{2n-j}`$ and $`\tau`$ is multiplicative: $`D(y_j)=(2n-j+1)\,\tau((2^j+1)^2)`$. Since $`2^j+1>1`$, $`t_j`$ is an odd integer $`\ge 3`$, so $`t_j-1\ge 2`$. Solving $`(2n-j+1)t_j=2n+3`$ for $`n`$ gives $`2n(t_j-1)=(j-1)t_j+3`$. The condition $`j\le 2n_j`$ reads $`(j-1)t_j+3\ge j(t_j-1)`$, that is $`t_j\le j+3`$. $`\square`$

**Census.** All $`2^{j}+1`$, $`1\le j\le 100`$, were factored (results/tie_classification.csv). The only integral $`n_j`$ with $`j\le 100`$ are

| $`j`$ | $`2^{j}+1`$ | $`t_j`$ | $`n_j`$ |
|---:|---|---:|---:|
| 4 | $`17`$ | 3 | 3 |
| 6 | $`5\cdot 13`$ | 9 | 3 |
| 8 | $`257`$ | 3 | 6 |
| 16 | $`65537`$ | 3 | 12 |
| 24 | $`97\cdot 257\cdot 673`$ | 27 | 12 |

Hence, for $`1\le n\le 50`$ (the range covered by $`j\le 2n\le 100`$), the carrier states with a non-distinguished continuation of degree $`D+2`$ are exactly $`4^{3}`$ (continuations $`y_4=1156`$ and $`y_6=4225`$), $`4^{6}`$ ($`y_8=1056784`$) and $`4^{12}`$ ($`y_{16}`$ and $`y_{24}`$); all other $`n\le 50`$ have none. The classification agrees with a direct recomputation of $`D(y_j)`$ for all $`n\le 32`$ (generator) and with trial-division recomputation for $`n\le 20`$ (verifier V3). The first previously unrecorded tie state is $`4^{12}=16777216`$. Global sparsity is not proved (AXA-O08).

## AXA-T10 — Fermat-prime mechanism of degree ties

**Statement.** $`t_j=3`$ if and only if $`2^{j}+1`$ is prime. In that case $`n_j=3j/4`$, which is an integer if and only if $`4\mid j`$. Since $`2^{j}+1`$ prime forces $`j`$ to be a power of two, the ties with $`t_j=3`$ are exactly

```math
j=2^{r},\qquad n=3\cdot 2^{r-2},\qquad F_r=2^{2^{r}}+1\ \text{prime},\quad r\ge 2 .
```

The known cases are $`F_2=17`$ ($`n=3`$), $`F_3=257`$ ($`n=6`$) and $`F_4=65537`$ ($`n=12`$). $`F_5=2^{32}+1=641\cdot 6700417`$ is composite and gives no tie (verifier V5).

**Proof.** $`t_j=\prod(2e_q+1)=3`$ forces a single prime with $`e=1`$. Substituting $`t_j=3`$ in the formula of AXA-T09 gives $`n_j=(3(j-1)+3)/4=3j/4`$; validity $`j\le 2n_j`$ holds because $`t_j=3\le j+3`$. If $`j=ab`$ with $`b>1`$ odd, then $`2^{a}+1`$ is a proper divisor of $`2^{j}+1`$ (it divides $`2^{ab}+1`$ because $`b`$ is odd), so $`2^{j}+1`$ is composite; hence $`j`$ has no odd factor $`>1`$. $`\square`$

The Fermat-prime ties are one subclass. Other patterns of exponents produce further ties: for $`2^{j}+1=pq`$ with distinct primes ($`t_j=9`$), $`n_j=(9j-6)/16`$, integral iff $`j\equiv 6\pmod{16}`$ (realized at $`j=6`$, $`n=3`$); the tie at $`j=24`$ has $`t_j=27`$. The obstruction to identifying the successor by connectivity is organized by the prime-exponent pattern of the numbers $`2^{j}+1`$.

## AXA-T11 — First-order obstruction to global degree comparison

**Statement (relative to the inherited locality theorem).** If strict global degree comparison $`D(x)<D(y)`$ were definable by a first-order formula $`\varphi(x,y)`$ over $`\{=,E\}`$ in $`\mathcal G_2`$, then $`\varphi`$ restricted to the carrier $`\{4^{n}\}`$ would be a strict linear order on an infinite set of states, because $`D(4^{n})=2n+1`$ is strictly increasing (AXA-T04). The inherited locality theorem (IAS-I v004 T3, as cited in the review) excludes the definability of a strict linear order on an infinite set of states in the locally finite cover graph. Hence strict global degree comparison is not first-order definable in $`\mathcal G_2`$.

**Scope.** The reduction is proved here; the locality theorem is used in the form quoted above and has not been re-audited, in particular its precise hypotheses (definability on the whole graph versus on a definable subset) must be matched to this application. The result does not exclude first-order definitions of local growth mechanisms such as AXA-T12.

## AXA-T12 — Structural neighbourhood expansion

**Statement.** Let $`\mathcal G`$ be a directed graph, $`o\in V`$, $`s:V\to V`$, and suppose that at every state $`x`$ of the orbit $`\{s^{n}(o)\}`$ the conditions P, I, X and F hold. Then $`s(\Gamma^{+}(x))\subsetneq\Gamma^{+}(s(x))`$ and $`D(s(x))>D(x)`$ along the orbit; hence (AXA-T02) $`n\mapsto s^{n}(o)`$ is injective and (AXA-T01) the orbit is a copy of $`(\mathbb N,S,0)`$. If moreover $`E(x,s(x))`$ on the orbit, the orbit is a directed path.

**Proof.** By I the restriction of $`s`$ to $`\Gamma^{+}(x)`$ is injective, so $`|s(\Gamma^{+}(x))|=D(x)`$, finite by F. By P, $`s(\Gamma^{+}(x))\subseteq\Gamma^{+}(s(x))`$, and by X the inclusion is proper. A finite set properly contained in a finite set has smaller size: $`D(x)<D(s(x))`$. Apply AXA-T02 and AXA-T01. $`\square`$

P, I and X are first-order conditions once $`s`$ is given by a definable relation, and no numerical degree is used in their statement; finiteness F remains an explicit background hypothesis and is not expressed by a single first-order sentence. Evidence: verifier V9 (31,372 instances on random finite digraphs).

## AXA-T13 — Quadratic neighbourhood expansion

**Statement.** In $`\mathcal G_2`$ with $`s(x)=4x`$: P, I, X, F hold at every state, so $`s(\Gamma^{+}(x))\subsetneq\Gamma^{+}(s(x))`$.

**Proof.** F: $`D(x)=\tau(x)`$. P: if $`u=x(N+1)^{2}/N`$ with $`N\mid x`$ then $`N\mid 4x`$ and $`4u=4x(N+1)^{2}/N\in\Gamma^{+}(4x)`$. I: $`u\mapsto 4u`$ is injective. X: write $`x=2^{a}m`$, $`m`$ odd. The label $`N=2^{a+1}`$ divides $`4x=2^{a+2}m`$ but not $`x`$. Its endpoint lies in $`\Gamma^{+}(4x)`$. It is not in $`4\Gamma^{+}(x)`$: for fixed base $`4x`$ distinct labels give distinct endpoints (the function $`N\mapsto N+2+1/N`$ is strictly increasing on $`N\ge 1`$), and the transported endpoints $`4u`$ are the endpoints of the labels of $`x`$ at base $`4x`$. $`\square`$

## AXA-T14 — Generalized neighbourhood expansion

**Statement.** In $`\mathcal G_k`$, $`k\ge 2`$, with the externally supplied $`s_k(x)=2^{k}x`$: P, I, X, F hold at every state. With $`a=v_2(x)`$, the new continuations $`\Gamma^{+}(s_k(x))\setminus s_k(\Gamma^{+}(x))`$ are the endpoints of the labels $`N`$ with $`N^{k-1}\mid 2^{k}x`$ and $`N^{k-1}\nmid x`$; their number is $`\Delta=C_k(m)\bigl(\lfloor (a+k)/(k-1)\rfloor-\lfloor a/(k-1)\rfloor\bigr)\ge 1`$ and $`N=2^{\lfloor (a+k)/(k-1)\rfloor}`$ is one of them.

**Proof.** *Distinctness of labels.* The endpoint is $`x\,(N+1)^{k}/N^{k-1}`$. Since $`\gcd(N,N+1)=1`$ the fraction $`(N+1)^{k}/N^{k-1}`$ is in lowest terms with denominator $`N^{k-1}`$, so equal multipliers force equal labels. (The multiplier is not monotone in $`N`$ for $`k\ge 3`$: for $`k=3`$ it is $`8`$ at $`N=1`$ and $`27/4`$ at $`N=2`$, so monotonicity cannot be used.) Hence $`D_k(x)`$ equals the number of labels and $`u\mapsto 2^{k}u`$, injective, satisfies I. P: if $`N^{k-1}\mid x`$ then $`N^{k-1}\mid 2^{k}x`$ and $`2^{k}\cdot x(N+1)^{k}/N^{k-1}`$ is the endpoint of $`N`$ at $`2^{k}x`$. X and the count: the endpoints of labels of $`2^{k}x`$ not in the transported set are those of labels with $`N^{k-1}\nmid x`$, by distinctness; by AXA-T05 their number is $`D_k(2^kx)-D_k(x)=\Delta\ge 1`$. For $`N=2^{j}`$: $`(k-1)j\le a+k`$ iff $`j\le\lfloor (a+k)/(k-1)\rfloor`$ and $`(k-1)j>a`$ iff $`j>\lfloor a/(k-1)\rfloor`$. $`\square`$

Evidence: $`k=2,\dots,6`$, $`1\le x\le 1500`$: P, I, X hold and the number of new continuations equals the closed-form increment in every case (generator, 0 failures; verifier V8 for $`k=2,3,4`$, $`x\le 300`$, including the explicit new label). Table: results/neighbourhood_expansion.csv. The intrinsic definability of $`s_k`$ for $`k\ge 3`$ remains open (AXA-O02).

## AXA-L01 — The relation U (inherited coincidence result, verified)

For $`x\in V`$ and $`v\in\Gamma^{+}(x)`$ let

```math
U(x,v)\;\equiv\;E(x,v)\wedge\forall u\,\bigl[(E(x,u)\wedge u\ne v)\Rightarrow\exists w\,(E(u,w)\wedge E(v,w))\bigr].
```

**Statement.** In $`\mathcal G_2`$: if $`D(x)\ge 3`$ then $`\{v:U(x,v)\}=\{4x\}`$; if $`x`$ is prime then it equals $`\{4x,(x+1)^{2}\}`$; if $`x=1`$ it equals $`\{4\}`$. Moreover $`U(x,4x)`$ holds for every $`x`$: for each other continuation $`u`$ of $`x`$, $`4u`$ is a continuation of both $`u`$ (label $`1`$) and $`4x`$ (label $`N`$, $`N\mid 4x`$).

**Standing.** The uniqueness for $`D(x)\ge 3`$ is the composite-state portion of the inherited IAS-I v003 T2 result and is not proved in this release. It was verified for every $`x\le 20000`$ (generator; 17737 states with $`\tau\ge 3`$, 2262 primes, $`x=1`$; no violation) and by a separate literal implementation for $`x\le 1500`$ (verifier V6). AXA-T15 and AXA-T16 are proved relative to this statement.

## AXA-T15 — Uniqueness of the edge-preserving continuation

**Statement (relative to AXA-L01).** Let $`f:V\to V`$ on the positive integers with the nesting relation of $`\mathcal G_2`$ satisfy

- (EC) $`E(x,f(x))`$ for every $`x`$, and
- (EP) $`E(x,y)\Rightarrow E(f(x),f(y))`$ for all $`x,y`$.

Then $`f(x)=4x`$ for every $`x`$. Conversely $`x\mapsto 4x`$ satisfies (EC) and (EP) (AXA-T13). No injectivity, degree growth, expansion or order is assumed.

**Proof.** *Step 1: $`f(x)`$ satisfies $`U(x,\cdot)`$.* Let $`u\in\Gamma^{+}(x)`$, $`u\ne f(x)`$. By (EC) at $`u`$, $`E(u,f(u))`$; by (EP), $`E(f(x),f(u))`$. So $`w=f(u)`$ is a common continuation of $`u`$ and $`f(x)`$, and $`U(x,f(x))`$ holds.

*Step 2: states with $`D(x)\ge 3`$.* By AXA-L01, $`f(x)=4x`$.

*Step 3: $`x=1`$ and $`x`$ prime.* $`\Gamma^{+}(1)=\{4\}`$, so $`f(1)=4`$. For a prime $`p`$, Step 1 and AXA-L01 leave $`f(p)\in\{4p,(p+1)^{2}\}`$. The state $`4p`$ has at least three divisors, so $`D(4p)\ge 3`$ and Step 2 gives $`f(4p)=16p`$. Since $`E(p,4p)`$, (EP) gives $`E(f(p),16p)`$. Every elementary transition satisfies $`y\ge 4z`$, because $`(N+1)^{2}/N=4+(N-1)^{2}/N\ge 4`$. If $`f(p)=(p+1)^{2}`$ this would give $`16p\ge 4(p+1)^{2}`$, which is false since $`(p+1)^{2}>4p`$. So $`f(p)=4p`$. $`\square`$

(The same inequality gives the structure of the argument in general: from $`E(x,4x)`$, $`f(4x)=16x`$ and (EP), $`16x\ge 4f(x)`$, i.e. $`f(x)\le 4x`$; (EC) gives $`f(x)\ge 4x`$.) Evidence: AXA-L01 as above; the elimination in Step 3 checked for all primes below 5000 (generator).

**Chain.** Relational compatibility (EC, EP) $`\Rightarrow`$ unique continuation $`s`$ $`\Rightarrow`$ proper neighbourhood expansion (AXA-T13) $`\Rightarrow`$ non-recurrence (AXA-T12) $`\Rightarrow`$ generated successor carrier (AXA-T01). Specific to quadratic nesting; extension to $`k\ge 3`$ is open (AXA-O07).

## AXA-T16 — Two-level relational successor reconstruction

**Statement (relative to AXA-L01).** Let

```math
\Sigma(x,v)\;\equiv\;E(x,v)\wedge\forall u\,\Bigl[E(x,u)\Rightarrow\exists w\,\bigl(U(u,w)\wedge E(v,w)\bigr)\Bigr].
```

Then $`\mathcal G_2\models\Sigma(x,v)`$ if and only if $`v=4x`$.

**Proof.** ($`\Leftarrow`$) Let $`u\in\Gamma^{+}(x)`$; $`w=4u`$ satisfies $`U(u,w)`$ by AXA-L01 and $`E(4x,4u)`$ by AXA-T13. ($`\Rightarrow`$) Take $`u=4x\in\Gamma^{+}(x)`$. Every continuation of $`x`$ has a square factor $`>1`$ (it is $`(x/N)(N+1)^{2}`$), so $`u`$ has at least three divisors and by AXA-L01 the only $`w`$ with $`U(4x,w)`$ is $`16x`$. Thus $`E(v,16x)`$, so $`16x\ge 4v`$ and $`v\le 4x`$; $`E(x,v)`$ gives $`v\ge 4x`$. $`\square`$

$`\Sigma`$ uses only $`E`$ and equality and no case distinction between prime and composite $`x`$. The definability of $`s`$ was established in Intrinsic Architecture; the contribution here is the uniform characterization through relational compatibility. Evidence: $`\{v:\Sigma(x,v)\}=\{4x\}`$ for $`x\le 250`$ (generator) and $`x\le 60`$ with a literal implementation (verifier V7).

---

## Independence of the structural conditions

AXA-T12 asserts P+I+X+F $`\Rightarrow`$ non-recurrent orbit. Each countermodel below satisfies three of the four conditions at both orbit points $`a,b`$ and has the recurrent orbit $`a\to b\to a`$.

**AXA-C02 (P fails).** $`\Gamma^{+}(a)=\{b,c\}`$, $`\Gamma^{+}(b)=\{a,d\}`$, $`\Gamma^{+}(c)=\Gamma^{+}(d)=\emptyset`$; $`s(a)=b`$, $`s(b)=a`$, $`s(c)=c`$, $`s(d)=d`$. Then $`s(\Gamma^{+}(a))=\{a,c\}\not\subseteq\{a,d\}`$. I holds ($`s`$ is injective), X holds ($`d\notin\{a,c\}`$; at $`b`$: $`c\notin\{b,d\}`$), F holds.

**AXA-C03 (I fails).** $`\Gamma^{+}(a)=\{b,c,d\}`$, $`\Gamma^{+}(b)=\{a,e,f\}`$, others empty; $`s(a)=b`$, $`s(b)=a`$, $`s(c)=s(d)=e`$, $`s(e)=s(f)=c`$. Then $`s(\Gamma^{+}(a))=\{a,e\}\subsetneq\Gamma^{+}(b)`$ and $`s(\Gamma^{+}(b))=\{b,c\}\subsetneq\Gamma^{+}(a)`$, so P, X, F hold, but $`s(c)=s(d)`$ collapses two neighbours.

**AXA-C04 (X fails).** The directed two-cycle $`\Gamma^{+}(a)=\{b\}`$, $`\Gamma^{+}(b)=\{a\}`$ with $`s(a)=b`$, $`s(b)=a`$: $`s(\Gamma^{+}(x))=\Gamma^{+}(s(x))`$ exactly; P, I, F hold.

**AXA-C05 (F fails).** $`\Gamma^{+}(a)=\{b,c_0,c_1,\dots\}`$, $`\Gamma^{+}(b)=\{a,c_0,c_1,\dots\}`$, $`s(a)=b`$, $`s(b)=a`$, $`s(c_i)=c_{i+1}`$. Then $`s(\Gamma^{+}(a))=\{a,c_1,c_2,\dots\}=\Gamma^{+}(b)\setminus\{c_0\}`$ and symmetrically at $`b`$. P, I, X hold; the neighbourhoods are infinite, a proper embedding does not increase an infinite cardinality, and the orbit recurs.

| Countermodel | P | I | X | F | non-recurrence |
|---|:---:|:---:|:---:|:---:|:---:|
| AXA-T12 | ✓ | ✓ | ✓ | ✓ | guaranteed |
| AXA-C02 | ✗ | ✓ | ✓ | ✓ | fails |
| AXA-C03 | ✓ | ✗ | ✓ | ✓ | fails |
| AXA-C04 | ✓ | ✓ | ✗ | ✓ | fails |
| AXA-C05 | ✓ | ✓ | ✓ | ✗ | fails |

**Scope.** The four conditions are mutually independent as hypotheses of AXA-T12 over arbitrary directed graphs with a selected continuation, with the conditions evaluated along the orbit. They are not necessary for non-recurrence: the infinite directed ray (AXA-K02) has an injective orbit without X. Evidence: finite models recomputed from the literal definitions (generator, verifier V10); AXA-C05 on a window of 80 indices.

---

## Open problems

| ID | Problem | Standing |
|---|---|---|
| AXA-O01 | Minimal relational conditions for intrinsic successor selection | AXA-T15 and AXA-T16 give a sufficient pair of conditions for $`k=2`$; minimality open |
| AXA-O02 | Arithmetic interpretations in higher-degree nesting: the established obstruction to parameter-free first-order identification of origins ($`k\ge 3`$) is separate from recovery through stronger languages or alternative interpretations | open |
| AXA-O03 | Relative independence of the structural assumptions | independence of P, I, X, F as hypotheses of AXA-T12 established (AXA-C02 to C05); independence in the sense of necessity open |
| AXA-O04 | Non-arithmetic primitive formulation of nesting | open |
| AXA-O05 | Recovery of several axiomatic systems from shared structural principles | open |
| AXA-O06 | Convergence of the stepwise generative-information increment along the carrier | open |
| AXA-O07 | Uniqueness of the edge-preserving continuation for $`k\ge 3`$ | open |
| AXA-O08 | Classification and distribution of carrier degree ties (complete for $`n\le 50`$; global sparsity and finiteness of the Fermat subclass unknown) | open |
| AXA-O09 | Neighbourhood expansion in Gaussian and completed architectures | open |
| AXA-O10 | Derivation from a non-arithmetic primitive nesting theory | open |
| AXA-O11 | Classification of minimal structural mechanisms supporting Peano succession | open |
| AXA-O12 | A proof of AXA-L01 (uniqueness of the $`U`$-neighbour for $`D(x)\ge 3`$) inside this programme | open |
