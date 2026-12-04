# IAS-I v003 — Statements and proofs

UNNS Research Collective. Review state of every result in this file: **PENDING**.

## 0. Setting

For $k\ge2$ let $r_N=(N+1)^k/N^{k-1}$ ($N\ge1$). A step of $G_k$ with *label* $N$ takes a state $x\in\mathbb Z_{>0}$ to $xr_N$ and is legal when $N^{k-1}\mid x$. Write $x\prec y$ if a non-empty sequence of legal steps leads from $x$ to $y$, and $\mathcal R_k=(\mathbb Z_{>0},\prec)$. The **covering relation** $x\lessdot y$ is defined in $\mathcal R_k$ by $x\prec y\wedge\neg\exists z\,(x\prec z\wedge z\prec y)$. The **cover graph** is $\mathcal G_k=(\mathbb Z_{>0},\lessdot)$. "Definable" means first-order definable without parameters. Everything definable in $\mathcal G_k$ is definable in $\mathcal R_k$.

**Inherited inputs.**

- **v001, T3, C3.1:** the covering pairs are exactly the pairs $(x,xr_N)$ with $N^{k-1}\mid x$, and the label of a covering pair is unique.
- **v001, T7:** for $\cdot$ together with $\prec$ or with $\lessdot$, the structure defines the same relations as $(\mathbb Z_{>0};\cdot,+)$.
- **v002, T1, T9:** $\mathcal G_k$ is connected, and $\mathcal R_k$ has no automorphism except the identity.

These results carry the review state of their own version. T1 uses none of them. T2–T4, T6 and P9 use only the first; C9.5 and C9.6 use the first and the third; T7 and P8 use the first two.

From here to §4 we take $k=2$: $r_N=(N+1)^2/N$, a label at $x$ is a divisor $N$ of $x$, and $x$ has exactly $\tau(x)$ upper covers $xr_N$. The labels $1$ and $x$ give the covers $4x$ and $(x+1)^2$.

## 1. The coincidence theorem

Two upper covers $xr_a$, $xr_c$ of $x$ have a common upper cover when $r_ar_b=r_cr_d$ for a label $b$ at $xr_a$ and a label $d$ at $xr_c$.

**Theorem T1.** There are no positive integers $x,N,b,d$ with $N\mid x$, $1<N<x$, $b\mid(x+1)^2$, $d\mid xr_N$, $d\ne x$ and $r_xr_b=r_Nr_d$.

This is the statement recorded as Conjecture C in [v002].

*Proof.* Suppose such integers exist. Put $m=x/N\ge2$ (and $N\ge2$),
$$D=xr_N=m(N+1)^2,\qquad\Pi=(x+1)(b+1),\qquad s=\frac{\Pi}{d+1}.$$

**Step 0.** The equation reads $(x+1)^2(b+1)^2Nd=(N+1)^2(d+1)^2xb$, that is $s^2d=Db$. Since $d\mid D$, the number $s^2=b\cdot(D/d)$ is an integer; hence $s$ is a positive integer, $b\mid s^2$, and $s\mid\Pi$ with $\Pi/s=d+1$. From $sd=\Pi-s$,
$$\varphi(s)=0,\qquad\varphi(z)=z^2-\Pi z+Db.\tag{0}$$

**Step 1: $s\le N+2$.** The other root of $\varphi$ is $\Pi-s=sd\ge s$. The roots are distinct, because $D<(x+1)^2$ (indeed $(x+1)^2-D=(m-1)(mN^2-1)>0$) and $4b\le(b+1)^2$ give $4Db<\Pi^2$. So $s$ is the smaller root. Now
$$\varphi(x+b+1)=bx\,(r_N-x-b-1)<0,$$
since $N\le x/2$ and $x\ge4$ give $r_N\le x/2+5/2<x+b+1$. Hence $s<x+b+1$. Since $\Pi=xb+(x+b+1)$, equation (0) reads $xb\,(r_N-s)=s\,(x+b+1-s)>0$. So $s<r_N=N+2+1/N$, that is $s\le N+2$.

**Step 2.** Put $j=N+2-s\ge0$. Then $j\le N+1$, and substitution in (0) gives
$$mK=s\,(b+1-s),\qquad K=jN(b+1)+b-N(N+2).\tag{1}$$

