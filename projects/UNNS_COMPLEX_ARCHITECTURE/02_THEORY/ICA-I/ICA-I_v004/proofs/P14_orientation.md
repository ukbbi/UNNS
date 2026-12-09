# P14 — Orientation (T51, T52, T53, T54)

UNNS Research Collective. $r_N=(N+1)^2/N=N+2+1/N$ is the multiplier of the label $N\in\mathbb Z[i]\setminus\{0,-1\}$; an edge $x\to y$ means $y=r_Nx$ with $N\mid x$ (k = 2). Inputs: unit multiplication is an automorphism of $G_2$ ($x\to u\Rightarrow ix\to iu$, since $N\mid x\iff N\mid ix$ and the multiplier is unchanged); T07 (every state reaches every state); T17 ($\mathrm{Aut}(G_2)\cong D_4$); T33 ($J(x,y)\iff y\in\{ix,-ix\}$, graph-only).

## T51 — no multiplier has its negative among the multipliers
**Statement.** For all labels $N,M\in\mathbb Z[i]\setminus\{0,-1\}$, $r_N+r_M\ne0$. Consequently, for every state $x$: $E(x,y)\Rightarrow\neg E(x,-y)$.

*Proof.* Suppose $r_N+r_M=0$. Then
$$N+M+4+\frac{N+M}{NM}=0 .$$
The first three terms are Gaussian integers, so $NM\mid N+M$. Then $N\mid NM\mid N+M$ gives $N\mid M$, and symmetrically $M\mid N$, so $M=uN$ with $u\in\{1,-1,i,-i\}$.
- $u=1$: $2r_N=0$, so $r_N=0$ and $N=-1$, excluded.
- $u=-1$: $r_N+r_{-N}=(N+2+\tfrac1N)+(-N+2-\tfrac1N)=4\ne0$.
- $u=\pm i$: $\dfrac{N+M}{NM}=\dfrac{1+u}{uN}$ must be a Gaussian integer, so $N\mid\dfrac{1+u}{u}$, which is $1-i$ for $u=i$ and $1+i$ for $u=-i$. Hence $N$ is a unit or an associate of $1+i$ (norm 1 or 2); excluding $N=-1$, the labels are $1,\pm i,\pm1\pm i$. Their multipliers are
$$r_1=4,\quad r_{\pm i}=2,\quad r_{1\pm i}=\tfrac{7\pm i}2,\quad r_{-1+i}=\tfrac{1+i}2,\quad r_{-1-i}=\tfrac{1-i}2,$$
all with positive real part; so $\operatorname{Re}(r_N+r_M)>0$ and no pair sums to zero.
For the consequence: $y=r_Nx$ and $-y=r_Mx$ with $x\ne0$ would give $r_N+r_M=0$. ∎

Exact computation: no pair among the 623 labels with $\lvert\mathrm{re}\rvert,\lvert\mathrm{im}\rvert\le12$ (388,129 ordered pairs) has $r_N+r_M=0$ (verify X05).

## T52 — the two-sheeted orientation architecture
Let $O=\{(x,y):J(x,y)\}$, so $O=O_+\sqcup O_-$ with $O_\pm=\{(x,\pm ix):x\in D\}$ (the sets are disjoint since $ix\ne-ix$). Define
$$L((x,y),(u,v))\iff J(x,y)\wedge J(u,v)\wedge E(x,u)\wedge E(y,v).$$

**Statement.** (a) Every edge $x\to u$ lifts to exactly one $L$-edge out of each $(x,\varepsilon ix)$, namely to $(u,\varepsilon iu)$. (b) There is no $L$-edge between $O_+$ and $O_-$. (c) The projection $(x,\varepsilon ix)\mapsto x$ is an isomorphism from $(O_\varepsilon,L)$ onto $G_2$; both orientation components are strongly connected. (d) $\mathrm{Aut}(O,L)\cong(D_4\times D_4)\rtimes C_2$, of order 128.

