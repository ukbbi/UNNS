# P17 — Recurrence and the odd core (T57, T64)

UNNS Research Collective. Notation: $\pi=1+i$; $v_p$ the $p$-adic valuation at a Gaussian prime $p$; every $x\in D=\mathbb Z[i]\setminus\{0\}$ is $x=u\pi^na$ with $u$ a unit, $n=v_\pi(x)$, $\pi\nmid a$; the associate class of $a$ is the **odd core** of $x$. A label $N\in\mathbb Z[i]\setminus\{0,-1\}$ with $N\mid x$ gives the edge $x\to y=x(N+1)^2/N$, multiplier $r_N=(N+1)^2/N$. $T$ is the set of edges lying on a directed 3-cycle; $C_a$ is the component of $(D,T)$ with odd core $a$ (T36, T37, v003). Inherited: T23 (multipliers of 3-cycles are rotations of $(2,\pi/2,\bar\pi/2)$, $(2,\bar\pi/2,\pi/2)$, $(4,-\tfrac12,-\tfrac12)$), T36.

## Lemma 1 (valuation law)
For every Gaussian prime $p$ and every edge $x\to y$ with label $N$:
$$v_p(y)-v_p(x)=2v_p(N+1)-v_p(N).$$
*Proof.* $y=x(N+1)^2N^{-1}$ and $v_p$ is additive on $\mathbb Q(i)^\times$. ∎

## Lemma 2 (parity of $N$, $N+1$)
$\mathbb Z[i]/(\pi)\cong\mathbb F_2$, so $N\equiv0$ or $1\pmod\pi$ and $N+1\equiv N-1$. Hence **exactly one** of $v_\pi(N)$, $v_\pi(N+1)$ is positive. Also $\gcd(N,N+1)=1$. ∎

## T57 — recurrence–core preservation
**Statement.** For an edge $E(x,y)$ with label $N$ the following are equivalent:
1. $T(x,y)$ (the edge lies on a directed 3-cycle);
2. $y$ has the same odd core as $x$ ($v_p(y)=v_p(x)$ for all primes $p\not\sim\pi$), i.e. $\mathrm{Comp}(x,y)$;
3. $N\in\{1,i,-i,-2,-1+i,-1-i\}$ (multipliers $4,2,2,-\tfrac12,\tfrac{1+i}2,\tfrac{1-i}2$).

So $T=E\cap\mathrm{Comp}$ (Comp = same odd core = same component, T36, T37), and the full edge set splits intrinsically into the triangular edges (odd core kept) and the non-triangular edges (odd core changed).

*Proof.* (2)$\Leftrightarrow$(3). By Lemma 1, (2) says $v_p(N)=2v_p(N+1)$ for every $p\not\sim\pi$. Since $N$, $N+1$ are coprime, at most one of $v_p(N),v_p(N+1)$ is positive, so both vanish. Thus $N=u\pi^k$, $N+1=w\pi^\ell$ with units $u,w$, and by Lemma 2 one of $k,\ell$ is $0$. If $k=0$ then $N\in\{1,i,-i\}$ (as $N\neq-1$). If $\ell=0$ then $N+1\in\{1,i,-1,-i\}$, i.e. $N\in\{-2,-1+i,-1-i\}$ ($N\ne0$). These six labels have multipliers $4$ ($N=1$), $2$ ($N=\pm i$), $-\tfrac12$ ($N=-2$), $\tfrac{1+i}2$ ($N=-1+i$), $\tfrac{1-i}2$ ($N=-1-i$); they change only $v_\pi$ and the unit. Conversely, for the six labels the right-hand side of Lemma 1 vanishes for $p\not\sim\pi$.

(1)$\Rightarrow$(3). A triangular edge is an edge of a 3-cycle, whose multipliers by T23 lie in $\{2,4,-\tfrac12,\tfrac{1\pm i}2\}$; each of these is the multiplier of the labels listed in (3) only (solve $N^2+(2-r)N+1=0$).

(3)$\Rightarrow$(1). An edge has a well-defined label up to the ambiguity $\pm i$ (ratio 2), because $r_N=r_M$ forces $M=N$ or $NM=1$ (P20, F1). Exhibit a 3-cycle through each edge. Write $\bar\pi=1-i$, so $\pi\bar\pi=2$.
- $N=\pm i$ (ratio 2): $x\to2x\to\pi x\to x$ with multipliers $2,\tfrac\pi2,\tfrac{\bar\pi}2$; the labels $-1+i\mid2x$ and $-1-i\mid\pi x$ are admissible.
- $N=1$ (ratio 4): $x\to4x\to-2x\to x$ with multipliers $4,-\tfrac12,-\tfrac12$; $-2\mid4x$ and $-2\mid-2x$.
- $N=-2$ (ratio $-\tfrac12$, $v_\pi(x)\ge2$): with $z=-x/2$: $x\to z\to4z=-2x\to x$.
- $N=-1+i$ (ratio $\tfrac\pi2$, $v_\pi(x)\ge1$): with $w=x/\bar\pi$ (so $x=\bar\pi w$): $w\to2w\to\bar\pi w=x\to\tfrac\pi2x=w$, since $\tfrac\pi2\bar\pi=1$.
- $N=-1-i$ (ratio $\tfrac{\bar\pi}2$): same with $\pi$ and $\bar\pi$ exchanged.
Hence (1). ∎

*Computed* (verify X02): all 893 edges from states of norm $\le120$ (411 in the quick run, norm $\le60$) satisfy (1)$\Leftrightarrow$(2)$\Leftrightarrow$(3), and all six labels occur on 3-cycles.

**Consequence.** Participation in a directed 3-cycle is a graph-only predicate, and it isolates exactly the prime $\pi$: the triangular edges act on $v_\pi$ and the unit and nothing else, the non-triangular edges change at least one other prime multiplicity.

## T64 — edge signatures
Write $N=u\pi^kd$, $N+1=w\pi^\ell c$ with $d,c$ odd and $u,w$ units.

**Statement.** (a) Exactly one of $k,\ell$ is positive. (b) The change of dyadic valuation along the edge is $v_\pi(y)-v_\pi(x)=2\ell$ if $N$ is odd ($k=0$) and $-k$ if $N$ is even ($\ell=0$). (c) Every non-triangular edge is exactly one of: *erasure* ($c=1,d\neq1$), *creation* ($d=1,c\ne1$), *mixed* ($d\ne1\ne c$); triangular edges have $d=c=1$. (d) Erasure edges have $N$ odd, so they raise $v_\pi$ by $2\ell\ge2$; creation edges have $N$ even, so they lower $v_\pi$ by $k\ge1$ and are admissible only from $v_\pi(x)\ge k$. Mixed edges of both parities occur. (e) The odd core changes by $[a]\mapsto[ac^2/d]$ (P18, T58).

*Proof.* (a) Lemma 2. (b) Lemma 1 at $p=\pi$. (c) is the definition with T57 ($d=c=1$ iff triangular). (d) If $c=1$ and $N$ even then $N+1$ is a unit, so $N\in\{-2,-1\pm i\}$ and $d=1$, a triangular edge; hence erasure forces $N$ odd. If $d=1$ and $N$ odd then $N$ is a unit, $N\in\{1,\pm i\}$ and $c=1$; hence creation forces $N$ even. Mixed examples: $N=5$ ($d=5$, $N+1=6=-i\pi^2\cdot3$) odd; $N=-3-i$ even. ∎

*Reading.* Odd prime content is removed only at the price of raising the dyadic valuation, and created only by spending it. *Computed* (X03, `outputs/edge_signature_table.csv`).