**Step 3: $b\ne s-1$.** If $b=s-1$ then $\Pi=(x+1)s$, so $d=x$, which is excluded.

**Step 4: $b\ge s$ is impossible.** Here $K>0$.

- $j=0$: $s=N+2$ and $K=b-N(N+2)>0$, so $b\ge(N+1)^2$. As $b\mid(N+2)^2$ and $(N+2)^2<2(N+1)^2$, $b=(N+2)^2$. Then $K=2(N+2)$ and (1) gives $2m=N^2+3N+3$, which is odd.
- $j\ge1$: since $m\ge2$, $2K\le mK=s(c-s)$ with $c=b+1\ge s+1$. Rearranged, $c\,(N(2j-1)+j)\le2(N+1)^2-s^2$. For $j=1$, $s=N+1$ and this says $c\le N+1=s$: contradiction. For $2\le j\le N+1$ it implies $Q(j)\le0$, where
$$Q(j)=(N+3-j)(N(2j-1)+j)-2(N+1)^2+(N+2-j)^2 .$$
$Q$ is a quadratic in $j$ with leading coefficient $-2N<0$, and $Q(2)=2N^2+N>0$, $Q(N+1)=2N^2+1>0$. So $Q>0$ on the whole interval: contradiction.

**Step 5: $b\le s-2$.** Now $s(b+1-s)<0$. Put $M=-K=N(s-jb)-b$. Then $M>0$, so
$$F:=s-jb>0,\qquad mM=s\,(s-b-1),\qquad M=NF-b.\tag{2}$$

- $j=0$: $s=N+2$, $M=Ns-b$, and $m\ge2$ gives $2(Ns-b)\le s(s-b-1)$, that is $b(s-2)\le s(s-1-2N)=s(1-N)<0$. Impossible, as $s\ge4$.
- $j=1$: $s=N+1$ and $M=(N+1)(N-b)=s(s-b-1)>0$, so (2) gives $m=1$. Impossible.

**Step 6: parametrisation for $j\ge2$.** Let $g=\gcd(s,b+1)$, $\sigma=s/g$ and $\kappa=(b+1)/g$.

- From $s\mid(x+1)(b+1)$ and $\gcd(\sigma,\kappa)=1$ we get $\sigma\mid x+1$. In particular $\gcd(\sigma,m)=1$.
- $\gcd(b,g)=1$ and $b\mid s^2=g^2\sigma^2$, so $b\mid\sigma^2$. Put $w=\sigma^2/b$.
- $s^2d=Db$ reads $m(N+1)^2b=dg^2\sigma^2$. Hence $\sigma^2\mid(N+1)^2b$, that is $w\mid(N+1)^2$.

Let $i=j-1\ge1$ and $u=\gcd(\sigma,i)$. Then **$w\mid u^2$**: let $p$ be a prime. We have $v_p(w)\le2v_p(\sigma)$. If $v_p(i)<v_p(\sigma)$, then, because $N+1=s+i=g\sigma+i$, $v_p(N+1)=v_p(i)$, and $w\mid(N+1)^2$ gives $v_p(w)\le2v_p(i)$.

Write
$$\sigma=ut,\quad i=uq,\quad\rho=u^2/w,\quad P=\rho t,$$
all positive integers. Then $b=\sigma^2/w=\rho t^2=Pt$, $s=ugt$, and $N+1=s+i=u(gt+q)$. Put
$$\varepsilon=g-qP,\qquad f=u\varepsilon-P .$$
Then $F=s-jb=ugt-(uq+1)Pt=tf$. Since $F>0$, $f\ge1$, and therefore $\varepsilon\ge1$.

Further, $g\mid b+1=Pt+1$. This has two consequences: $\gcd(g,P)=1$, and, with $g\kappa=Pt+1$ and $g=\varepsilon+qP$,
$$\varepsilon\kappa=P\delta+1,\qquad\delta:=t-q\kappa .$$
The left side is positive, so $\delta\ge0$; thus $t\ge q\kappa\ge q$.

Finally $u\mid m-1$: we have $u\mid\sigma\mid x+1$, and $x+1=m(N+1)-(m-1)$ with $u\mid N+1$. So $m=1+u\lambda$ with $\lambda\ge1$.

