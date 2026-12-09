# P06 — Directed 3-cycles and the first reconstruction results

UNNS Research Collective · ICA-I v002 · architecture D, $k=2$. $\pi=1+i$, $\bar\pi=1-i$, $v(x)=v_\pi(x)$. The multiplier of the label $N$ is $\rho_N=(N+1)^2/N$.

## T23. Classification of directed 3-cycles

*The directed 3-cycles $x\to y\to z\to x$ of the graph are exactly the following. The ratios $y/x,\ z/y,\ x/z$ form one of the cyclic sequences*

$$(2,\ \tfrac{\pi}{2},\ \tfrac{\bar\pi}{2}),\quad (2,\ \tfrac{\bar\pi}{2},\ \tfrac{\pi}{2}),\quad (4,\ -\tfrac12,\ -\tfrac12),$$

*in any cyclic rotation, i.e. nine ordered sequences. The vertex sets are $\{x,2x,\pi x\}$, $\{x,2x,\bar\pi x\}$ and $\{x,4x,-2x\}$.*

Proof. A 3-cycle with labels $N_1,N_2,N_3$ gives $\rho_{N_1}\rho_{N_2}\rho_{N_3}=1$. Put $A_i=N_i+1$, so $\rho=A^2/(A-1)$ and the condition is $\prod A_i^2=\prod(A_i-1)$.

*Bounds.* $\lvert\rho\rvert\ge\tfrac12$ for every $A\ne0,1$ (equality only at $A=-1$): $\lvert A\rvert^2/\lvert A-1\rvert\ge\lvert A\rvert^2/(\lvert A\rvert+1)$, which is at least $\tfrac12$ for $\lvert A\rvert\ge1$; for $\lvert A\rvert<1$ we have $A=0$, excluded. Since the product of three moduli is $1$, each $\lvert\rho_i\rvert\le4$, hence $\lvert A_i\rvert^2\le4(\lvert A_i\rvert+1)$ and $\lvert A_i\rvert\le4.83$, i.e. $N(A_i)\le23$.

*Finite search.* All triples $A_1,A_2,A_3$ with $N(A_i)\le40$ were enumerated in exact arithmetic (check W01, no assumption on which label is small). The solutions are the label multisets $\{-2,-2,1\}$, $\{-1-i,-1+i,i\}$, $\{-1-i,-1+i,-i\}$, whose multipliers are $-\tfrac12,-\tfrac12,4$ and $\tfrac{\bar\pi}2,\tfrac\pi2,2$. Their orderings give the nine sequences. A cycle is determined by $x$ and its ratio sequence. ∎

## T24. The number of 3-cycles through a state

Let $c(x)$ be the number of pairs $(y,z)$ with $x\to y\to z\to x$.

$$c(x)=\begin{cases}3 & v(x)=0\\ 5 & v(x)=1\\ 8 & v(x)\in\{2,3\}\\ 9 & v(x)\ge4.\end{cases}$$

Proof. By T23, a cycle through $x$ is a ratio sequence admissible at $x$. The ratio $2$ (labels $\pm i$) and $4$ (label $1$) are always admissible. The ratios $\pi/2,\bar\pi/2$ (labels $-1\pm i$) need $\pi$ to divide the current state, and the ratio $-\tfrac12$ (label $-2$) needs $2$ to divide it. Tracking $v$ along each sequence ($v$ changes by $+2,+4,-1,-1,-2$ for the ratios $2,4,\pi/2,\bar\pi/2,-\tfrac12$):

| sequence from $x$ | admissible when |
|---|---|
| $(2,\pi/2,\bar\pi/2)$, $(2,\bar\pi/2,\pi/2)$ | always |
| $(\pi/2,2,\bar\pi/2)$, $(\bar\pi/2,2,\pi/2)$ | $v\ge1$ |
| $(\pi/2,\bar\pi/2,2)$, $(\bar\pi/2,\pi/2,2)$ | $v\ge2$ |
| $(4,-\tfrac12,-\tfrac12)$ | always |
| $(-\tfrac12,4,-\tfrac12)$ | $v\ge2$ |
| $(-\tfrac12,-\tfrac12,4)$ | $v\ge4$ |

