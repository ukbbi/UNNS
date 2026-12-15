# AXA-I v001 — Theorem and evidence register

**Minimal relational foundations: structural degree growth and arithmetic succession**

Authorship: UNNS Research Collective.

## Setting

The primitive object is a directed graph $`\mathcal G=(V,E)`$ in the relational language $`\mathcal L_0=\{=,E\}`$. The language has no numerical constants, no arithmetic operations, no numerical order and no successor symbol. For $`x\in V`$ the **outgoing degree** is $`D(x)=\deg^{+}(x)`$, the number of admissible elementary continuations of $`x`$.

The concrete architectures used are the nesting graphs $`\mathcal G_k`$ $`(k\ge 2)`$ on the positive integers:

```math
x \;\xrightarrow{\,N\,}\; x\,\frac{(N+1)^{k}}{N^{k-1}},\qquad N\ge 1,\; N^{k-1}\mid x .
```

For $`k=2`$ this is the quadratic nesting $`x\mapsto x(N+1)^2/N`$ with admissible labels $`N\mid x`$. The label-$`1`$ continuation is $`s_k(x)=2^{k}x`$; $`s=s_2`$ is $`x\mapsto 4x`$. The carrier is $`\mathcal I=\{4^n:n\ge 0\}`$. $`\tau(x)`$ is the number of positive divisors, $`v_p(x)`$ the exponent of the prime $`p`$ in $`x`$, and $`F(x)`$ the number of backward histories of $`x`$ (the empty history included), with the convention of the Binary Architecture releases.

Inherited without re-audit (see SOURCE_PROVENANCE.md): the intrinsic recoverability of $`s(x)=4x`$ in $`\mathcal G_2`$ and the failure of parameter-free first-order identification of individual states for $`k\ge 3`$ (Intrinsic Architecture); the existence of the history growth rate $`\lambda`$ with $`2.11\le\lambda<2.9221`$ (Binary Architecture).

Numbering: AXA-T (theorems), AXA-C (counterexamples), AXA-K (controls), AXA-O (open).

---

## AXA-T01 — Generated successor carrier

**Statement.** Let $`s:V\to V`$ and $`o\in V`$, and let $`O=\{s^{n}(o):n\ge 0\}`$. The following are equivalent.

1. The map $`n\mapsto s^{n}(o)`$ is injective.
2. $`(O,s|_O,o)`$ is isomorphic to $`(\mathbb N,S,0)`$ with $`S(n)=n+1`$.
3. On $`O`$: $`s`$ is injective, $`o\notin s(O)`$, and every subset of $`O`$ that contains $`o`$ and is closed under $`s`$ equals $`O`$.

**Proof.** (1)⇒(2): $`n\mapsto s^{n}(o)`$ is a bijection $`\mathbb N\to O`$ commuting with $`S`$ and $`s`$. (2)⇒(3): these are the properties of $`(\mathbb N,S,0)`$, transported by the isomorphism. (3)⇒(1): if $`s^{i}(o)=s^{j}(o)`$ with $`i<j`$, injectivity of $`s`$ on $`O`$ applied $`i`$ times gives $`o=s^{j-i}(o)`$, so $`o\in s(O)`$, a contradiction. $`\square`$

Status: classical baseline. Induction in (3) is induction on the generated carrier, which is automatic; the content of the theorem is that the other two properties are equivalent to non-recurrence.

## AXA-T02 — Structural degree-growth criterion for non-recurrence

**Statement.** Let $`\mathcal G`$ be a directed graph with finite outgoing degrees, $`o\in V`$ and $`s:V\to V`$ with $`s(x)`$ an out-neighbour of $`x`$ whenever $`D(x)\ge 1`$. If $`D(s(x))>D(x)`$ for every $`x`$ of the orbit $`\{s^{n}(o)\}`$, then $`n\mapsto s^{n}(o)`$ is injective, and by AXA-T01 the orbit is a copy of $`(\mathbb N,S,0)`$.

**Proof.** The sequence $`D(s^{n}(o))`$ is strictly increasing. If $`s^{i}(o)=s^{j}(o)`$ with $`i<j`$ then $`D(s^{i}(o))<D(s^{j}(o))`$, but equal states have equal outgoing degrees. $`\square`$

**Scope.** The condition is sufficient, not necessary (AXA-K02). The hypothesis uses the integer-valued function $`D`$; in $`\mathcal L_0`$ alone, comparison of two degrees is not automatically a first-order formula (AXA-O01). Evidence: verifier V7 (random finite digraphs, strictly growing orbit prefixes are injective).

## AXA-T03 — Exact degree-growth law for quadratic nesting

**Statement.** In $`\mathcal G_2`$: (a) $`D(x)=\tau(x)`$; (b) with $`x=2^{a}m`$, $`m`$ odd, $`D(x)=(a+1)\tau(m)`$ and

```math
D(s(x)) = (a+3)\,\tau(m),\qquad D(s(x))-D(x)=2\,\tau(m)>0 .
```