**Step 7: the two equations.** Put $A=gt$ and $E=A-qb=t\varepsilon$. Then $s=uA$, $F=uE-b$, $N=u(A+q)-1$ and $M=u\,((A+q)F-E)$. Substituting $m=1+u\lambda$ in $mM=s(s-b-1)$ and dividing by $u$ gives $\lambda\,((A+q)F-E)=q\,(b(A+q)-A)$. With
$$\mu=\lambda F-qb+q$$
this is equivalent to $(A+q)\mu-q^2=\lambda E$. Since $F=tf$ and $b=Pt$, $\mu=q+t\nu$ with $\nu=\lambda f-qP$. Since $A+q=E+q(b+1)$, the equation becomes $E(\lambda-\mu)=q(\mu(b+1)-q)$, and $\mu(b+1)-q=t\,(qP+\nu(b+1))$. We obtain
$$\textbf{(A)}\quad\lambda f=qP+\nu,\qquad\textbf{(B)}\quad\varepsilon\,(\lambda-q-t\nu)=q\,\big(qP+\nu(Pt+1)\big).$$

**Step 8: no sign of $\nu$ is possible.**

*$\nu<0$.* As $t\ge q$, $\lambda-q-t\nu\ge\lambda-q+t\ge\lambda>0$, so the left side of (B) is positive. But $qP+\nu(Pt+1)\le qP-Pt-1<0$.

*$\nu=0$.* Then $\lambda f=qP$ and $\varepsilon(\lambda-q)=q^2P$. Multiplying by $f$ and dividing by $q$ gives $\varepsilon(P-f)=qPf$, that is $\varepsilon P=f(\varepsilon+qP)=fg$. As $\gcd(g,P)=1$, $g\mid\varepsilon$. But $1\le\varepsilon<\varepsilon+qP=g$.

*$\nu>0$.* Multiply (B) by $f$ and eliminate $\lambda$ with (A):
$$\varepsilon\,(qP+\nu-f(q+t\nu))=fq\,(qP+\nu(Pt+1)).$$
With $L=\varepsilon-f(q+\nu t)$ and $Z=f(q+\nu t)-\nu=fq+\nu(ft-1)>0$ this rearranges to
$$qPL=\varepsilon Z+fq\nu .\tag{G}$$
The right side is positive, so $L\ge1$:  $\varepsilon>f(q+\nu t)$. If $\delta=0$ then $\varepsilon\kappa=1$, so $\varepsilon=1$, contradicting $\varepsilon>q+t\ge2$. So $\delta\ge1$, and
$$\delta f=\delta(u\varepsilon-P)=\delta u\varepsilon-(\varepsilon\kappa-1)=\varepsilon(\delta u-\kappa)+1 .$$
Thus $\varepsilon$ divides $\delta f-1\ge0$. But $\varepsilon>f(q+t)>f\delta>\delta f-1$, since $t=q\kappa+\delta>\delta$. Hence $\delta f=1$: $\delta=f=1$, $\kappa=u$ and $t=qu+1$.

Now $P=u\varepsilon-1$ and $Z=q+\nu(t-1)=q(1+\nu u)$. Dividing (G) by $q$,
$$(u\varepsilon-1)L=\varepsilon(1+\nu u)+\nu,$$
that is $\varepsilon\,(uL-1-\nu u)=L+\nu$. So $\varepsilon$ divides $L+\nu$. But $L+\nu>0$ and $L+\nu=\varepsilon-q-\nu(qu+1)+\nu=\varepsilon-q(1+\nu u)<\varepsilon$. Contradiction. $\square$

## 2. Arithmetic maps in the bare order

In this section $x\lessdot y$ is the covering relation, and the following formulas of $\mathcal G_2$ are used: $\mathsf n_m(x)$, "$x$ has exactly $m$ upper covers"; and $\mathsf{Sh}(u,v)\equiv\exists w\,(u\lessdot w\wedge v\lessdot w)$.

**Lemma L1 (the other labels).** Let $\tau(x)\ge4$, $N\mid x$, $1<N<x$. There is $M\mid x$, $1<M<x$, $M\ne N$, such that $xr_N$ and $xr_M$ have a common upper cover.

