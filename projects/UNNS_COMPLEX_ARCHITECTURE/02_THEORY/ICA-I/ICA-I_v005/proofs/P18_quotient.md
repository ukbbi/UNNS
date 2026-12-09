# P18 — The odd-core quotient (T58, T59, T63)

UNNS Research Collective. Notation of P17. $Q=G_2/{\sim_\triangle}$ has vertex set the odd cores $[a]$ (associate classes of odd Gaussian integers) and $[a]\to[b]$ iff some $x\in C_a$, $y\in C_b$ satisfy $E(x,y)$. By T57 the quotient edges with $a\ne b$ are exactly the images of non-triangular edges; every vertex carries a loop (triangular edges).

## T58 — the quotient transition law
**Statement.** If $x$ has odd core $a$ and $x\to y$ has label $N=u\pi^kd$, $N+1=w\pi^\ell c$ (odd $d,c$), then $d\mid a$, $k\le v_\pi(x)$, and $y$ has odd core $[\,a\,c^2/d\,]$. The parameters satisfy $w\pi^\ell c-u\pi^kd=1$, $\min(k,\ell)=0$ (indeed exactly one is positive, P17 Lemma 2), $\gcd(c,d)=1$. Conversely every such parameter set with $d\mid a$ defines an edge from $x=\pi^ka$ into $C_{[ac^2/d]}$. $Q$ is strongly connected, with infinite out- and in-degree at every vertex, and is a relational interpretation in FO+DTC.

*Proof.* $N\mid x$ iff $\pi^kd\mid x$ iff $k\le v_\pi(x)$ and $d\mid a$ (divisibility is unchanged by units and the odd and $\pi$-parts are coprime). Lemma 1 at odd primes gives the new core. The converse: $x=\pi^ka$ is divisible by $N=u\pi^kd$. Strong connectivity: T07 projects. Infinite out-degree: $N=\pi^k$ ($k\ge3$, avoiding the triangular labels) has $d=1$, $c=$ odd part of $\pi^k+1$, whose norms grow, so $[a]\to[ac^2]$ gives infinitely many targets; in-degree likewise ($N=$ odd part with $c=1$: $N=w\pi^\ell-1$, $[b]\leftarrow[bN]$). Interpretation: $\mathrm{Comp}$ is FO+DTC-definable (T55), so the equivalence classes are definable, and $R([x],[y])\iff\exists x'y'(\mathrm{Comp}(x,x')\wedge\mathrm{Comp}(y,y')\wedge E(x',y'))$. ∎

## T59 — finite certificate for quotient adjacency
**Statement.** For odd $a,b$ write $b/a=P/Q$ in lowest terms. Then $[a]\to[b]$ holds iff
(i) $P$ is a unit times a square, $P\sim c^2$, and
(ii) one of the at most eight labels $N\in\{u\,Q:u\text{ unit}\}\cup\{wc-1:w\text{ unit}\}$ (omitting $0,-1$) satisfies $d(N)\mid a$ and $[a\,c(N)^2/d(N)]=[b]$, where $d(N),c(N)$ are the odd parts of $N,N+1$.
$P,Q$ are computed by one Gaussian gcd; no search over labels is needed (testing that $P$ is a unit times a square uses a Gaussian square root). Equivalently, with $\delta_p=v_p(b)-v_p(a)$: the positive $\delta_p$ must be even, and then $d=\prod_{\delta_p<0}p^{-\delta_p}$, $c=\prod_{\delta_p>0}p^{\delta_p/2}$; these fix only the candidate odd parts, and adjacency holds iff some label with these odd parts passes (ii). For example $[1]\to[121]$ has $c=11$, $d=1$ but no admissible label, so it is not an edge.

*Proof.* ($\Rightarrow$) Let $N$ realise the edge. By T58, $b\sim ac^2/d$ and $\gcd(c,d)=1$, so $\gcd(c^2,d)=1$ and the reduced fraction of $b/a$ is $c^2/d$ up to a unit: $P\sim c^2$, $Q\sim d$. As $\min(k,\ell)=0$, either $k=0$, so $N=ud$ for a unit $u$ with $d=Q$ (a fixed representative), or $\ell=0$, so $N+1=wc$ and $N=wc-1$. ($\Leftarrow$) A candidate passing (ii) is a label with the right odd parts and image core, and $x=\pi^{v_\pi(N)}a$ is divisible by it. ∎

*Computed* (X04): for all 400 ordered pairs of the 20 odd cores of norm $\le50$ the label set of the certificate equals the exhaustive set (all labels of modulus $\le10$; every label has $|N|\le|d|\le|a|\le\sqrt{50}$ or $|N|\le|c|+1\le\sqrt{|b|}+1$, so the range is complete), with at most 8 candidates.

## T63 — activation thresholds
**Statement.** Let $L(a,b)$ be the set of labels realising $[a]\to[b]$ and $h(a,b)=\min_{N\in L(a,b)}v_\pi(N)$. For $x\in C_a$: $x$ has an edge into $C_b$ iff $v_\pi(x)\ge h(a,b)$. $h(a,b)=0$ iff some valid label is odd (in particular for all erasure edges).

*Proof.* By T58, $x\in C_a$ is joined to $C_b$ by the label $N$ iff $N\in L(a,b)$ and $v_\pi(N)\le v_\pi(x)$; the condition $d(N)\mid a$ holds for all valid $N$. Take the minimum (with $h=\infty$, no edge, when $L(a,b)=\emptyset$). ∎

*Computed* (X05): 54 (edge, valuation) tests; thresholds $0,1,2$ occur ($[1]\to[9]$: labels $2,-4$, $h=2$; $[3]\to[1]$: labels $\pm3$, $h=0$).

## What the quotient says
The internal architecture of a component (dyadic valuation, unit, symmetry $D_4$) and the between-component architecture (odd prime content) are separated by one graph-only predicate, and they are coupled only through the activation threshold: the dyadic valuation of a state decides which other components it can reach in one step.