Counting gives $3,5,8,9$. The sequences are distinct, hence so are the pairs $(y,z)$. ∎

## T25. Divisibility by 2 is first-order definable

*In the unlabelled graph, the following are first-order definable without parameters, by the sentences "$x$ lies on at least $m$ directed 3-cycles":*

- *$\pi\mid x$ $\iff$ $c(x)\ge5$;*
- *$2\mid x$ $\iff$ $c(x)\ge8$;*
- *$4\mid x$ $\iff$ $c(x)=9$.*

*Also definable: $v(x)=0$, $v(x)=1$, $v(x)\in\{2,3\}$, $v(x)\ge4$.*

Proof. $\pi\mid x$ iff $v\ge1$, $2\mid x$ iff $v\ge2$ (as $2=-i\pi^2$), $4\mid x$ iff $v\ge4$. Apply T24. ∎

This settles OP5: the degree invariant $d^-\equiv2\pmod4$ was not first-order, and the cycle count is.

*Remark (limits).* $c$ is constant for $v\ge4$, so 3-cycles do not separate the valuations $4,5,6,\dots$.

## T26. Recovering $2x$, $4x$, $-2x$ and $\{\pi x,\bar\pi x\}$

For $y\in S(x)$ let $n_x(y)$ be the number of 3-cycles through $x$ whose second vertex is $y$.

1. *If $v(x)\in\{0,1\}$, then $2x$ is the unique $y$ with $n_x(y)=2$.*
2. *If $v(x)\in\{2,3\}$, then $2x$ is the unique $y$ with $n_x(y)=2$ and $c(y)=9$.*
3. *If $v(x)=0$, then $4x$ and $-2x$ are the second and third vertices of the unique cycle whose second vertex is not $2x$, and $\{\pi x,\bar\pi x\}$ is the set of third vertices of the two cycles with second vertex $2x$.*

Proof. Second vertices of the cycles through $x$, by T24's table: $2x$ twice (sequences $(2,\cdot,\cdot)$), $4x$ once, $\pi x/2$ and $\bar\pi x/2$ once each when $v\ge1$ (sequences $(\pi/2,2,\cdot)$ etc.), and when $v\ge2$ each of $\pi x/2,\bar\pi x/2$ a second time, and $-x/2$ once. So for $v\le1$ only $2x$ is repeated. For $v\in\{2,3\}$ the repeated second vertices are $2x,\ \pi x/2,\ \bar\pi x/2$ with valuations $v+2,\ v-1,\ v-1$, and $c=9$ iff valuation $\ge4$: $v+2\ge4$ holds, $v-1\le2$ does not. For (3) read the three cycles of T24. ∎

Hence the maps $x\mapsto2x$ on $\{v\le3\}$ and $x\mapsto4x,\ -2x,\ \{\pi x,\bar\pi x\}$ on $\{v=0\}$ are definable by uniform first-order formulas.

*For $v\ge4$ the same rule gives four candidates $2x,\ \pi x/2,\ \bar\pi x/2,\ -x/2$; the valuation cap prevents their separation by 3-cycles.*

## Computed evidence on what 3-cycles and simple counts do not give

Among edges $a\to b$ of the graph, with the counting invariants $\lvert S(a)\cap S(b)\rvert$, $\lvert P(a)\cap P(b)\rvert$, $\lvert S(a)\cap P(b)\rvert$, $\lvert P(a)\cap S(b)\rvert$, edges of ratio $2$ are not separated from the others (norm of $a$ up to $500$; `outputs/edge_invariants.csv`). Edges lying on exactly two cycles include both ratio-$2$ edges and ratio-$\pi/2$ edges from even states. The uniform definability of $x\mapsto2x$ on all of the domain therefore remains open (OP9).
