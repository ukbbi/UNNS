# AXA-I v012 — Theorem and evidence register

**Transcendence thresholds, arbitrary schedules and recoverable information: how the continuation rule of an indefinitely extended history decides the arithmetic nature of its limit, and what finitely many degrees can and cannot see**

Authorship: UNNS Research Collective. Numbering continues from v011 (AXA-T81 to AXA-T89; AXA-O45 to O49 are carried and updated, AXA-O50 is new). v001 to v011 are frozen and unchanged; corrections to earlier statements and to the two independent reviews of v011 are in CORRECTIONS.md.

## Governing questions

1. v011 left the constant-ratio schedules $`N_{m+1}=A_m^{c}`$ with $`c\ge2`$ undecided (AXA-O45). Is there a growth criterion for transcendence of a dyadic normalized limit that is sharp, and what does it decide?
2. Can every sequence of positive-integer labels, not only powers of two, be realized as the active labels of one admissible history (AXA-O47)?
3. v011 T80 showed that one degree $`k`$ cannot distinguish a rational from a transcendental limit. How much do finitely many degrees, all degrees, or two consecutive labelled degrees recover (AXA-O46)?

**Answers.** (1) Yes. With $`\Theta_m=a_{m+1}/s_m=\log N_{m+1}/\log A_m`$ (the *growth coordinate*), $`\limsup\Theta_m>1`$ implies transcendence of the limit (Ridout's theorem; T81), the constant $`1`$ cannot be lowered (the squaring schedule has $`\Theta_m\to1`$ and limit $`2`$), and the continuation rules $`N_{m+1}=A_m^{c_m}`$ split exactly: the limit is rational if $`c_m=1`$ eventually and transcendental otherwise (T83). Changing the single integer $`c`$ from $`1`$ to $`2`$ changes the limit from $`3`$ to a transcendental number. A slowly growing schedule, $`N_{m+1}=2N_m`$, is also transcendental, by modular-function theory (T84); so transcendence is not decided by growth speed alone. (2) Yes: every sequence of positive-integer labels occurs as the active steps of one admissible history, with the normalized state $`x_m/(P_mA_m)=Q_m^{\,k}`$ (T85, T86); the marking of the active steps remains information supplied by the construction (AXA-O49). (3) No finite family of degrees recovers the limit's nature (T88); the complete family of degrees recovers the dyadic schedule (T89); and two consecutive degrees with *labelled* maps recover the field operations, which is an encoding-faithfulness statement and not an intrinsic detection of transcendence (T87).

## Setting and conventions

As in v011: $`r_N=(N+1)^k/N^{k-1}`$; a step $`x\mapsto xr_N`$ in the positive-integer architecture is admissible iff $`N^{k-1}\mid x`$; label $`1`$ is neutral ($`r_1=2^k`$); a history with $`s`$ neutral steps and active labels $`N_1,\dots,N_m`$ ends at $`2^{ks}A_mQ_m^{\,k}`$, $`A_m=\prod N_j`$, $`Q_m=\prod(1+1/N_j)`$; the normalized state is $`x/(2^{ks}A_m)=Q_m^{\,k}`$ and the normalization is a convention. A **dyadic schedule** is a sequence of positive integers $`a_j`$ with active labels $`N_j=2^{a_j}`$; $`s_m=a_1+\dots+a_m`$; $`Q_m=B_m/2^{s_m}`$ with $`B_m=\prod_{j\le m}(2^{a_j}+1)`$ **odd**, so the reduced denominator of $`Q_m`$ is exactly $`2^{s_m}`$. By v011 T77(1), every dyadic schedule is realized by an admissible history (label-$`1`$ padding). $`L=\lim Q_m=\prod_j(1+2^{-a_j})`$ when it converges. The universal group of the positive-integer architecture is $`G_k=\bigoplus_p\mathbb Z/k`$ (AXA-T46) and, for a dyadic history, $`[x_m]=(s_m\bmod k)e_2`$ (v011 T80).

Inherited and NOT_RERUN as theorems: v011 T74 to T80 (including the class formula of T80), v010 T67 to T69, AXA-T46, v008 T59, v009 T60. Classical results used (CITED, not re-proved):

- **Ridout's theorem** (D. Ridout, *Rational approximations to algebraic numbers*, Mathematika 4 (1957), 125–131): if $`\alpha`$ is a real algebraic number, $`S`$ a finite set of primes and $`\varepsilon>0`$, then only finitely many rationals $`p/q`$ with $`p\in\mathbb Z`$ and $`q`$ a positive integer all of whose prime factors lie in $`S`$ satisfy $`\lvert\alpha-p/q\rvert<q^{-1-\varepsilon}`$. Only the case $`S=\{2\}`$ is used.
- **Mahler–Manin theorem** (K. Barré-Sirieix, G. Diaz, F. Gramain, G. Philibert, *Une preuve de la conjecture de Mahler–Manin*, Invent. Math. 124 (1996), 1–9): for complex $`q`$ with $`0<\lvert q\rvert<1`$, at least one of $`q`$ and $`J(q)`$ is transcendental, where $`J(q)=j(\tau)`$, $`q=e^{2\pi i\tau}`$.
- The identity $`j(\tau)=(t+256)^3/t^2`$ with $`t=(\eta(\tau)/\eta(2\tau))^{24}`$ (classical; checked here coefficientwise).
- The Euler product $`\prod_{j\ge1}(1+1/j^2)=\sinh(\pi)/\pi`$ and Nesterenko's theorem (1996) that $`\pi`$ and $`e^\pi`$ are algebraically independent, only in the examples after T86 (as in v011).

Status flags: PROVED, INHERITED, NOT_RERUN, FINITE_CHECK, COMPUTED_EXACT, CITED, OPEN. Illustrative examples are methodology, not novelty claims; identifiers are provisional (AXA-O13).

| ID | Result | Status | Provenance |
|---|---|---|---|
| AXA-T81 | Dyadic transcendence threshold: $`\limsup a_{m+1}/s_m>1`$ implies transcendence; the constant $`1`$ is sharp | PROVED; CITED (Ridout); FINITE_CHECK | both reviews; re-derived; tail lemma extended here |
| AXA-T82 | Growth coordinate $`\Theta_m`$: approximation exponent of $`Q_m`$; algebraic limits force $`\limsup\Theta_m\le1`$ | PROVED; COMPUTED_EXACT | review A (derivation); corollaries new here |
| AXA-T83 | Multiplicative recurrences $`N_{m+1}=A_m^{c_m}`$: rational iff $`c_m=1`$ eventually, else transcendental | PROVED; COMPUTED_EXACT | both reviews (constant $`c`$); general dichotomy new here |
| AXA-T84 | Consecutive amplification $`\prod(1+q^n)`$ is transcendental; the schedules $`N_j=b^j`$ | PROVED from CITED inputs; FINITE_CHECK | review B; extension to all $`b\ge2`$ here |
| AXA-T85 | Divisibility reachability: every $`D`$ divides the endpoint of some admissible history from any $`x`$ | PROVED; COMPUTED_EXACT | both reviews; one-pass proof with explicit exponents here |
| AXA-T86 | Universal schedule embedding: any labels $`N_j`$ are active steps of one history; $`x_m=P_mA_mQ_m^{\,k}`$ | PROVED; COMPUTED_EXACT | both reviews |
| AXA-T87 | Two consecutive labelled degrees determine the operations of a characteristic-zero field | PROVED; COMPUTED_EXACT | review B; scope statement new here |
| AXA-T88 | No finite family of degrees separates rational from transcendental limits | PROVED; COMPUTED_EXACT | both reviews; explicit construction here |
| AXA-T89 | The complete family of degrees recovers the dyadic schedule | PROVED; COMPUTED_EXACT | both reviews |

## Lemma 0 — tail inequality for eventually strictly increasing schedules

Let $`(a_j)`$ be positive integers, strictly increasing from index $`j_0`$ on, and $`L=\prod_j(1+2^{-a_j})`$. Then $`L<\infty`$ and, for every $`m\ge j_0-1`$,
```math
2^{-a_{m+1}}\ \le\ L-Q_m\ <\ 4L\cdot2^{-a_{m+1}} .
```

**Proof.** Write $`L=Q_mT_m`$, $`T_m=\prod_{j>m}(1+2^{-a_j})`$. Lower bound: $`T_m-1\ge2^{-a_{m+1}}`$ and $`Q_m\ge1`$. Upper bound: the exponents $`a_{m+1}<a_{m+2}<\cdots`$ are distinct integers $`\ge a_{m+1}`$, so $`u=\sum_{j>m}2^{-a_j}\le2^{1-a_{m+1}}\le1`$; by convexity $`e^u-1\le(e-1)u`$ on $`[0,1]`$, hence $`T_m-1\le(e^u-1)<2(e-1)2^{-a_{m+1}}<3.44\cdot2^{-a_{m+1}}`$, and $`Q_m\le L`$. $`\square`$

(This is the tail inequality of v011 T77 with the hypothesis relaxed from "strictly increasing" to "eventually strictly increasing" and a constant that depends on $`L`$; the greedy expansions of v011 T78 are of this kind, since $`a_1\le a_2\le\cdots`$ with $`a_j`$ strictly increasing after the first $`a_j\ge2`$.)

## AXA-T81 — The dyadic transcendence threshold

**Statement.** Let $`(a_j)`$ be positive integers, strictly increasing from some index on, with $`s_m=\sum_{j\le m}a_j`$ and $`L=\prod_{j\ge1}(1+2^{-a_j})`$. If
```math
\limsup_{m\to\infty}\frac{a_{m+1}}{s_m}>1 ,
```
then $`L`$ is transcendental, and so is $`L^k`$ for every $`k\ge1`$. The constant $`1`$ cannot be replaced by any smaller number: for $`a_j=2^{j-1}`$ one has $`a_{m+1}/s_m=2^m/(2^m-1)\to1`$ and $`L=2`$.

**Proof.** Choose $`\varepsilon>0`$ with $`a_{m+1}\ge(1+2\varepsilon)s_m`$ for infinitely many $`m`$, and put $`q_m=2^{s_m}`$. By Lemma 0, along those $`m`$,
```math
0<L-\frac{B_m}{q_m}<4L\,q_m^{-(1+2\varepsilon)}<q_m^{-(1+\varepsilon)}
```
for all large $`m`$ (since $`q_m^{\varepsilon}>4L`$ once $`s_m`$ is large). The rationals $`B_m/q_m=Q_m`$ are pairwise distinct ($`Q_m`$ is strictly increasing) and their denominators are powers of $`2`$. *$`L`$ is not rational:* if $`L=u/v`$ then $`L-B_m/q_m=(uq_m-vB_m)/(vq_m)`$ is positive with denominator dividing $`vq_m`$, so it is at least $`1/(vq_m)`$; with the displayed bound this gives $`q_m^{\varepsilon}<v`$, true for only finitely many $`m`$. *$`L`$ is not algebraic:* by Ridout's theorem with $`S=\{2\}`$, an algebraic $`L`$ has only finitely many approximations $`p/2^n`$ with $`\lvert L-p/2^n\rvert<2^{-n(1+\varepsilon)}`$. Hence $`L`$ is neither rational nor algebraic, i.e. transcendental. If $`L^k=\beta`$ were algebraic, $`L`$ would be a root of $`x^k-\beta`$, hence algebraic. Sharpness: the squaring schedule is strictly increasing, has $`\limsup=1`$ and the rational limit $`2`$ (v011 T78(3)). $`\square`$

**Reading.** v011 T77 required $`\limsup a_{m+1}/s_m=\infty`$ (Liouville). The classical Roth theorem would give the criterion $`>2`$ for denominators $`2^{s_m}`$; Ridout's theorem, which allows a fixed set of primes in the denominator, lowers it to $`>1`$, which is the dyadic organization of the history at work. The criterion is sufficient, not necessary: $`a_j=j`$ has $`\Theta_m\to0`$ and is transcendental (T84).

**Evidence.** results/t81_t82_threshold_growth.csv: for the schedules $`c=2,3,4`$, $`c_m=m+3`$, $`a_j=j`$, $`a_j=3j`$ at several $`m`$, $`B_m`$ is odd and $`2^{-a_{m+1}}\le L-Q_m<4L\,2^{-a_{m+1}}`$ (exact rational arithmetic with a guarded truncation); verifier V1 (300 random strictly increasing schedules, 1200 $`(a,m)`$ pairs) and V1b (the Ridout-type inequality $`\lvert L-B_m/2^{s_m}\rvert<2^{-s_m(1+\varepsilon)}`$, $`\varepsilon=(c-1)/2`$, at the stages with $`s_m\ge12`$ for $`c=2,3,4`$). These check the finite inequalities that feed Ridout's theorem; they do not and cannot check the limit statement.

## AXA-T82 — The growth coordinate

**Definition.** For a dyadic schedule, $`\Theta_m=a_{m+1}/s_m=\log N_{m+1}/\log A_m`$.

**Statement.** Under the hypothesis of Lemma 0, with $`q_m=2^{s_m}`$ and $`m\ge j_0-1`$,
```math
\Theta_m-\frac{\log_2(4L)}{s_m}\ <\ \frac{-\log_2(L-Q_m)}{\log_2q_m}\ \le\ \Theta_m .
```
Consequences: (a) the approximation exponent of the distinguished rationals $`Q_m`$ to $`L`$ is $`\Theta_m+O(1/s_m)`$; (b) *if $`L`$ is algebraic (in particular rational) then $`\limsup\Theta_m\le1`$* (contrapositive of T81); (c) if $`x>1`$ is algebraic, the greedy dyadic expansion of $`x`$ (v011 T78) has $`\limsup a_{m+1}/s_m\le1`$.

**Proof.** Take $`-\log_2`$ in Lemma 0 and divide by $`s_m`$. (b) is T81. (c) The greedy exponents are strictly increasing after the first $`a_j\ge2`$ (v011 T78(1)) and their product is $`x`$. $`\square`$

**Reading.** $`\Theta_m`$ is a coordinate of an indefinitely continued history: it compares the size of the next label with the accumulated content of the previous ones. Large values (more than $`1`$ infinitely often) force transcendence; algebraic limits live in $`\limsup\Theta\le1`$; the converse is false ($`a_j=j`$). Which profiles of $`\Theta`$ below $`1`$ occur for algebraic and for transcendental limits is open (AXA-O50).

**Evidence.** The same table (columns $`\Theta_m`$, $`-\log_2(L-Q_m)/s_m`$, and the check that their difference lies in $`[0,\log_2(4L)/s_m)`$); results/greedy_theta.csv: greedy expansions (6000-bit approximations, up to 90 terms) of $`2`$, $`3`$, $`\sqrt2`$, $`\varphi`$, $`e`$, $`\pi`$; for $`2`$ the ratio $`2^m/(2^m-1)`$ tends to $`1`$ from above and for $`3`$ it equals $`1`$, for $`\sqrt2`$ and $`\varphi`$ it stays below $`0.26`$ for $`m\ge8`$ and decreases (verifier V8 recomputes $`\sqrt2`$, $`\varphi`$ with a different greedy algorithm). This is consistency with (c), not a proof of anything about those numbers.

## AXA-T83 — Multiplicative continuation rules: the exact dichotomy

**Statement.** Let $`N_1=2`$ and $`N_{m+1}=A_m^{\,c_m}`$ with positive integers $`c_m`$ ($`A_m=\prod_{j\le m}N_j`$). Then $`N_j=2^{a_j}`$ with $`a_1=1`$, $`a_{m+1}=c_ms_m`$, $`s_{m+1}=(1+c_m)s_m`$, and $`\Theta_m=c_m`$. Let $`L=\prod_{j\ge1}(1+1/N_j)`$.
1. If $`c_m=1`$ for all $`m\ge M`$, then $`L=Q_M\cdot\dfrac{2^{s_M}}{2^{s_M}-1}`$ is rational; for $`c_m\equiv1`$ ($`N_{m+1}=A_m`$), $`L=3`$.
2. If $`c_m\ge2`$ for infinitely many $`m`$, then $`L`$ (and every power $`L^k`$) is transcendental.
3. For constant $`c`$: $`s_m=(c+1)^{m-1}`$; $`L_c=3`$ if $`c=1`$ and $`L_c`$ is transcendental for every $`c\ge2`$; the active exponents are $`1,1,2,4,8,\dots`$ ($`c=1`$), $`1,2,6,18,54,\dots`$ ($`c=2`$), $`1,3,12,48,192,\dots`$ ($`c=3`$), $`1,4,20,100,500,\dots`$ ($`c=4`$).

Hence the limit is rational exactly when the continuation rule is eventually the product recurrence $`N_{m+1}=A_m`$, and transcendental otherwise.

**Proof.** The recursion for $`a_j`$ follows from $`A_m=2^{s_m}`$. (1) For $`m\ge M`$, $`a_{m+1}=s_m`$ and $`s_{m+1}=2s_m`$, so $`s_m=2^{m-M}s_M`$ and $`\prod_{m\ge M}(1+2^{-a_{m+1}})=\prod_{i\ge0}(1+x^{2^i})`$ with $`x=2^{-s_M}`$; telescoping, $`(1-x)\prod_{i<n}(1+x^{2^i})=1-x^{2^n}\to1`$, so the product is $`1/(1-x)`$ and $`L=Q_M/(1-x)`$. For $`c_m\equiv1`$, $`M=1`$, $`Q_1=\tfrac32`$, $`s_1=1`$: $`L=\tfrac32\cdot2=3`$. (2) For $`m\ge2`$, $`a_{m+1}=c_ms_m\ge s_m>a_m`$ (as $`a_m=s_m-s_{m-1}`$), and $`a_3\ge s_2=1+c_1>c_1=a_2`$; so the exponents are strictly increasing from $`j=2`$ on, and $`\limsup\Theta_m=\limsup c_m\ge2>1`$: T81 applies. (3) is (1) and (2) for constant $`c`$; $`s_{m+1}=(c+1)s_m`$ with $`s_1=1`$. $`\square`$

**Reading.** The nesting operation and the admissibility rule are the same for $`c=1`$ and $`c=2`$; the only difference is one integer in the continuation rule, and it moves the normalized limit from $`3`$ to a transcendental number. The finding of v011 is thereby sharpened: what decides the arithmetic nature of a limit is not an intrinsic property of the nesting law but the organization of the continuation (AXA-O45). The v011 schedule $`c_m=m+3`$ is the case $`c_m\to\infty`$ and is now covered by T81 as well as by Liouville's criterion.

**Evidence.** results/t83_dichotomy.csv: the four eventually-$`1`$ rules have the exact identity $`Q_J=Q_M(1-x^{2^{J-M}})/(1-x)`$ and the rational limits $`3`$, $`15/7`$, $`771/455`$, $`257/91`$ with the gap $`<2^{-s_M2^{J-M-1}}`$ at $`J=13`$; the four rules with $`c_m\ge2`$ infinitely often ($`c=2`$, $`c=3`$, $`c_m=2`$ at $`m=2^i`$, $`c_m=m+3`$) have $`\Theta_m=c_m`$ and exponents strictly increasing from $`j=2`$. Verifier V2, V2b, V2c recompute the label identity $`N_{m+1}=A_m^{c_m}`$ with integers and the rational limits independently.

## AXA-T84 — Consecutive amplification and the modular invariant

**Statement.** For every algebraic $`q`$ with $`0<\lvert q\rvert<1`$ the number $`P(q)=\prod_{n\ge1}(1+q^n)`$ is transcendental. Consequently, for every integer $`b\ge2`$, $`L_b=\prod_{j\ge1}(1+b^{-j})`$ and its powers $`L_b^k`$ are transcendental: the schedule $`N_j=b^j`$ (the rule $`N_{j+1}=bN_j`$) has a transcendental normalized limit. For $`b=2^d`$ the schedule is dyadic ($`a_j=dj`$) and is realized by v011 T77(1); for general $`b`$ by T86. For $`a_j=j`$, $`\Theta_m=2/m\to0`$, so T81 is silent and T84 is the only available certificate.

**Proof.** Put $`q=e^{2\pi i\tau}`$. From $`\eta(\tau)=q^{1/24}\prod(1-q^n)`$ one gets $`\eta(2\tau)/\eta(\tau)=q^{1/24}\prod(1+q^n)`$, hence $`t:=(\eta(\tau)/\eta(2\tau))^{24}=1/(q\,P(q)^{24})`$. The classical identity
```math
j(\tau)=\frac{(t+256)^3}{t^2}
```
holds. If $`q`$ and $`P(q)`$ were both algebraic, $`t`$ would be a nonzero algebraic number, hence $`j(\tau)=J(q)`$ would be algebraic, contradicting the Mahler–Manin theorem (at least one of $`q`$, $`J(q)`$ is transcendental). For $`q=1/b`$ this gives $`L_b=P(1/b)`$ transcendental; a power $`L_b^k`$ is transcendental because an algebraic $`L_b^k`$ would make $`L_b`$ algebraic. $`\square`$

**Reading.** The transcendence input is classical and deep; it is not claimed as new. What belongs to the architecture is the realization: $`N_{j+1}=2N_j`$ and $`N_{j+1}=bN_j`$ are target-independent, slowly growing continuation rules whose normalized limits are provably transcendental. Together with T83 this shows that **transcendence is not decided by the speed of generative growth**: the rapidly growing squaring rule has the rational limit $`2`$ (telescoping), the slowly growing doubling rule has a transcendental limit (modular theory). The schedule $`a_j=j^2`$, i.e. $`\prod(1+2^{-j^2})`$, is not covered by either mechanism (AXA-O45).

**Evidence.** results/t84_modular.csv and verifier V3, V3b, V3c: the identity $`E_4^3\,w^2=(w+256q)^3\,\Delta/q`$ with $`w=\prod(1+q^n)^{-24}`$ holds as an identity of integer $`q`$-series to order $`60`$ (generator) and $`50`$ (verifier, by series division); the expansion $`j=q^{-1}+744+196884q+21493760q^2+\cdots`$ is reproduced; $`\prod(1-q^{2n})/\prod(1-q^n)=\prod(1+q^n)`$ as series. These confirm the transcription of the classical identity; they are not a proof of it. Constants: $`\prod(1+2^{-j})=2.38423102903137172\ldots`$, $`\prod(1+3^{-j})=1.56493401856701153\ldots`$.

## AXA-T85 — Divisibility reachability

**Statement.** Let $`k\ge2`$. For every pair of positive integers $`x`$ and $`D`$ there is a finite admissible history in the positive-integer architecture, starting at $`x`$, whose endpoint is divisible by $`D`$. If $`p`$ is the largest prime factor of $`D`$, all labels used are at most $`p-1`$.

**Proof.** Strong induction over the primes: let $`S(p)`$ be the statement for all $`x`$ and all $`D`$ whose prime factors are $`\le p`$, with labels $`\le p-1`$; $`S(1)`$ (that is, $`D=1`$) is trivial. Assume $`S(p^-)`$ for the previous prime $`p^-`$ and let $`D=p^bD'`$ with $`p\nmid D'`$ and all primes of $`D'`$ below $`p`$. *Step 1.* If $`v_p(x)<b`$ put $`t=\lceil(b-v_p(x))/k\rceil`$ and $`R=(p-1)^{(k-1)t}`$ (for $`p=2`$, $`R=1`$). All primes of $`R`$ are $`<p`$, so by $`S(p^-)`$ we reach $`x'`$ with $`R\mid x'`$ using labels $`N`$ with $`N+1\le p^-<p`$; such a step multiplies by $`(N+1)^k/N^{k-1}`$, which has no factor $`p`$, so $`v_p(x')=v_p(x)`$. Now apply label $`p-1`$ exactly $`t`$ times. After $`i`$ applications the state is $`x'p^{ki}/(p-1)^{(k-1)i}`$, an integer divisible by $`(p-1)^{(k-1)(t-i)}`$, so the $`(i+1)`$-st application ($`i<t`$) is admissible. Each application raises $`v_p`$ by $`k`$ ($`p\nmid p-1`$), so the endpoint $`x''`$ has $`v_p(x'')=v_p(x)+kt\ge b`$. *Step 2.* Apply $`S(p^-)`$ to $`x''`$ and $`D'`$; the labels used leave $`v_p`$ unchanged, so the endpoint $`y`$ satisfies $`D'\mid y`$ and $`p^b\mid y`$, hence $`D\mid y`$. $`\square`$

**Reading.** Divisibility is a resource that nesting can always buy: the cost of preparing the divisor $`p^b`$ is a divisibility requirement on smaller primes, so the recursion bottoms out at the neutral label $`1`$ (which doubles the $`2`$-adic content by $`k`$ each time). This is what lets labels other than powers of two be used in histories.

**Evidence.** results/t85_divisibility.csv: $`192`$ cases ($`k=2,3,4`$; $`D`$ from a list of $`22`$ values up to $`60`$ including prime powers and products; $`x=1,7,100`$), each word re-simulated step by step; verifier V4: a second algorithm (largest prime first, iterative) for $`k=2..5`$, $`18`$ values of $`D`$ up to $`121`$ and random $`x`$: $`132`$ cases, all admissible with endpoint divisible by $`D`$.

## AXA-T86 — Universal schedule embedding and normalized realization

**Statement.** Let $`k\ge2`$ and let $`(N_j)_{j\ge1}`$ be any sequence of positive integers. There is an admissible history in the positive-integer architecture, from $`x_0=1`$, in which $`N_1,N_2,\dots`$ occur as the *active* steps (in this order, interleaved with *padding* steps), and for every $`m`$ the state after the $`m`$-th active step is
```math
x_m=P_m\,A_m\,Q_m^{\,k},\qquad A_m=\prod_{j\le m}N_j,\quad Q_m=\prod_{j\le m}\Bigl(1+\frac1{N_j}\Bigr),
```
where $`P_m`$ is the product of the multipliers $`r_N`$ of all padding steps so far. Thus the normalized state $`x_m/(P_mA_m)`$ equals $`Q_m^{\,k}`$ exactly; if $`\sum1/N_j<\infty`$ it converges to $`L^k`$, $`L=\prod(1+1/N_j)`$.

**Proof.** Before the $`j`$-th active step apply T85 with $`D=N_j^{k-1}`$ to the current state; the padding word is admissible and the active step is then admissible. Every step multiplies by $`r_N=N(1+1/N)^k`$; collect the active factors into $`A_mQ_m^{\,k}`$ and the padding factors into $`P_m`$. $`\square`$

**Examples.** $`N_j=j^2`$: $`L=\sinh(\pi)/\pi`$ (classical identity) which is transcendental (Nesterenko 1996; CITED, used only here); $`N_j=b^j`$: $`L=L_b`$, transcendental by T84; $`N_j=2^{dj}`$ is the dyadic case with $`P_m=2^{ks}`$. The padding steps use labels smaller than the largest prime factor of the divisors being prepared (T85), not only the label $`1`$.

**Reading.** Every convergent product of the form $`\prod(1+1/N_j)`$ is the normalized limit of one admissible history; the dyadic restriction of v011 was a convenience, not a limit of the architecture. What remains is the *marking*: which steps count as active and which as padding is information supplied by the construction, and $`P_m`$ depends on it. A normalization recoverable from an unmarked history is not established (AXA-O49).

**Evidence.** results/t86_embedding.csv ($`k=2,3`$; schedules $`j^2`$ ($`8`$ labels), $`3^j`$ ($`6`$), $`2^j`$ ($`7`$), $`6,10,15,35,49`$): at each stage $`x_m=P_mA_mQ_m^{\,k}`$ exactly, with $`x_m`$ an integer; verifier V5 (a second padding procedure; $`8`$ schedules including random label sequences up to $`60`$) and V5b: $`\prod_{j\le60}(1+1/j^2)<\sinh(\pi)/\pi<\prod_{j\le60}(1+1/j^2)/(1-1/60)`$, with $`\pi`$ and $`e^\pi`$ from independent series. $`\sinh(\pi)/\pi=3.67607791037\ldots`$.

## AXA-T87 — Two consecutive labelled degrees determine the field operations

**Statement.** Let $`F`$ be a field of characteristic $`0`$, $`k\ge2`$, and for each label $`N\in F\setminus\{0,-1\}`$ let $`T_{k,N}`$ and $`T_{k+1,N}`$ be the permutations $`x\mapsto x\,(N+1)^k/N^{k-1}`$ and $`x\mapsto x\,(N+1)^{k+1}/N^k`$ of $`F^\times`$. Put $`S_N=T_{k+1,N}\circ T_{k,N}^{-1}`$ and $`M_N=T_{k,N}\circ S_N^{-k}`$. Then
```math
S_N(x)=x\,\frac{N+1}{N},\qquad M_N(x)=Nx,\qquad S_N(N)=N+1,\qquad M_N^{-1}(N)=1 .
```
Consequently the two labelled families determine multiplication and addition of $`F`$: $`xy=M_x(y)`$ for $`x\ne0,-1`$; $`(-1)y=M_2(M_{-1/2}(y))`$; $`z+1=S_z(z)`$ for $`z\ne0,-1`$ (with $`0+1=1`$, $`(-1)+1=0`$); and $`x+y=x\,(y/x+1)`$ with $`y/x=M_x^{-1}(y)`$ for $`x\ne0,-1`$, $`y/x=-y`$ for $`x=-1`$ (a formal zero is adjoined, with $`0+y=y`$ and $`x\cdot0=0`$).

**Proof.** Direct computation: the maps are multiplications by $`(N+1)^k/N^{k-1}`$ and $`(N+1)^{k+1}/N^k`$, whose ratio is $`(N+1)/N`$; $`S_N^{-k}`$ multiplies by $`(N/(N+1))^k`$ and $`T_{k,N}`$ by $`(N+1)^k/N^{k-1}`$, giving $`N`$. $`2`$ and $`-1/2`$ are legal labels in characteristic $`0`$. $`\square`$

**Scope (what this does and does not say).** A label is itself an element of the carrier, so the family $`N\mapsto T_{k,N}`$ is a labelled encoding of the field, and T87 states that two consecutive degrees encode it faithfully. It shows that the *labelled pair* distinguishes $`\overline{\mathbb Q}`$ from the algebraic closure of $`\mathbb Q(t)`$ (v011 T76 showed that the universal group of a single degree does not), but only because the labelled data contain the field; it is not an intrinsic detection of transcendence from unlabelled or single-degree data, and no claim is made for those. It is not an algorithm deciding transcendence of a given number either. AXA-O46 therefore stays open in its intrinsic form.

**Evidence.** results/t87_two_degree.csv and verifier V6, V6b: $`180`$ random cases per field for $`\mathbb Q`$, $`\mathbb Q(i)`$, $`\mathbb Q(\sqrt2)`$ and $`k=2,3,4`$ (generator) and $`360`$ (verifier, own field classes, $`k=2,3,5`$): the four identities hold; the generator also rebuilds $`+`$ and $`\times`$ from the maps alone, including the label $`-1`$ and $`x=0`$, with zero failures in $`540`$ tests.

## AXA-T88 — No finite family of degrees separates rational from transcendental limits

**Statement.** Let $`k_1,\dots,k_r\ge2`$ and $`K=\operatorname{lcm}(k_1,\dots,k_r)`$. There is a dyadic schedule $`(a'_j)`$, strictly increasing with $`a'_{m+1}\ge(m+1)s'_m`$ (so its normalized limit is transcendental, by v011 T77 or by T81), such that $`s'_m\equiv2^m-1\pmod K`$ for all $`m\ge1`$. Consequently, at every degree $`k_i`$ and at every active stage $`m`$, the class $`[x'_m]=(s'_m\bmod k_i)e_2`$ of its history in $`G_{k_i}`$ equals the class of the history of the squaring schedule $`a_j=2^{j-1}`$, whose normalized limit is the rational number $`2`$.

**Proof.** Put $`a'_1=1`$. Given $`s'_m`$, let $`a'_{m+1}`$ be the least integer $`\ge\max(a'_m+1,(m+1)s'_m)`$ in the residue class of $`2^{m+1}-1-s'_m`$ modulo $`K`$; then $`s'_{m+1}=s'_m+a'_{m+1}\equiv2^{m+1}-1\equiv s_{m+1}\pmod K`$ for the squaring schedule ($`s_m=2^m-1`$). The class formula is v011 T80. $`\square`$

**Reading.** This strengthens v011 T80(2), which fixed one degree: no finite collection of degree-wise universal representations recovers whether the normalized limit is rational or transcendental. The observations are *synchronized active-stage* observations: the number and timing of padding steps are not part of the class.

**Evidence.** results/t88_finite_blindness.csv: degree families $`\{2,3\}`$, $`\{2,3,5\}`$, $`\{4,6\}`$, $`\{2,\dots,8\}`$ ($`K=840`$), $`\{12,8\}`$: congruence for $`m\le12`$, strict increase, $`a'_{m+1}\ge(m+1)s'_m`$, and equality of the classes of the actual histories for $`m\le5`$ at every degree of the family (the $`2`$-adic valuation mod $`k`$ and the odd part, tested as $`B_m^k`$). Verifier V7 repeats with its own schedule search and explicit padding.

## AXA-T89 — The complete family of degrees recovers the dyadic schedule

**Statement.** Let two dyadic schedules satisfy $`s_m\equiv s'_m\pmod k`$ for all $`k\ge2`$ at a stage $`m`$. Then $`s_m=s'_m`$. If this holds at every stage, then $`a_j=a'_j`$ for all $`j`$. For $`s_m\ne s'_m`$ the degree $`k=\lvert s_m-s'_m\rvert+1`$ separates them, and the least separating degree is the least $`k\ge2`$ with $`k\nmid(s_m-s'_m)`$.

**Proof.** The difference $`d=s_m-s'_m`$ is divisible by every integer $`k\ge2`$; if $`d\ne0`$, $`k=\lvert d\rvert+1`$ does not divide it. Successive differences give $`a_m=s_m-s_{m-1}`$. $`\square`$

**Reading.** The degree-wise representations lose information individually (T80, T88) but their complete family retains the schedule: the blindness of T80 is relative to the resolution of the observation. The statement concerns the same schedule realized at every degree and compared at synchronized active stages; it does not make transcendence algorithmically decidable.

**Evidence.** results/t89_complete_family.csv: for the $`K=6`$ schedule of T88 against the squaring schedule the first two stages agree and from stage $`3`$ on the least separating degrees are $`4,4,5,5,4,4,7,4,4,8`$; verifier V7b.

## Map of continuation rules (after v012)

| continuation rule | $`a_j`$ | $`\Theta_m`$ | normalized limit | mechanism |
|---|---|---|---|---|
| $`N_{m+1}=N_m^2`$, $`N_1=2`$ | $`2^{j-1}`$ | $`\to1`$ | $`2`$ | telescoping (v011 T78) |
| $`N_{m+1}=A_m`$ | $`1,1,2,4,\dots`$ | $`=1`$ | $`3`$ | telescoping (T83) |
| $`N_{m+1}=A_m^{c_m}`$, $`c_m=1`$ eventually | | $`\to1`$ | rational | telescoping (T83) |
| $`N_{m+1}=A_m^{c_m}`$, $`c_m\ge2`$ infinitely often | | $`\ge2`$ i.o. | transcendental | Ridout (T81, T83) |
| $`N_{m+1}=A_m^{m+3}`$ | $`1,4,25,180,\dots`$ | $`=m+3`$ | transcendental | Liouville (v011 T77), Ridout |
| $`N_{m+1}=2N_m`$ ($`b=2`$), $`N_{m+1}=bN_m`$ | $`j`$ (resp. non-dyadic) | $`2/m\to0`$ | transcendental | modular functions (T84) |
| $`N_j=j^2`$ (non-dyadic, T86) | | | $`\sinh(\pi)/\pi`$, transcendental | Nesterenko (CITED) |
| $`a_j=j^2`$ ($`\prod(1+2^{-j^2})`$) | $`j^2`$ | $`\to0`$ | not decided | AXA-O45 |
| greedy expansion of any $`x>1`$ | | | $`x`$ | v011 T78 |

| observation | information retained |
|---|---|
| one degree $`k`$ | $`s_m\bmod k`$ (v011 T80) |
| finitely many degrees | $`s_m\bmod\operatorname{lcm}`$ (T88): limit's nature not recoverable |
| all degrees | $`s_m`$, hence the schedule (T89) |
| two consecutive labelled degrees | the field operations, by encoding (T87) |

## Inherited statements restated with corrections

See CORRECTIONS.md: item 1 reinstates the Gaussian comparison with its correct source (v008 T59(c)); item 2 corrects "exponent $`k`$" to "exponent dividing $`k`$" in v011 T75(1); items 3 and 4 qualify v011 T78 and T80.

## Open problems

- **AXA-O45** — Canonical emergence. PARTLY RESOLVED: the multiplicative recurrences (T83), the consecutive family $`a_j=dj`$ and $`N_j=b^j`$ (T84) are classified. Remaining: $`a_j=j^2`$, $`a_j=dj+e`$ with $`e\ne0`$, polynomial schedules in general, and the choice of a canonical rule fixed by the architecture rather than by the investigator.
- **AXA-O46** — Intrinsic invariants separating $`\overline{\mathbb Q}`$ from $`\mathbb C`$ and detecting transcendence degree from unlabelled or single-degree data. Reduced by T87 to an encoding statement for labelled pairs; the intrinsic question is open.
- **AXA-O47** — Realization of non-dyadic schedules: EXISTENCE RESOLVED (T86); the canonical normalization is AXA-O49.
- **AXA-O48** — Axioms of limits and completeness (unchanged).
- **AXA-O49** — Canonical normalization and marking: $`P_m`$ depends on which steps are declared active; recover it from an unmarked history, or show that it cannot be recovered.
- **AXA-O50** (new) — Profiles of $`\Theta_m`$ below $`1`$: which growth profiles occur for algebraic irrational limits and for transcendental limits; in the finite data of results/greedy_theta.csv the greedy expansions of $`\sqrt2`$ and $`\varphi`$ have $`\Theta_m<0.26`$ for $`8\le m<90`$, and no statement is made.
- v010 O41 to O44 (global rings, positive characteristic, disconnected architectures) are unchanged; a proof relating to O41 was referred to by one review but was not part of the supplied material and is not registered here (CORRECTIONS.md, item 9).