**Proof.** (a) The value $`x(N+1)^2/N`$ is an integer exactly when $`N\mid x(N+1)^2`$; since $`\gcd(N,N+1)=1`$ this holds exactly when $`N\mid x`$. Distinct labels give distinct elementary continuations, so $`D(x)=\tau(x)`$. (b) $`\tau`$ is multiplicative and $`\tau(2^{a})=a+1`$; $`s(x)=2^{a+2}m`$. $`\square`$

Evidence: $`D=\tau`$ by direct divisor enumeration for $`x\le 3000`$ (V1); the growth law for $`x\le 2\cdot 10^{5}`$ (generator) and $`x\le 2\cdot 10^{4}`$ (V2), no mismatch.

## AXA-T04 — Connectivity representation of arithmetic identity

**Statement.** On the carrier $`\mathcal I`$: $`D(4^{n})=2n+1`$; the arithmetic identity of a carrier state is recovered by

```math
n=\frac{D(4^{n})-1}{2},
```

and the Peano successor $`S`$ on $`\mathcal I`$ (that is, $`4^{n}\mapsto 4^{n+1}`$) satisfies $`D(S(x))=D(x)+2`$.

**Proof.** $`4^{n}=2^{2n}`$, so $`D=\tau(2^{2n})=2n+1`$ by AXA-T03. The other two statements are rearrangements. $`\square`$

Table (computed, results/carrier_populations.csv):

| $`n`$ | state $`4^{n}`$ | $`D(4^{n})`$ | $`F(4^{n})`$ |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 4 | 3 | 2 |
| 2 | 16 | 5 | 4 |
| 3 | 64 | 7 | 8 |
| 4 | 256 | 9 | 17 |
| 6 | 4096 | 13 | 91 |
| 8 | 65536 | 17 | 615 |
| 16 | $`4^{16}`$ | 33 | 7408188 |
| 32 | $`4^{32}`$ | 65 | 38727045009255886 |

Recomputed by two independent implementations (odd-core recursion and direct predecessor recursion), agreeing for $`4^{n}`$ with $`n\le 11`$ (V6) and for $`2^{k}`$ with $`k\le 16`$ (generator). Each carrier state carries five distinct coordinates: arithmetic identity, outgoing degree, history population, generative information $`\log_2F`$, and position on the label-$`1`$ trajectory.

## AXA-C01 — Failure of degree-based successor selection

**Statement.** $`D(y)=D(x)+2\;\not\Rightarrow\;y=s(x)`$ for elementary continuations $`y`$ of $`x`$ in $`\mathcal G_2`$.

**Proof (exact).** $`x=64`$ has $`D(64)=7`$ and $`s(64)=256`$ with $`D(256)=9`$. The label $`N=16`$ is admissible ($`16\mid 64`$) and

```math
64\cdot\frac{17^{2}}{16}=1156=2^{2}\cdot 17^{2},\qquad D(1156)=3\cdot 3=9 .
```

So $`1156\ne 256`$ has the same degree. A second one is $`64\cdot 65^{2}/64=4225=5^{2}\cdot 13^{2}`$, again of degree $`9`$. $`\square`$

**Census** (results/degree_ties.csv, direct computation for $`n\le 8`$): the carrier states $`4^{n}`$ with a non-distinguished continuation of degree $`D+2`$ are $`n=3`$ (two continuations: 1156 and 4225) and $`n=6`$ (one: $`4096\cdot 257^{2}/256=1056784`$); none for the other $`n\le 8`$. The obstruction is therefore genuine but sporadic on this carrier.

**Consequence.** Connectivity determines the arithmetic identity of a state of the recovered carrier, but does not select that carrier.

## AXA-T05 — Degree growth throughout generalized nesting

**Statement.** In $`\mathcal G_k`$, $`k\ge 2`$: $`D_k(x)=\prod_{p}\bigl(1+\lfloor v_p(x)/(k-1)\rfloor\bigr)`$. For $`x=2^{a}m`$, $`m`$ odd, and $`C_k(m)=\prod_{p\mid m}\bigl(1+\lfloor v_p(m)/(k-1)\rfloor\bigr)`$,

```math
D_k(s_k(x))-D_k(x)=C_k(m)\left(\left\lfloor\frac{a+k}{k-1}\right\rfloor-\left\lfloor\frac{a}{k-1}\right\rfloor\right)\ \ge\ 1 .
```

The bracket equals $`2`$ for $`k=2`$ and, for $`k\ge 3`$, equals $`2`$ exactly when $`a\equiv k-2 \pmod{k-1}`$ and $`1`$ otherwise.

**Proof.** The label $`N`$ is admissible iff $`N^{k-1}\mid x`$, i.e. $`(k-1)\,v_p(N)\le v_p(x)`$ for all $`p`$, giving the product. The map $`s_k`$ changes only the exponent of $`2`$, from $`a`$ to $`a+k`$. Since $`\frac{a+k}{k-1}=\frac{a}{k-1}+1+\frac1{k-1}`$, the floor difference is $`1`$ or $`2`$ as stated. $`\square`$

Evidence: formula against the direct count of labels and the growth law, $`k=2,\dots,6`$, $`x\le 3000`$ resp. $`6000`$, no mismatch (generator); strict growth $`k=2..6`$, $`x\le 4000`$ (V5).