*Proof.* It suffices that $M\mid xr_N$ and $N\mid xr_M$, for then $xr_Nr_M=xr_Mr_N$ is a cover of both. Put $m=x/N$. If $m$ has a prime divisor $M\ne N$, then $M\le m<x$, $M\mid m\mid xr_N$, and $x/M=N\,(m/M)$, so $N\mid xr_M$. Otherwise $N$ is prime and $m$ is a power of $N$ (if $N$ is composite, every prime of $m$ differs from $N$). Then $x=N^{a+1}$ with $a\ge2$ because $\tau(x)\ge4$. Take $M=N^2$: $xr_N=N^a(N+1)^2$ is divisible by $N^2$, and $xr_M=N^{a-1}(N^2+1)^2$ is divisible by $N$. $\square$

**Theorem T2 (the maps $x\mapsto4x$ and $x\mapsto(x+1)^2$).** Both maps are definable in $\mathcal G_2$, hence in $\mathcal R_2$.

*Proof.* **(i)** Let $\sigma(x,v)$ be
$$\begin{aligned}
x\lessdot v\ \wedge\ \Big[\,&\mathsf n_1(x)\ \vee\ \big(\mathsf n_2(x)\wedge(\mathsf n_4(v)\vee\mathsf n_6(v))\big)\\
&\vee\ \big(\neg\mathsf n_1(x)\wedge\neg\mathsf n_2(x)\wedge\forall u\,((x\lessdot u\wedge u\ne v)\to\mathsf{Sh}(u,v))\big)\Big].
\end{aligned}$$
Then $\sigma(x,v)$ holds iff $v=4x$. If $x=1$ there is one cover. If $\tau(x)=2$, $x=p$ is prime, with covers $4p$ and $(p+1)^2$; $\tau(4p)$ is $6$, or $4$ when $p=2$, while $\tau((p+1)^2)$ is odd. Let $\tau(x)\ge3$. The cover $4x=xr_1$ has a common upper cover with every other cover $xr_a$, because the label $1$ is legal everywhere and $xr_1r_a=xr_ar_1$. There is a label $N$ with $1<N<x$. By T1, $(x+1)^2=xr_x$ and $xr_N$ have no common upper cover (the possibility $d=x$ does not occur, since $x\nmid xr_N$: for $N=x/m$ one has $xr_N=m(N+1)^2$, and $N\nmid(N+1)^2$). Hence neither of them satisfies the condition. So only $4x$ does.

**(ii)** Let $\tau'(x,y)$ be
$$\begin{aligned}
x\lessdot y\ \wedge\ \Big[\,&\mathsf n_1(x)\ \vee\ \big(\mathsf n_2(x)\wedge\neg\sigma(x,y)\big)\\
&\vee\ \big(\neg\mathsf n_1(x)\wedge\neg\mathsf n_2(x)\wedge\neg\mathsf n_3(x)\wedge\neg\sigma(x,y)\\
&\qquad\wedge\ \forall u\,((x\lessdot u\wedge u\ne y\wedge\mathsf{Sh}(y,u))\to\sigma(x,u))\big)\Big].
\end{aligned}$$
For $\tau(x)\ne3$, $\tau'(x,y)$ holds iff $y=(x+1)^2$. This is clear for $\tau(x)\le2$. For $\tau(x)\ge4$, by T1 the only other cover that can share a cover with $(x+1)^2$ is $4x$, so $(x+1)^2$ satisfies the formula; a cover $xr_N$ with $1<N<x$ shares a cover with some $xr_M\ne4x$ (L1), so it does not; and $4x$ is excluded by $\neg\sigma$. For $\tau(x)=3$, $\tau'(x,y)$ is false.

