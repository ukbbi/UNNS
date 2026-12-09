# P15 — Deterministic logical recovery (T55)

UNNS Research Collective. FO+DTC: first-order logic with deterministic transitive closure of a partial function on tuples. Notation of v003: $H(x,y)\iff x=2y$ (T30), a partial function $x\mapsto y$; $v=v_\pi$; $c(\cdot)$ the number of directed 3-cycles; $T$ the triangular edges; $A(x,y)$ the associate relation (T35).

## T55 — same dyadic component in FO+DTC
**Statement.** $\mathrm{Comp}(x,y)$ (same strongly connected component of $G_\triangle$) is definable in FO+DTC without parameters.

*Conventions.* $[\mathrm{dtc}\,H]$ is the reflexive deterministic closure (needed when $m=0$): the path is followed only through nodes of out-degree exactly one. $H(x,y)$ is first-order definable without parameters as the formula for $2y=x$ (T30).

*Construction.* (1) *Terminal state.* $\mathrm{Term}(x,b)\iff[\mathrm{dtc}\,H](x,b)\wedge\neg\exists z\,H(b,z)$. $H$ is a partial function and halving lowers $v$ by 2 ($2=-i\pi^2$), so the descent from $x$ stops at the unique $b=x/2^m$, $m=\lfloor v(x)/2\rfloor$, with $v(b)\in\{0,1\}$.
(2) *Odd cores of $b$.* $\mathrm{Core}(b,c)\iff(c(b)=3\wedge c=b)\vee(c(b)=5\wedge T(b,c)\wedge c(c)=3)$, using T25 ($c=3$ iff $v=0$, $c=5$ iff $v=1$) and the first-order relation $T=E_3$. If $v(b)=0$, $b$ is its own odd core up to units. If $v(b)=1$, the two triangular successors of $b$ with $v=0$ are $b\pi/2$ and $b\bar\pi/2$ (the edges $\pi/2,\bar\pi/2$ of the coordinate law, both with target level 0); they are associates and have the core of $x$.
(3) $\mathrm{Comp}(x,y)\iff\exists b\,b'\,c\,c'\bigl(\mathrm{Term}(x,b)\wedge\mathrm{Term}(y,b')\wedge\mathrm{Core}(b,c)\wedge\mathrm{Core}(b',c')\wedge A(c,c')\bigr)$.

*Proof.* The terminal state of $x=i^k\pi^na$ is $i^{k'}\pi^{n-2m}a$ ($k'$ a unit exponent), so every $c\in\mathrm{Core}(b,\cdot)$ is an associate of the normalised odd core $a$ of $x$ (it has $v=0$ and lies in $C_a$). $A(c,c')$ holds for some choice iff the cores of $x$ and $y$ are associates, iff $x,y$ lie in the same component by T36. All the relations in (1)–(3) are first-order or a single DTC of a partial function (arity 1). ∎

T43 (v003) gave the same relation in FO+TC; T55 shows the deterministic closure suffices. E01 shows plain first-order logic does not.

Computed (X10, 260 states, 1,500 random pairs): the halving descent takes $\lfloor v(x)/2\rfloor$ steps and ends at valuation $\le1$; the extracted odd cores are exactly units times the normalised core of $x$; the relational associate test agrees with core equality on all sampled pairs.

*Example.* $24+24i$ has valuation 7 and descends through $12+12i$, $6+6i$ to $3+3i$ (valuation 1), whose valuation-0 successors on 3-cycles are associates of $3$.

## Open: oriented quarter-turns in FO+DTC (exploratory, no claim)
The halving map lifts to the orientation pairs: $(x,y)\mapsto(x/2,y/2)$ is deterministic and preserves orientation, since $y=\varepsilon ix\Rightarrow y/2=\varepsilon i(x/2)$. So orientation reduces to terminal pairs $(b,\varepsilon ib)$ with $v(b)\le1$. What remains is to compare the orientation of terminal pairs having different cores; the nesting steps relating different cores (non-triangular edges) are not deterministic ($L$ has out-degree $\lvert S(x)\rvert$, X06). Whether a deterministic route exists is not decided here. Recorded as OP19.