*Proof.* Let $y=\varepsilon ix$ and let $x\to u$.
(a) Multiplication by the unit $\varepsilon i$ is an automorphism of $G_2$, so $y=\varepsilon ix\to\varepsilon iu=:v$, and $J(u,v)$ holds. So $((x,y),(u,v))\in L$.
(b) Suppose $((x,y),(u,v))\in L$ with $v=-\varepsilon iu$ (the other value permitted by $J(u,v)$). Since $y\to v$ and $\varepsilon i$ is a unit automorphism, $x\to-u$ (apply the inverse unit). Together with $x\to u$ this contradicts T51. Hence $v=\varepsilon iu$ for every $L$-edge, and orientation is preserved.
(c) By (a) and (b) the $L$-edges from $(x,\varepsilon ix)$ are exactly the lifts of the edges $x\to u$. So the projection is a graph isomorphism $(O_\varepsilon,L)\cong G_2$; strong connectivity is T07.
(d) $(O,L)$ is the disjoint union of two isomorphic weakly connected components, each with automorphism group $\mathrm{Aut}(G_2)\cong D_4$ (T17). The automorphism group of two copies of a connected graph $H$ is $\mathrm{Aut}(H)\wr C_2$, of order $8\cdot8\cdot2=128$. ∎

No orientation is selected externally: both exist, neither is preferred by the unlabelled graph (conjugation exchanges them), and no local transition connects them.

Computed support (verify X06, X07): over all states of norm $\le300$ and both orientations, the lifts are exactly the successors and keep the orientation (34,032 lifted edges); the set of pairs reachable from $(1,i)$ inside norm $\le10^5$ has 23,636 elements, all with $y=ix$, and contains all 128 states of norm $\le40$; lifting the G2-history of each such state from $1$ ends at $(x,ix)$.

## T53 — oriented quarter-turns through FO+TC
Let $\mathrm{Ori}(x,y,u,v)\iff J(x,y)\wedge J(u,v)\wedge[\mathrm{tc}^*L]((x,y),(u,v))$ with $\mathrm{tc}^*$ the reflexive-transitive closure on pairs (arity 4).

**Statement.** (a) $\mathrm{Ori}$ is parameter-free FO+TC-definable and holds exactly when the two pairs lie in the same orientation component. (b) With the parameters $1,i$: $y=ix\iff\mathrm{Ori}(1,i,x,y)$, i.e. $J_+(x,y)\iff[\mathrm{tc}^*L]((1,i),(x,y))$. (c) $\mathrm{Ori}$ is not first-order definable with any finite parameter tuple.

*Proof.* (a), (b): by T52, $\mathrm{tc}^*L$ from $(x,y)$ stays in the component of $(x,y)$ and, by strong connectivity of the component, reaches every pair of it. With $(1,i)\in O_+$ the component is $O_+=\{(x,ix)\}$. (c): a formula for $\mathrm{Ori}$ with parameters $\bar a$ gives $J_+(x,y)\iff\mathrm{Ori}(1,i,x,y)$ with parameters $\bar a$ and the further constants $1,i$, contradicting T48. ∎

Computed (X08): on the 128 states of norm $\le40$, $(x,y)\in\mathrm{tc}^*L$ from $(1,i)$ for $y=ix$ and not for $y=-ix$.

The named pair selects one of the two existing components; it does not create the architecture.

## T54 — oriented $(1\pm i)x$
From T32, $\Pi_1(x,\cdot)=\{(1+i)x,(1-i)x\}$ (graph-only). Since $i(1-i)=1+i$ and $i(1+i)=-1+i=-(1-i)\notin\Pi_1(x,\cdot)$ (as $x\ne0$),
$$P_+(x,y)\iff\Pi_1(x,y)\wedge\exists t\,\bigl(\Pi_1(x,t)\wedge J_+(t,y)\bigr)\iff y=(1+i)x,$$
with $J_+$ from T53 (parameters $1,i$). The other element of $\Pi_1(x,\cdot)$ is $(1-i)x$. Hence $x\mapsto(1\pm i)x$ are FO+TC-definable with parameters $1,i$ (verify X09: all 68 states of norm $\le20$). Without parameters neither is definable in any logic invariant under automorphisms: conjugation maps $\{(x,(1+i)x)\}$ to $\{(\bar x,(1-i)\bar x)\}$, a different relation. Nor is either first-order definable with finitely many parameters: conjugation fixes a positive integer $x$ and exchanges $(1+i)x$ with $(1-i)x$, so the blocks $(x,(1+i)x)$ and $(x,(1-i)x)$ have isomorphic pointed neighbourhoods, and T49a (P13) gives the contradiction of T48 verbatim. ∎

**Review adaptations (recorded).** T50 and T52(d) depend on the computer-assisted T17; T49(a),(d),(e) are written out; the finite-parameter case of T54 requires the T48 distance conditions on $(1+i)x$, $(1-i)x$, $x$.