It remains to treat $\tau(x)=3$, that is $x=p^2$. Let $\mathsf E_4(x)\equiv\exists o\,(\mathsf n_1(o)\wedge\sigma(o,x))$, which says $x=4$, and let $\tau(x,y)$ be
$$\begin{aligned}
&\big(\neg\mathsf n_3(x)\wedge\tau'(x,y)\big)\ \vee\ \Big(\mathsf n_3(x)\wedge x\lessdot y\wedge\Big[\big(\mathsf E_4(x)\wedge\mathsf n_3(y)\big)\\
&\qquad\vee\ \big(\neg\mathsf E_4(x)\wedge\neg\sigma(x,y)\wedge\exists y_1\exists w\,(\sigma(y,y_1)\wedge w\lessdot y_1\wedge\tau'(w,y_1))\big)\Big]\Big).
\end{aligned}$$
For $x=4$ the covers $16,18,25$ have $5,6,3$ upper covers, so the formula picks $25$. Let $p$ be odd. The covers of $p^2$ are $4p^2$, $p(p+1)^2$ and $y=(p^2+1)^2$. By the first part, $\tau'(w,y_1)$ can hold only if $y_1=(w+1)^2$. For $y=p(p+1)^2$, $y_1=4y$ is not a square, so no $w$ exists. For $y=(p^2+1)^2$, $y_1=4y=(w+1)^2$ with $w=2p^2+1$; here $w\lessdot y_1$ (label $w$), and $w\equiv3\pmod8$ is not a square, so $\tau(w)\ne3$ and $\tau'(w,y_1)$ holds. The cover $4p^2$ is excluded. Hence $\tau(x,y)$ holds iff $y=(x+1)^2$ for every $x$. $\square$

**Corollary C2.1.** The set of perfect squares is definable in $\mathcal R_2$: $y$ is a square iff $\mathsf n_1(y)\vee\exists x\,\tau(x,y)$.

**Theorem T3 (the map $x\mapsto2x+1$).** It is definable in $\mathcal G_2$.

*Proof.* Let $\eta(x,w)\equiv\exists y\,\exists y_1\,(\tau(x,y)\wedge\sigma(y,y_1)\wedge w\lessdot y_1\wedge\tau(w,y_1))$. By T2, $y_1=4(x+1)^2=(2x+2)^2$, and $\tau(w,y_1)$ says $(w+1)^2=y_1$, that is $w=2x+1$; the pair $w\lessdot(w+1)^2$ is a covering pair (label $w$). $\square$

Writing $s(x)=4x$, $t(x)=(x+1)^2$, $h(x)=2x+1$, the three maps are definable and satisfy $t\circ h=s\circ t$, which is the identity behind $\eta$.

**Theorem T4 (dyadic residue classes).** For all $j\ge1$ and $r$, the class $C_{j,r}=\{x\ge1:x\equiv r\pmod{2^j}\}$ is definable in $\mathcal G_2$.

*Proof.* Induction on $j$, with $0\le r<2^j$ and $C_{0,0}$ the whole domain.

- $j=1$: the odd numbers are $1$ and the values of $h$; the even numbers form the complement.
- $r$ odd: $x\in C_{j,r}$ iff either $x=1=r$, or $x=h(y)$ with $y\in C_{j-1,(r-1)/2}$.
- $r\equiv0\pmod4$ ($j\ge2$): $x\in C_{j,r}$ iff $x=s(y)$ with $y\in C_{j-2,r/4}$.
- $r\equiv2\pmod4$: the set $C_{2,2}$ consists of the even numbers that are not values of $s$. For $j\ge3$ and $x\equiv2\pmod4$ define $w$ by $h(s(w))=t(x)$. Then $8w+1=(x+1)^2$, so $w=x(x+2)/8$. Writing $x=4a+2$ gives $w=2a^2+3a+1$. The map $a\mapsto2a^2+3a+1$ is a bijection of $\mathbb Z/2^{j-2}$, because the difference of two values is $(a-a')(2(a+a')+3)$ with an odd second factor. Hence $x\in C_{j,r}$ iff $x\in C_{2,2}$ and $w\in C_{j-2,\,r(r+2)/8}$ (index read modulo $2^{j-2}$). $\square$

**Corollary C4.1.** For each fixed $j$ the sets $\{x:v_2(x)=j\}$ and $\{x:2^j\mid x\}$ are definable in $\mathcal R_2$; so are the primes in any residue class modulo $2^j$.

## 3. Definability of every integer

**Lemma G0 (finite neighbourhoods).** Let $G$ be a connected, locally finite directed graph with trivial automorphism group in which some vertex $o$ is definable. Then every vertex $v$ is definable.

*Proof.* Let $B_R(o)$ be the induced subgraph on the vertices within distance $R$ of $o$, direction ignored for the distance; it is finite. There is $R\ge d(o,v)$ such that every automorphism of $B_R(o)$ fixing $o$ fixes $v$: otherwise, restriction of such automorphisms to smaller balls (distances from $o$ are preserved) gives a finitely branching infinite tree, and König's lemma yields an automorphism of $G$ fixing $o$ and moving $v$.

List the vertices of $B_R(o)$ as $o=a_1,\dots,a_n$ with distances $d_i$, and let $v=a_c$. Let $\chi(z_0,z)$ say: there are pairwise distinct $v_1,\dots,v_n$ with $v_1=z_0$, with an edge $v_i\to v_j$ exactly when $a_i\to a_j$, such that for every $i$ with $d_i<R$ every in- or out-neighbour of $v_i$ is among $v_1,\dots,v_n$, and $z=v_c$. Take $z_0=o$ in a satisfying assignment. By induction on $d\le R$ every vertex of $G$ at distance $d$ from $o$ is some $v_i$ with $d_i\le d$: it is a neighbour of some $v_i$ with $d_i\le d-1<R$, hence equals some $v_j$, and the edge between them forces $d_j\le d_i+1$. So $B_R(o)\subseteq\{v_1,\dots,v_n\}$; both have $n$ elements. Thus $a_i\mapsto v_i$ is an automorphism of $B_R(o)$ fixing $o$, and $z=v_c$ is its value at $v$, namely $v$. The identity assignment satisfies $\chi$. So $\exists z_0\,(\text{"}z_0=o\text{"}\wedge\chi(z_0,z))$ defines $v$. $\square$

**Corollary C9.5 (every integer is definable).** For each $n\ge1$ there is a first-order formula $\varphi_n(x)$ without parameters, in the covering relation and hence in $\prec$, with $\mathcal R_2\models\varphi_n(x)$ iff $x=n$. The map $n\mapsto\varphi_n$ can be chosen computable.

*Proof.* Apply G0 to $\mathcal G_2$: it is connected [v002, T1] and locally finite; its automorphisms are those of $\mathcal R_2$, hence trivial [v001, T3; v002, T9]; and $1$ is the only state with one upper cover. For computability, balls of $\mathcal G_2$ are computable from the cover lists; search $R=d(1,n),d(1,n)+1,\dots$ until every automorphism of $B_R(1)$ fixing $1$ fixes $n$, a finite test which succeeds by the proof of G0; then write $\chi$. $\square$

The statement was proposed in the UNNS Research Collective review of v002. The argument gives no bound on the size of $\varphi_n$. Small integers have short explicit formulas: $1$ by $\mathsf n_1$; $3=h(1)$; $4=s(1)$; $2$ as the solution of $t(x)=h(4)$; and $6$ as the only solution of $t(x)=h(s(x))$.

**Corollary C9.6 (the order is a prime model).** Let $T$ be the first-order theory of $\mathcal R_2$. $\mathcal R_2$ embeds elementarily into every model of $T$ in exactly one way, and a model $\mathcal M$ of $T$ is isomorphic to $\mathcal R_2$ iff each of its elements satisfies some $\varphi_n$.

*Proof.* $T$ contains $\exists!x\,\varphi_n(x)$, so $n\mapsto$ "the element of $\mathcal M$ satisfying $\varphi_n$" is defined. $T$ contains every sentence $\exists\bar x\,(\bigwedge\varphi_{n_i}(x_i)\wedge\psi(\bar x))$ true in $\mathcal R_2$ and its negation otherwise, so the map is elementary. Elementary maps preserve $\varphi_n$, which gives uniqueness; it is onto iff every element satisfies some $\varphi_n$. $\square$

## 4. Reach and limit of the covering relation

**Theorem T6 ($k\ge3$: no state is definable from covers).** Let $k\ge3$.
(i) Let $x$ be a state, $R\ge0$, and $p$ a prime dividing no state of $B_R(x)$. Then $u\mapsto pu$ is an isomorphism of $B_R(x)$ onto $B_R(px)$.
(ii) Every non-empty set definable in $\mathcal G_k$ is infinite. In particular no state is definable in $\mathcal G_k$.

*Proof.* (i) Let $p\nmid u$. A label $N$ is legal at $pu$ iff $N^{k-1}\mid pu$; since $k-1\ge2$ and $p$ occurs once, this is $N^{k-1}\mid u$. So the upper covers of $pu$ are $p$ times those of $u$. The lower covers of $pu$ come from the $d\ge2$ with $d^k\mid pu$, which means $d^k\mid u$; so they too are $p$ times those of $u$. Induction on the radius gives $B_R(px)=p\,B_R(x)$, with the same edges.
(ii) By Gaifman's locality theorem, in the structure $\mathcal G_k$ a formula $\theta(x)$ is equivalent to a formula whose truth depends only on the isomorphism type of the pointed ball $(B_r(x),x)$ for some $r$ (the basic local sentences have fixed truth values). By (i), if $\theta(x)$ holds then $\theta(px)$ holds for all but finitely many primes $p$. $\square$

For $k=2$ the argument fails at once: $p$ itself is a new label at $px$.

**Theorem T7 (covers do not give multiplication).** Let $k\ge2$.
(i) If $f$ is an injective partial function definable in $\mathcal G_k$, there is $D$ such that the distance from $x$ to $f(x)$ in $\mathcal G_k$ is at most $D$ for all but finitely many $x$ in its domain; consequently $f(x)$ is bounded by a polynomial in $x$.
(ii) Multiplication is not definable in $\mathcal G_k$.
(iii) For $k=2$, addition is not definable in $\mathcal G_2$.

*Proof.* (i) Let $\theta(x,y)$ define $f(x)=y$. By Gaifman's theorem, in $\mathcal G_k$ it is equivalent to an $r$-local formula. If the distance between $x$ and $y$ exceeds $D=2r+1$, the $r$-neighbourhood of $\{x,y\}$ is the disjoint union of $B_r(x)$ and $B_r(y)$ with no edge between them, and by the composition theorem for disjoint unions the truth of the local formula depends only on the bounded-rank types of $(B_r(x),x)$ and $(B_r(y),y)$, of which there are finitely many. Suppose infinitely many $x$ have $\mathrm{dist}(x,f(x))>D$. Infinitely many of them share the same pair of types. Fix one, $x_1$. The ball of radius $D$ about $x_1$ is finite and $f$ is injective, so there is $x_2\ne x_1$ in the family with $f(x_2)$ outside that ball. Then $(x_1,f(x_2))$ is a distant pair with the same types as $(x_1,f(x_1))$, so $\theta(x_1,f(x_2))$ holds, whence $f(x_2)=f(x_1)$: contradiction. For the bound, a step upward takes $y$ to $yr_N\le2^ky^2$ (as $N\le y$), and a step downward decreases. So all states within distance $D$ of $x$ are at most the $D$-th iterate of $y\mapsto2^ky^2$ at $x$, a polynomial in $x$.

(ii) If multiplication were definable in $\mathcal G_k$, then by [v001, T7] addition would be definable, hence every arithmetically definable relation, among them the graph of $x\mapsto2^x$. This function is injective and not polynomially bounded, contrary to (i).

(iii) If addition were definable in $\mathcal G_2$, so would be the successor $S$, and then the squaring map $Q$: $Q(y)=z$ iff $y=z=1$ or $\exists x\,(S(x)=y\wedge\tau(x,z))$, by T2. Then $ab=c$ iff $Q(a+b)=Q(a)+Q(b)+2c$, so multiplication would be definable, contrary to (ii). $\square$

## 5. What full arithmetic reconstruction would require

**Proposition P8.** In $\mathcal R_2$:
(i) the successor is definable iff the squaring map is definable;
(ii) the following are equivalent: (a) multiplication is definable; (b) addition is definable; (c) $\mathcal R_2$ and $(\mathbb Z_{>0};+,\cdot)$ have the same definable relations; (d) the successor and divisibility are definable.
If these hold, the first-order theory of $\mathcal R_2$ is computably equivalent to true arithmetic, and so is undecidable.

*Proof.* (i) From $S$ define $Q$ as in T7(iii). From $Q$: $S(x)=y$ iff $\exists z\,(\tau(x,z)\wedge Q(y)=z)$, $Q$ being injective. (ii) (c) implies the others. (a)$\Rightarrow$(c) is [v001, T7], $\prec$ being arithmetically definable. (b)$\Rightarrow$(a) is the computation in T7(iii), carried out in $\mathcal R_2$. (d)$\Rightarrow$(a): multiplication is definable from successor and divisibility [Rob]. Under (c) each theory translates computably into the other. $\square$

**Proposition P9 ($k\ge3$, conditional).** Let $C_k$ be the statement: there are no $x$, $N$, $b$, $d$ with $T$ the largest label at $x$, $N^{k-1}\mid x$, $1<N<T$, $b$ legal at $xr_T$, $d$ legal at $xr_N$, and $r_Tr_b=r_Nr_d$. If $C_k$ holds, then at every state with at least three legal labels, $2^kx$ is the only upper cover having a common upper cover with every other upper cover.

*Proof.* The label $1$ is legal everywhere, so $xr_1=2^kx$ has the property. Three labels give a label $N$ with $1<N<T$ (the legal labels are the divisors of $T$). The label $d=T$ is not legal at $xr_N$: for a prime $p\mid N$ we have $p\nmid N+1$ and $v_p(xr_N)=v_p(x)-(k-1)v_p(N)\le v_p(x)-(k-1)<(k-1)v_p(T)$, because $v_p(x)\le(k-1)v_p(T)+k-2$. So by $C_k$ the covers $xr_T$ and $xr_N$ have no common upper cover, and no cover other than $xr_1$ has the property. $\square$

$C_2$ is Theorem T1. For $k=3,4,5$ a finite search finds no counterexample (`outputs/TOPLABEL.txt`: $x\le10^7$, $10^8$, $10^8$). States with one or two labels are not covered by P9.

## 6. Controls

**B1 (additive successor).** $(\mathbb Z_{>0},<)$ has no non-identity automorphism and each element is definable, but addition is not definable: the definable sets of this structure are finite or cofinite (classical), while addition would define the even numbers.

**B2 (divisibility).** The automorphisms of $(\mathbb Z_{>0},\mid)$ are induced by the permutations of the primes [v002, P10]; no prime is definable.

**B3 (finitely many rules).** Let a grammar consist of rules $x\to xa/c$, legal when $c\mid x$, and let two primes $p\ne q$ divide no numerator and no denominator. Then the exchange of $p$ and $q$, extended multiplicatively, is a non-identity automorphism of the step graph and of its reachability order. In particular every finite set of labels of $G_k$ gives a non-rigid system.

*Proof.* The exchange $\pi$ is a multiplicative bijection fixing every $a$ and $c$; so $c\mid x$ iff $c\mid\pi x$, and $\pi(xa/c)=(\pi x)a/c$. $\square$

**B4 (the same rule over other rings).** Let $A$ be an integral domain, with states $A\setminus\{0\}$, labels $N\ne0,-1$ dividing the state, and steps $hN\to h(N+1)^2$. For every unit $e$ and every ring automorphism $\alpha$ of $A$, the map $x\mapsto e\,\alpha(x)$ is an automorphism of the step graph. Hence the grammar is not rigid over $\mathbb Z$ (by $x\mapsto-x$), over $\mathbb Z[i]$ (units, conjugation), or over $\mathbb F_2[t]$ (by $t\mapsto t+1$).

*Proof.* $e\,\alpha(hN)=(e\,\alpha h)(\alpha N)$ and $e\,\alpha(h(N+1)^2)=(e\,\alpha h)(\alpha N+1)^2$; $\alpha N\ne0,-1$. $\square$

## References

- [v001] *IAS-I v001 — Structural Identity and Access Independence*, `../IAS-I_v001/PROOFS.md`.
- [v002] *IAS-I v002 — Intrinsic Reconstruction of Arithmetic*, `../IAS-I_v002/PROOFS.md`.
- H. Gaifman, On local and non-local properties, in *Proceedings of the Herbrand Symposium*, North-Holland, 1982, 105–135.
- [Rob] J. Robinson, Definability and decision problems in arithmetic, *J. Symbolic Logic* **14** (1949), 98–114.
