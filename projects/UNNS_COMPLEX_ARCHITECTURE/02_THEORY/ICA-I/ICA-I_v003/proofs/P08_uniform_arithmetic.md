# P08 — Uniform intrinsic arithmetic (T29–T34)

Authorship: UNNS Research Collective. Setting: the unlabelled directed graph $G_2=(D,E)$, $D=\mathbb Z[i]\setminus\{0\}$, $x\to y$ iff $y=x(N+1)^2/N$ for some admissible $N$. Notation: $S(x),P(x)$ successors and predecessors, $\pi=1+i$, $v(x)=v_\pi(x)$, $c(x)$ the number of directed 3-cycles through $x$, $n_x(y)$ the number of 3-cycles through $x$ whose second vertex is $y$, $E_3(a,b)\iff\exists t\,(a\to b\to t\to a)$.

Inputs (v002): **T23** the multiplier triples of directed 3-cycles are exactly the cyclic rotations of $(2,\pi/2,\bar\pi/2)$, $(2,\bar\pi/2,\pi/2)$ and $(4,-\tfrac12,-\tfrac12)$ (labels $\pm i$ give the same multiplier $2$, label $1$ gives $4$); **T24** their admissibility thresholds and $c(x)=3,5,8,9$ for $v=0,1,\{2,3\},\ge4$; **T25** $c(y)\ge5\iff v(y)\ge1$ and $c(y)=9\iff v(y)\ge4$.

Table of cycles through $x$ (ratio sequence, second vertex, admissible when):

| sequence | second vertex | $v\ge$ |
|---|---|---|
| $(2,\pi/2,\bar\pi/2)$, $(2,\bar\pi/2,\pi/2)$ | $2x$ (twice) | 0 |
| $(4,-\tfrac12,-\tfrac12)$ | $4x$ | 0 |
| $(\pi/2,2,\bar\pi/2)$ | $\pi x/2$ | 1 |
| $(\bar\pi/2,2,\pi/2)$ | $\bar\pi x/2$ | 1 |
| $(\pi/2,\bar\pi/2,2)$ | $\pi x/2$ | 2 |
| $(\bar\pi/2,\pi/2,2)$ | $\bar\pi x/2$ | 2 |
| $(-\tfrac12,4,-\tfrac12)$ | $-x/2$ | 2 |
| $(-\tfrac12,-\tfrac12,4)$ | $-x/2$ | 4 |

Hence the multiplicities $n_x(\cdot)$ are: $2x$:2 always; $4x$:1 always; $\pi x/2,\bar\pi x/2$: 1 at $v=1$, 2 for $v\ge2$; $-x/2$: 1 for $v\in\{2,3\}$, 2 for $v\ge4$. Valuations of the second vertices: $v(2x)=v+2$, $v(4x)=v+4$, $v(\pi x/2)=v(\bar\pi x/2)=v-1$, $v(-x/2)=v-2$.

## T29 ($4x$)
**Statement.** $y=4x\iff n_x(y)=1\wedge c(y)=9$.

*Proof.* ($\Rightarrow$) $n_x(4x)=1$ and $v(4x)=v+4\ge4$, so $c(4x)=9$. ($\Leftarrow$) The second vertices with $n_x=1$ are $4x$ (always); $\pi x/2,\bar\pi x/2$ when $v=1$, of valuation $0$, so $c=3$; $-x/2$ when $v\in\{2,3\}$, of valuation $v-2\le1$, so $c\le5<9$. Only $4x$ survives. ∎

Remark. The rule $n_x=2\wedge c=9$ used in v002 is not uniform: it selects no vertex for $v\le1$, exactly one for $2\le v\le4$, three for $v=5$ and four for $v\ge6$ (C-numbered correction K1, computed in verify X05). T29 replaces it, because multiplicity one isolates $4x$ at every valuation.

## T30 ($2x$)
**Statement.** $y=2x\iff E_3(x,y)\wedge E_3(y,4x)$ (with $4x$ the vertex of T29).

*Proof.* $E_3(a,b)$ forces $b/a\in R=\{2,4,-\tfrac12,\tfrac{1\pm i}2\}$ (T23). With $y=rx$, $r\in R$, the second condition needs $4x/y=4/r\in R$. Now $4/2=2$, $4/4=1$, $4/(-\tfrac12)=-8$, $4/\tfrac{1\pm i}2=4(1\mp i)$: only $r=2$ gives an element of $R$ ($1$ is not a multiplier, since $(N+1)^2=N$ has no solution in $\mathbb Z[i]$). Conversely $E_3(x,2x)$ always, and $E_3(2x,4x)$ because $v(2x)\ge2$ and $(2,\cdot,\cdot)$ is always admissible. ∎

## T31 (negation, negative doubling)
$-2x$ is the third vertex of the unique cycle with second vertex $4x$ (sequence $(4,-\tfrac12,-\tfrac12)$): $\{-2x\}=P(x)\cap S(4x)$. Write $\mathrm{pre}_2(t)=\{y\in P(t):t\in F_2(y)\}$ for the set with $2y=t$; it has at most one element. Then $-x$ is the unique $u$ with $2u=-2x$, i.e. $\{-x\}=\mathrm{pre}_2(-2x)$. ∎

## T32 ($(1\pm i)x$)
The cycles with second vertex $2x$ are the two sequences $(2,\pi/2,\bar\pi/2)$, $(2,\bar\pi/2,\pi/2)$, with third vertices $\pi x$ and $\bar\pi x$. So the relation $\Pi_1(x,y)\iff y\in P(x)\cap S(2x)$, which has exactly the two elements $(1\pm i)x$. ∎

## T33 ($\pm ix$)
Apply $\Pi_1$ twice: $\{\pi^2x,\pi\bar\pi x,\bar\pi\pi x,\bar\pi^2x\}=\{2ix,2x,-2ix\}$. Remove $2x$ (T30) to get $\{\pm2ix\}$ and take $\mathrm{pre}_2$: $J(x)=\{ix,-ix\}$. ∎

## T34 (valuation classes, family of formulas)
For each fixed $n$ there is a first-order formula $V_n(x)$ with $V_n(x)\iff v(x)=n$.

*Proof.* Let $D(y,x)\iff x\in F_2(y)$ (T30). Then $v(x)\ge 2m\iff\exists y\,D^m(y,x)$, because $D^m(y,x)$ says $x=2^my$ and $2=-i\pi^2$. For odd bound: $v(x)\ge2m+1\iff\exists y\,(D^m(y,x)\wedge c(y)\ge5)$ by T25, $c(y)\ge5$ being a counting formula over cycles through $y$. Set $V_n=\mathrm{GE}_n\wedge\neg\mathrm{GE}_{n+1}$. ∎

Quantifier depth of $V_n$ grows linearly in $n$; whether one formula can serve all $n$ is excluded by T40 (P10).

## Computed evidence
All formulas read $G_2$ through the successor and predecessor lookups only (`src/relational.py`; independent re-implementation in `src/verify.py` X03). Exact agreement with the arithmetic on all 3,148 nonzero Gaussian integers of norm at most 1000 (420 orbit representatives, $D_4$-invariance checked unreduced to norm 120), and on $\pi^na$ for $n\le14$, five cores (X04, `outputs/valuation_stress.csv`).