## AXA-T06 — Separation of structural growth and intrinsic origin accessibility

**Statement.** For every $`k\ge 2`$ the label-$`1`$ orbit of any state has strictly growing outgoing degree (AXA-T05) and is therefore non-repeating and a copy of $`(\mathbb N,S,0)`$ (AXA-T02). The origin is distinguished by unary outgoing degree for $`k=2`$ only:

- $`k=2`$: $`D(x)=1`$ iff $`\tau(x)=1`$ iff $`x=1`$.
- $`k\ge 3`$: $`D_k(x)=1`$ iff $`x`$ is $`(k-1)`$-th-power-free, an infinite set of natural density $`1/\zeta(k-1)`$ for $`k\ge 3`$.

Counts for $`x\le 20000`$ (results/unary_outdegree_states.csv): $`k=2`$: 1; $`k=3`$: 12160 (density 0.608, against $`1/\zeta(2)=0.6079`$); $`k=4`$: 16639; $`k=5`$: 18480; $`k=6`$: 19288.

**Combined with inherited results.** The failure of parameter-free first-order identification of individual origins for $`k\ge 3`$ is inherited from Intrinsic Architecture (IAS-I v003, T6) and not re-audited here. The separation is: the mechanism supporting arithmetic succession (strict degree growth) persists for $`k\ge 3`$, while intrinsic accessibility of an arithmetic origin does not. For $`k\ge 3`$ the transformation $`s_k`$ is specified in the numerical realization; its intrinsic definability is open (AXA-O02).

## AXA-T07 — Connectivity–ancestry information correspondence

**Statement.** Let $`\lambda=\lim_{k\to\infty}H(2^{k})^{1/k}`$ be the history growth rate of the Binary Architecture ($`H=F-1`$; existence inherited, $`2.11\le\lambda<2.9221`$). Then

```math
\lim_{n\to\infty}\frac{\log_2F(4^{n})}{D(4^{n})-1}=\log_2\lambda .
```

**Proof.** $`D(4^{n})-1=2n`$ and $`F(4^{n})=F(2^{2n})=\lambda^{2n+o(n)}`$. $`\square`$

Along the carrier the three coordinates are $`n`$ (arithmetic), $`2n+1`$ (connectivity) and $`2n\log_2\lambda+o(n)`$ (generative information).

**Data.** The ratio $`\log_2F(4^{n})/(D-1)`$ is $`0.5`$ for $`n\le 3`$ and increases monotonically to $`0.861`$ at $`n=32`$ (results/carrier_populations.csv), below the limit $`\log_2\lambda\ge\log_2 2.11\approx 1.077`$. The stepwise increments $`\log_2F(4^{n})-\log_2F(4^{n-1})`$ are $`1`$ for $`n\le 3`$ and rise from $`1.087`$ at $`n=4`$ to $`2.114`$ at $`n=32`$ (results/information_increments.csv); they are not constant. The theorem concerns the **average** increment per successor step; convergence of the individual increments is open (AXA-O06).

---

## Controls

| ID | Architecture | Statement | Proof |
|---|---|---|---|
| AXA-K01 | Directed cycle $`C_m`$ | Every vertex has outgoing degree 1, the orbit of any $`o`$ is periodic, so AXA-T01(1) and the hypothesis of AXA-T02 both fail: non-return to the origin fails. | $`s^{m}(o)=o`$. |
| AXA-K02 | Infinite directed ray | The orbit is injective and is a copy of $`(\mathbb N,S,0)`$ although $`D\equiv 1`$ is constant: degree growth is sufficient, not necessary. | $`s^{n}(o)`$ are distinct vertices. |
| AXA-K03 | Free rooted tree, $`s`$ chosen as first child | The orbit is injective; degree growth is not forced, and the successor is not intrinsic when siblings are indistinguishable. | Distinct depths. |

Planned in later releases: Gaussian UNNS, 2-adic completion, symmetric layered graphs, common refinement and non-refinement systems, degree-matched adversarial graphs (AXA-O03, AXA-O04).

---

## Open problems

| ID | Problem |
|---|---|
| AXA-O01 | Minimal relational conditions for intrinsic successor selection. In $`\mathcal L_0=\{=,E\}`$ determine when comparison of outgoing degrees, and the distinguished continuation $`s`$, are first-order definable; AXA-C01 shows degree comparison alone cannot select $`s`$. |
| AXA-O02 | Arithmetic interpretations in higher-degree nesting ($`k\ge 3`$): intrinsic definability of $`s_k`$ and of an arithmetic origin. |
| AXA-O03 | Relative independence of the structural assumptions (which of: finite outgoing degree, intrinsic $`s`$, degree growth, distinguished origin can be dropped). |
| AXA-O04 | Non-arithmetic primitive formulation of nesting. |
| AXA-O05 | Recovery of several axiomatic systems from shared structural principles. |
| AXA-O06 | Convergence of the stepwise generative-information increment $`\log_2F(4^{n})-\log_2F(4^{n-1})`$ along the carrier (AXA-T07 gives only the average). |
