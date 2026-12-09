# P10 — Locality and the first-order obstruction (T38–T42, E01)

Setting: the structure $\mathfrak G=(D,E)$, a directed graph with no constants and no further relations. Its Gaifman graph is the undirected graph underlying $E$; $d$ is the distance in it, $N_r(x)$ the ball of radius $r$.

**Fact L (local finiteness).** Every ball $N_r(x)$ is finite, since $\lvert S(x)\rvert,\lvert P(x)\rvert<\infty$ (the divisor sets are finite; v001, T01).

## T38 — far-tuple lemma
**Statement.** Let $\varphi(x_1,\dots,x_k)$ be first-order of quantifier rank $q$. There are $r\ge0$, a finite partition $D=K_1\sqcup\dots\sqcup K_s$ and a set $M\subseteq[s]^k$ such that for all $(x_1,\dots,x_k)$ with $d(x_a,x_b)>2r+1$ for $a\ne b$:
$$\mathfrak G\models\varphi(\bar x)\iff(\kappa(x_1),\dots,\kappa(x_k))\in M,$$
where $\kappa(x)$ is the index of the class of $x$.

*Proof.* By Gaifman's theorem, $\varphi$ is equivalent to a Boolean combination of basic local sentences and of formulas $\psi(\bar x)$ that are $r$-local (all quantifiers relativised to $N_r(\bar x)$), with $r$ depending on $\varphi$ only. The truth values of the sentences are constants of $\mathfrak G$. If the $x_a$ are pairwise more than $2r+1$ apart, then $N_r(\bar x)$ is the disjoint union of the $N_r(x_a)$ with no edge between different parts. By the Feferman–Vaught theorem for disjoint unions, the truth of $\psi(\bar x)$ in $N_r(\bar x)$ is determined by the rank-$q'$ first-order types ($q'=\mathrm{qr}(\psi)$) of the pointed structures $(N_r(x_a),x_a)$. There are finitely many such types over the signature $\{E\}$ and each $\psi$ ranges over a finite list; define $\kappa(x)$ as the tuple of these types. ∎

Note that the classes are given by finite *logical* types of the pointed neighbourhoods, not by isomorphism types of neighbourhoods (of which there are infinitely many, since degrees are unbounded). Finite logical type is what the argument uses.

**Corollary N (transfer).** If $\varphi$ defines a relation $\rho\subseteq D^k$, then for $r,\kappa$ as above any two far tuples with the same class-tuple are both in $\rho$ or both out.

## T39 — Gaussian divisibility is not first-order definable
**Statement.** $\mathrm{Div}=\{(x,y):x\mid y\}$ is not definable in $\mathfrak G$.

*Proof.* Suppose $\varphi(x,y)$ defines Div; take $r,\kappa,M$ from T38 ($k=2$). Write $\Pi$ for a set of pairwise non-associate Gaussian primes, $\Pi$ infinite.
For $p\in\Pi$ the set $pD$ of multiples is infinite, so some class contains infinitely many of them; let $J(p)$ be one such class. As $\Pi$ is infinite and there are finitely many classes, there is a class $K=K_J$ with $J(p)=J$ for infinitely many $p\in\Pi$, say for $p\in\Pi_0$. $K$ contains infinitely many multiples of each $p\in\Pi_0$, in particular is infinite; fix $z\in K$.
Only finitely many $p\in\Pi_0$ divide $z$, and only finitely many lie in $N_{2r+1}(z)$ (Fact L). Pick $p\in\Pi_0$ with $p\nmid z$, $d(p,z)>2r+1$. The multiples of $p$ in $K$ are infinite and $N_{2r+1}(p)$ is finite, so there is $y\in K\cap pD$ with $d(p,y)>2r+1$.
Now $(p,y)$ and $(p,z)$ are far pairs with the same class-pair $(\kappa(p),J)$, so by Corollary N they agree on $\varphi$; but $p\mid y$ and $p\nmid z$. Contradiction. ∎

## T40 — uniform valuation comparison is not definable
**Statement.** $\mathrm{Cmp}=\{(x,y):v_\pi(x)\le v_\pi(y)\}$ is not definable in $\mathfrak G$.

*Proof.* Let $V_n=\{v=n\}$, each infinite. Suppose $\varphi$ defines Cmp, with $r,\kappa$ from T38. Each $V_n$ meets some class in an infinite set; let $\gamma(n)$ be such a class. Some class $J$ equals $\gamma(n)$ for infinitely many $n$; pick $n_0<n_1$ among them. Fix $x\in V_{n_1}$. Choose $y_1\in K_J\cap V_{n_1}$ and $y_2\in K_J\cap V_{n_0}$ outside $N_{2r+1}(x)$ (possible: the sets are infinite, the ball is finite). The pairs $(x,y_1)$, $(x,y_2)$ have the same class-pair and are far apart, so agree on $\varphi$; but $v(x)\le v(y_1)$ and $v(x)>v(y_2)$. ∎

Each fixed comparison "$v(x)=n$" is first-order (T34), so T40 says exactly that the family $V_n$ cannot be made uniform.

## T41 — multiplication
**Statement.** The ternary relation $\mathrm{Mul}=\{(x,y,z):z=xy\}$ is not definable.
*Proof.* $\mathrm{Div}(x,z)\iff\exists y\,\mathrm{Mul}(x,y,z)$. A defining formula for Mul would define Div, contradicting T39. ∎

## T42 — addition
**Statement.** $\mathrm{Add}=\{(x,y,z):z=x+y\}$ is not definable in $\mathfrak G$.

The argument is a counting version of the same transfer principle; the only arithmetic used is that $y\mapsto x+y$ is injective and the divisor bound in $\mathbb Z[i]$.

**Lemma (ball bound).** For every $\delta$ and $\eta>0$ there is $R_0$ such that for all $x$ with $\lvert x\rvert^2\le R$, $R\ge R_0$: $\lvert N_\delta(x)\rvert\le R^{\eta}$.

*Proof.* Successors of $u$ are $u(N+1)^2/N$ for divisors $N\mid u$, predecessors are $(u/d^2)(d-1)$ for divisors $d$ with $d^2\mid u$; hence $\deg u\le2\tau(u)$, $\tau$ the number of divisors, and $\tau(u)\le C_\epsilon\lvert u\rvert^{\epsilon}$ for every $\epsilon>0$. A successor has modulus at most $4\lvert u\rvert^{2}$ and a predecessor at most $2\lvert u\rvert$, so every vertex within $j\le\delta$ steps of $x$ has modulus at most $(4\lvert x\rvert)^{2^{\delta}}$. Multiplying the degree bounds over the $\delta$ layers gives $\lvert N_\delta(x)\rvert\le(1+2C_\epsilon(4\lvert x\rvert)^{\epsilon2^\delta})^{\delta}$, which is at most $R^\eta$ for $\epsilon$ small. ∎

*Proof of T42.* Suppose $\varphi(x,y,z)$ defines Add; take $r$, $\kappa$, $s$ classes from T38 ($k=3$) and put $\delta=2r+1$. Fix $\eta=1/8$ and $R$ large. Let $W=\{x:\lvert x\rvert^2\le R\}$, so $\lvert W\rvert\ge R$.
(1) *Scattered subset.* Choose greedily $X\subseteq W$ with pairwise distances $>\delta$: each chosen element excludes at most $R^{\eta}$ others, so $m=\lvert X\rvert\ge R^{1-\eta}/2$.
(2) *Good pairs.* Call an ordered pair $(x,y)$, $x\ne y$ in $X$, good if $x+y\ne0$ and $x+y\notin N_\delta(x)\cup N_\delta(y)$ (the sum must lie in $D$). For fixed $x$ and a fixed value $s=x+y\in N_\delta(x)$ the element $y=s-x$ is unique (translation injectivity), so at most $\lvert N_\delta(x)\rvert\le R^\eta$ pairs with first entry $x$ are bad through the first ball, and likewise at most $R^\eta$ with second entry $y$ through the second. The pairs with $x+y=0$ number at most $m$ (one $y=-x$ per $x$). Hence at least $m(m-1)-2mR^{\eta}-m\ge m^2/2$ pairs are good.
(3) *Pigeonhole.* The class triple $(\kappa(x),\kappa(y),\kappa(x+y))$ of a good pair takes at most $s^3$ values, so some bin $\mathcal B$ holds at least $m^2/(2s^3)$ good pairs. Fix $(x_1,y_1)\in\mathcal B$ with sum $z_1$. A pair $(x_2,y_2)\in\mathcal B$ is *spoiling* if $z_2=x_2+y_2$ lies in $N_\delta(x_1)\cup N_\delta(y_1)$ (at most $2R^\eta$ values of $z_2$) or equals $z_1$. For a given value of $z_2$ the number of pairs in $X\times X$ with that sum is at most $m$ (the first entry determines the second). So at most $(2R^\eta+1)m$ pairs of $\mathcal B$ are spoiling. For large $R$, $m^2/(2s^3)>(2R^\eta+1)m$ since $m\ge R^{7/8}/2$. Pick a non-spoiling $(x_2,y_2)\in\mathcal B$.
(4) *Contradiction.* The triple $(x_1,y_1,z_2)$ has pairwise distances $>\delta$: $x_1,y_1$ are both in $X$; $z_2\notin N_\delta(x_1)\cup N_\delta(y_1)$. Its class triple is $(\kappa(x_1),\kappa(y_1),\kappa(z_2))=(\kappa(x_1),\kappa(y_1),\kappa(z_1))$ because $(x_2,y_2)$ is in the same bin. By Corollary N, $\varphi(x_1,y_1,z_2)$ holds exactly as $\varphi(x_1,y_1,z_1)$ does, i.e. $z_2=x_1+y_1=z_1$; but $z_2\ne z_1$. ∎

*Remark (why the translation must vary; empirical, not used in the proof).* For the fixed unit translation the far-triple construction fails in computation: $d(y,y+1)\le3$ for every $y$ tested (all $\lvert y\rvert^2\le40$, and 40 random $y$ at norm 800–1700; `src/translate.py`). No general proof of this bound is claimed. The counting step above works with a varying first summand $x$ instead.

## E01 — same-component membership is not first-order
**Statement.** $\mathrm{Comp}=\{(x,y):x,y$ in the same strongly connected component of $G_\triangle\}$ is not definable in $\mathfrak G$.
*Proof.* Components $C_a$ are infinite and infinitely many (T36). For each $a$ choose a class $\gamma(a)$ meeting $C_a$ in an infinite set; some class $J$ equals $\gamma(a)$ for infinitely many $a$; take $a_0\ne b$ among them and $x\in C_{a_0}$. Pick $y_1\in K_J\cap C_{a_0}$ and $y_2\in K_J\cap C_b$, both outside $N_{2r+1}(x)$. The pairs $(x,y_1)$, $(x,y_2)$ are far with equal class pair but differ on Comp. ∎
(Compare T43: Comp is definable once transitive closure is added.)

## Scope of the negative results
All of T39–T42 and E01 concern the plain structure $(D,E)$. They say nothing about stronger logics (T43 and T44 show that transitive closure recovers same-component membership and valuation comparison, not divisibility or multiplication), and nothing about definability *with parameters* beyond what the proofs use: parameters would be constants in the signature, and the transfer lemma T38 is applied to the parameter-free structure.
