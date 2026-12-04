# IAS-I v004 — Statements and proofs

UNNS Research Collective. Review state of every result in this file: **PENDING**.

## 0. Setting

For $k\ge2$ let $r_N=(N+1)^k/N^{k-1}$ ($N\ge1$). A step of $G_k$ with label $N$ takes a state $x\in\mathbb Z_{>0}$ to $xr_N$ and is legal when $N^{k-1}\mid x$. Write $x\prec y$ if a non-empty sequence of legal steps leads from $x$ to $y$, $x\lessdot y$ for the covering relation of $\prec$, $\mathcal R_k=(\mathbb Z_{>0},\prec)$ and $\mathcal G_k=(\mathbb Z_{>0},\lessdot)$.

All structures below have a finite relational language. In the **Gaifman graph** of $M$ two elements are adjacent when they occur in a common tuple of a relation; $M$ is *locally finite* (connected) if this graph is. $B_R(x)$ is the substructure induced on the elements within distance $R$ of $x$, and $(B_R(x),x)$ is the *pointed ball*. "Definable" means first-order definable without parameters unless stated otherwise.

**Inherited inputs.**

- **v001, T3, C3.1:** the covering pairs of $\mathcal R_k$ are exactly the single legal steps.
- **v002, T1, T9:** $\mathcal G_k$ is connected, and $\mathcal R_k$ has no automorphism except the identity.
- **v003, G0, C9.5:** a connected, locally finite, rigid directed graph with one definable vertex has every vertex definable; hence every integer is definable in $\mathcal G_2$.
- **v003, T2, T3:** in $\mathcal G_2$ the maps $s(x)=4x$, $t(x)=(x+1)^2$ and $h(x)=2x+1$ are definable (they rest on v003 T1 and L1).
- **v003, T4, T6, T7:** dyadic classes are definable in $\mathcal G_2$; for $k\ge3$ every non-empty definable set of $\mathcal G_k$ is infinite, through the isomorphisms $(B_R(x),x)\cong(B_R(px),px)$; definable injective functions of $\mathcal G_k$ have bounded displacement.

These results carry the review state of their own version.

## 1. Identity and finite neighbourhoods

**Lemma L0 (balls are describable).** Let $M$ be locally finite, $x\in M$, $R\ge0$. There is a first-order formula $\varphi_{x,R}(z)$ with $M\models\varphi_{x,R}(z)$ iff $(B_R(z),z)\cong(B_R(x),x)$.

*Proof.* Let $x=a_1,\dots,a_n$ list $B_R(x)$ and let $d_i$ be the distance of $a_i$ from $x$. The formula says: there are distinct $v_1,\dots,v_n$ with $v_1=z$, satisfying exactly the atomic relations that $a_1,\dots,a_n$ satisfy, such that for each $i$ with $d_i<R$ every element occurring in a tuple together with $v_i$ is among the $v_j$. Suppose $z$ satisfies it. A shortest path from $x$ to $a_i$ is copied among the $v_j$, so $v_i$ is within distance $d_i$ of $z$. Conversely, by induction on $d\le R$, every element at distance $d$ from $z$ is some $v_j$ with $d_j\le d$: it is adjacent to some $v_i$ with $d_i\le d-1<R$. Hence $\{v_1,\dots,v_n\}=B_R(z)$, and $a_i\mapsto v_i$ is an isomorphism. The converse implication is clear. $\square$

This is the formula of the proof of v003 G0, written for relational structures and without a second variable.

**Theorem T1 (separation).** Let $M$ be locally finite with trivial automorphism group. If $x\ne y$, there is $R$ with $(B_R(x),x)\not\cong(B_R(y),y)$. Hence distinct elements have distinct complete first-order types, and $x$ is the only element of $M$ satisfying all of the formulas $\varphi_{x,R}$, $R\ge0$. Connectivity is not assumed.

*Proof.* Suppose isomorphisms $(B_R(x),x)\to(B_R(y),y)$ exist for every $R$. There are finitely many for each $R$. All elements of a tuple through a vertex of a shortest path are adjacent to that vertex, so shortest paths from the centre, with their witnessing tuples, lie inside the ball; thus distances from the centre computed in $B_{R+1}$ are the true ones, and an isomorphism of radius $R+1$ restricts to one of radius $R$. By König's lemma there is a compatible sequence. Its union is an isomorphism $\alpha$ from the connected component $C_x$ of $x$ onto the component $C_y$ with $\alpha x=y$. If $C_x\ne C_y$, exchanging the two components by $\alpha$ and $\alpha^{-1}$ and fixing everything else is a non-identity automorphism of $M$. So $C_x=C_y$, and $\alpha$ extended by the identity is an automorphism; it is trivial, whence $x=y$. $\square$

For connected $M$ the first assertion is the argument of v002, C9.3(i). The statement for $\mathcal G_k$ with countably many formulas was proposed in the UNNS Research Collective review of v003.

**Theorem T2 (two regimes).** Let $M$ be connected, locally finite, with trivial automorphism group, and let $T$ be its complete theory. The following are equivalent.

- (a) Some element is definable.
- (b) Every element is definable.
- (c) Some non-empty finite set is definable.
- (d) Some pointed ball $(B_R(x),x)$ occurs at only finitely many elements.
- (e) For every $x$ there is $R$ such that $(B_R(x),x)$ occurs at $x$ only.
- (f) $T$ has an isolated $1$-type.
- (g) $M$ is an atomic, hence prime, model of $T$.
- (h) In every model of $T$ each of the types $\mathrm{tp}_M(x)$ is realised exactly once.

*Proof.* (b)⇒(a)⇒(c) is trivial. (c)⇒(b): let $S\ne\varnothing$ be finite and definable, $v\in M$, and $d$ the distance from some element of $S$ to $v$. The set $S_d$ of elements within distance $d$ of $S$ is definable, finite and contains $v$. By T1 and L0, for each $w\in S_d\setminus\{v\}$ some formula $\varphi_{v,R_w}$ fails at $w$. The conjunction of the definition of $S_d$ with these finitely many formulas defines $v$.

(d)⇒(c) by L0. (b)⇒(e): let $\theta$ define $x$. By Gaifman's theorem $\theta(z)$ is equivalent to a Boolean combination of local sentences and of formulas evaluated in $B_r(z)$; in $M$ the sentences have fixed truth values. So every $z$ with $(B_r(z),z)\cong(B_r(x),x)$ satisfies $\theta$, and therefore equals $x$. (e)⇒(d) is trivial.

(b)⇒(g): if $\theta_a$ defines $a$, then $\bigwedge\theta_{a_i}(z_i)$ isolates the type of the tuple $\bar a$, because $T$ contains $\exists!z\,\theta_a(z)$ and hence decides every formula on the solution. A countable atomic model is prime. (g)⇒(f) is trivial. (f)⇒(c): let $\theta$ isolate a $1$-type $p$. As $T$ is complete, $M\models\exists z\,\theta$; every solution has type $p$, so by T1 there is exactly one.

(b)⇒(h): in a model $N$ of $T$ the formula $\theta_x$ has exactly one solution, it has type $\mathrm{tp}_M(x)$, and every realisation of that type satisfies $\theta_x$. (h)⇒(a): suppose (a) fails. Then (c) fails, so every formula of $p=\mathrm{tp}_M(x)$ has infinitely many solutions in $M$. By compactness $T\cup p(c)\cup p(c')\cup\{c\ne c'\}$ has a model, contrary to (h). $\square$

The implication (a)⇒(b) is v003 G0, there proved for directed graphs; T2 places it among equivalent conditions.

We call $M$ **definable** if (a)–(h) hold, and **distributed** otherwise.

**Corollary C2.1 (the distributed regime).** If $M$ is distributed, then:

1. every non-empty definable set is infinite;
2. every pointed ball that occurs, occurs infinitely often;
3. $T$ has no isolated type in any number of variables, and no atomic or prime model;
4. $T$ has $2^{\aleph_0}$ complete $1$-types and $2^{\aleph_0}$ countable models up to isomorphism;
5. $T$ has a countable model realising none of the types $\mathrm{tp}_M(x)$;
6. for each $x$, $T$ has a model with two realisations of $\mathrm{tp}_M(x)$.

*Proof.* 1 and 2 are the negations of (c) and (d). 3: if $\theta(z_1,\dots,z_n)$ isolates an $n$-type, then $\exists z_2\dots z_n\,\theta$ isolates the type of $z_1$, contrary to (f); a prime model of a countable complete theory is atomic. 4: the space of $1$-types is a non-empty compact metrisable space without isolated points, hence has the cardinality of the continuum; each countable model realises countably many types, so continuum many countable models are needed. 5: $M$ is countable and each $\mathrm{tp}_M(x)$ is non-isolated; apply the omitting types theorem. 6 was shown in (h)⇒(a). $\square$

**Corollary C2.2 (the observation metric).** For $x\ne y$ let $R(x,y)$ be the least $R$ of T1 and put $\delta(x,y)=2^{-R(x,y)}$. Then $\delta$ is an ultrametric on $M$. It is discrete if $M$ is definable; if $M$ is distributed, $(M,\delta)$ is homeomorphic to the space $\mathbb Q$ of rational numbers.

*Proof.* Isomorphism of pointed balls of radius $R$ is an equivalence relation that becomes finer as $R$ grows; this gives the ultrametric inequality, and T1 gives $\delta(x,y)>0$. A point $x$ is isolated iff some ball of $x$ occurs at $x$ only; so (e) is discreteness, and the failure of (d) says that there is no isolated point. A distributed $M$ is countably infinite; by Sierpiński's theorem a countable metrisable space without isolated points is homeomorphic to $\mathbb Q$. $\square$

## 2. The two regimes in the nesting family

**Corollary C2.3.** $\mathcal G_2$ is definable. $\mathcal G_k$, $k\ge3$, is distributed.

*Proof.* Both are connected, locally finite and rigid (v002 T1, T9; the automorphisms of $\mathcal G_k$ and $\mathcal R_k$ coincide). In $\mathcal G_2$ the state $1$ is the only one with exactly one upper cover, so (a) holds. For $k\ge3$ (c) fails by v003 T6. $\square$

For $k=2$ this recovers v003 C9.5, and (e) adds: **every integer has a finite neighbourhood in $\mathcal G_2$ that occurs nowhere else.** For $k\ge3$ all of C2.1 applies, and $px\to x$ in the metric $\delta$ as $p$ runs through the primes, by v003 T6(i).

**Proposition P2.4 (a bound for the uniqueness radius, $k=2$).** Let $\rho(n)$ be the least $R$ such that $(B_R(n),n)$ occurs at $n$ only. Let $d$ be the distance from $1$ to $n$, and let $R\ge\max(1,d)$ be such that every automorphism of $B_R(1)$ fixing $1$ fixes $n$. Then $\rho(n)\le d+R$. Consequently $\rho$ has a computable upper bound; $\rho(1)=1$.

*Proof.* Let $\psi:(B_{d+R}(n),n)\to(B_{d+R}(z),z)$ be an isomorphism and $o=\psi(1)$. Then $o$ is at distance $d$ from $z$. Since $R\ge1$, all neighbours of $1$ and of $o$ lie in the respective balls, so $o$ has exactly one upper cover: $o=1$. Every vertex of $B_R(1)$ is joined to $1$ by a path of length at most $R$ inside $B_{d+R}(n)$; its image path starts at $o=1$. Hence $\psi$ maps $B_R(1)$ into, therefore onto, itself, fixing $1$. So $\psi(n)=n$, that is $z=n$. A suitable $R$ exists and can be found by a finite search (v002 C9.3(ii)). All balls of radius $0$ are isomorphic, so $\rho(1)=1$. $\square$

Colour refinement of the balls $B_R(1)$, $R\le5$, gives the following upper bounds (check K03).

| $n$ | 1 | 4 | 16, 18, 25 | 3, 100 | 64, 81 | 7, 8, 9, 10, 12, 24, 32 | 2, 5, 6, 15 |
|---|---|---|---|---|---|---|---|
| $\rho(n)\le$ | 1 | 2 | 5 | 6 | 7 | 8 | 10 |

**Proposition P2.5 (types for $k=2$).** The theory of $\mathcal G_2$ also has $2^{\aleph_0}$ complete $1$-types and $2^{\aleph_0}$ countable models, although it has a prime model.

*Proof.* For a $2$-adic integer $\alpha$ the conditions $z\equiv\alpha\pmod{2^j}$, $j\ge1$, are definable (v003 T4) and finitely satisfiable, so by compactness some complete type $p_\alpha$ contains them all. Different $\alpha$ give incompatible sets of conditions, so there are $2^{\aleph_0}$ complete $1$-types. By compactness and the Löwenheim–Skolem theorem each of them is realised in some countable model, while a countable model realises only countably many types. Hence continuum many non-isomorphic countable models are needed, and there are no more, the language being finite. The prime model is $\mathcal G_2$ itself (C2.3, T2(g)). $\square$

The two regimes therefore do not differ in the number of types. They differ in whether the types of the actual states are isolated.

## 3. What no first-order formula over covers can order

**Theorem T3.** Let $M$ be locally finite, $\varphi(x,y,\bar p)$ a first-order formula with parameters $\bar p$, and $S\subseteq M$ infinite. There are distinct $a,b\in S$ with $\varphi(a,b,\bar p)\leftrightarrow\varphi(b,a,\bar p)$.

*Proof.* By Gaifman's theorem $\varphi$ is equivalent to a Boolean combination of local sentences and of formulas evaluated in the union of the balls of some radius $r$ about the free elements; let $q$ bound the quantifier ranks. All but finitely many $a\in S$ lie at distance greater than $2r+1$ from $\bar p$. Up to rank-$q$ equivalence there are finitely many pointed balls $(B_r(a),a)$, so infinitely many of these $a$ share one, and two of them, $a$ and $b$, are at distance greater than $2r+1$. The neighbourhood of $(a,b,\bar p)$ is then the disjoint union of $B_r(a)$, $B_r(b)$ and the neighbourhood of $\bar p$, with no tuple joining the parts. By the composition theorem for disjoint unions its rank-$q$ type is determined by those of the parts, so it does not change when $a$ and $b$ are exchanged. $\square$

**Corollary C3.1.** Let $k\ge2$.
(i) No first-order formula of $\mathcal G_k$, with or without parameters, defines a relation that strictly and linearly orders an infinite set of states. In particular neither the reachability order $\prec$ nor the numerical order $<$ is definable from covers.
(ii) Every relation definable in $\mathcal G_k$ is definable in $\mathcal R_k$, and the converse fails, also when parameters are allowed.
(iii) $\mathrm{Aut}(\mathcal G_k)=\mathrm{Aut}(\mathcal R_k)=\{\mathrm{id}\}$.

*Proof.* (i) Such a formula would satisfy $\varphi(a,b)\not\leftrightarrow\varphi(b,a)$ for all distinct $a,b$ of the set. The states $2^{kj}x$ form an infinite set linearly ordered by $\prec$. (ii) $\lessdot$ is definable from $\prec$; apply (i). (iii) An automorphism preserves $\lessdot$ iff it preserves its transitive closure $\prec$; use v002 T9. $\square$

Non-definability of transitive closure by locality is a standard method.

## 4. Arithmetic through paired iteration

Here $k=2$. **FO(DTC$^2$)** is first-order logic with the operator of deterministic transitive closure on single elements and pairs: for a formula $\psi(\bar u,\bar v;\bar w)$ with $|\bar u|=|\bar v|\le2$, the new formula holds of $(\bar a,\bar b)$ if there is a finite sequence $\bar a=\bar c_0,\dots,\bar c_n=\bar b$ ($n\ge0$) in which each $\bar c_{i+1}$ is the only $\bar v$ with $\psi(\bar c_i,\bar v;\bar w)$. Operators may be nested.

**The dyadic map.** Define $D$ on $\mathbb Z_{>0}$ and a symbol for each state:

| symbol | states | $Dx$ | definition in $\mathcal G_2$ |
|---|---|---|---|
| E | $x=1$ | $1$ | one upper cover |
| O | $x$ odd, $x\ge3$ | $(x-1)/2$ | $x\ne1$ and $h(Dx)=x$ |
| Z | $4\mid x$ | $x/4$ | $s(Dx)=x$ |
| T | $x\equiv2\pmod4$ | $x(x+2)/8$ | the remaining states; $h(s(Dx))=t(x)$ |

The last identity is $8w+1=(x+1)^2$. Hence $D$ and the four symbol classes are first-order definable. The **code** $c(x)$ is the sequence of symbols of $x,Dx,D^2x,\dots$.

**Lemma L4 (codes separate integers).** If $c(x)=c(y)$, then $x=y$.

*Proof.* $D$ is injective on each symbol class (for T, $x\mapsto x(x+2)/8$ is increasing). If the common code contains E at position $i$, then $D^ix=D^iy=1$, and injectivity on the classes, applied backwards, gives $x=y$. Otherwise we show by induction on $m$ that any two states with the same code free of E are congruent modulo $2^m$. For $m=0$ this is empty. In the step, $Dx$ and $Dy$ again have equal codes, so $2^m\mid Dx-Dy$. If the first symbol is O, then $x-y=2(Dx-Dy)$; if Z, $x-y=4(Dx-Dy)$. If it is T, write $x=4a+2$, $y=4b+2$; then $Dx=2a^2+3a+1$ and
$$Dx-Dy=(a-b)(2a+2b+3),$$
where the second factor is odd, so $2^m\mid a-b$ and $2^{m+2}\mid x-y$. In all cases $2^{m+1}\mid x-y$. Hence $x-y$ is divisible by every power of 2. $\square$

The argument with finitely many symbols shows that for $x\ne y$ the codes differ at a position $\le v_2(x-y)$.

**Theorem T5 (arithmetic through paired iteration).** The relation $y=4^x$ is definable in $\mathcal G_2$ by a formula of FO(DTC$^2$). Consequently, a relation on $\mathbb Z_{>0}$ is definable in $\mathcal G_2$ in FO(DTC$^2$) if and only if it is first-order definable in $(\mathbb Z_{>0};+,\cdot)$, that is, arithmetical.

*Proof.* **Index set.** Let $I$ be the set of states obtained from $1$ by iterating $s$: $I=\{4^n:n\ge0\}$. It is defined by a closure on single elements. We use $4^n\in I$ to represent the number $n\ge0$.

**Addition.** For $p,q,r\in I$ let $\mathrm{Add}(p,q,r)$ say that the closure of the step $(u,v)\to(u',v')$, with $u'=s(u)$ and $s(v')=v$, leads from $(p,q)$ to $(r,1)$. For $p=4^a$, $q=4^b$ the walk visits $(4^{a+i},4^{b-i})$, $0\le i\le b$, and stops. So $\mathrm{Add}$ holds iff $r=4^{a+b}$.

**Multiplication.** With the parameter $p$, take the step $(u,v)\to(u',v')$ with $\mathrm{Add}(u,p,u')$ and $s(v')=v$, and let $\mathrm{Mul}(p,q,r)$ say that it leads from $(1,q)$ to $(r,1)$. The walk visits $(4^{ia},4^{b-i})$, so $\mathrm{Mul}$ holds iff $r=4^{ab}$. Thus $(I;\mathrm{Add},\mathrm{Mul})$ is a copy of $(\mathbb Z_{\ge0};+,\cdot)$, defined inside $\mathcal G_2$.

**The same map on the copy.** The function $D$ and the symbol classes on positive integers are first-order definable from $+$ and $\cdot$. Transported to $I$ they give a definable function $D_I$ on $I\setminus\{1\}$ and classes $E_I,O_I,Z_I,T_I$, with $D_I(4^n)=4^{Dn}$.

**Comparison.** Let $\mathrm{Num}(x,p)$ say: $p\in I\setminus\{1\}$, and for every pair $(z,q)$ reached from $(x,p)$ by the step $(z,q)\to(Dz,D_Iq)$, the symbol of $z$ equals the $I$-symbol of $q$. The step is deterministic. The pairs reached are $(D^ix,4^{D^in})$ when $p=4^n$, so $\mathrm{Num}(x,4^n)$ holds iff $c(x)=c(n)$, that is, by L4, iff $x=n$. Hence $\mathrm{Num}(x,y)$ defines $y=4^x$.

**Arithmetical relations.** Let $A\subseteq\mathbb Z_{>0}^m$ be arithmetical and $A_I$ the formula obtained by interpreting a first-order definition of $A$ in $(I;\mathrm{Add},\mathrm{Mul})$. Then
$$A(\bar x)\iff\exists\bar p\,\Big(\bigwedge_i\mathrm{Num}(x_i,p_i)\wedge A_I(\bar p)\Big).$$

**Converse.** The covering relation is computable. A closure of an arithmetical relation is arithmetical, since a finite sequence can be coded by a number. By induction every relation definable in FO(DTC$^2$) over $\mathcal G_2$ is arithmetical. $\square$

**Corollary C5.1.**
(i) Addition, multiplication, the successor, divisibility, each prime valuation and the numerical order are definable in $\mathcal G_2$ in FO(DTC$^2$), and hence in $\mathcal R_2$ in the same logic.
(ii) The FO(DTC$^2$) theory of $\mathcal G_2$ and true arithmetic are each computably reducible to the other. In particular the former is not arithmetical, and no computably axiomatised system derives exactly its true sentences.
(iii) The map $x\mapsto4^x$ is definable in FO(DTC$^2$) and not in first-order logic over $\mathcal G_2$.

*Proof.* (i) T5, and $\lessdot$ is first-order definable from $\prec$. (ii) An arithmetic sentence is translated into its interpretation in $I$; a sentence of FO(DTC$^2$) is translated into arithmetic as in the converse part of T5. Both translations are computable. Apply Tarski's theorem. (iii) The map is injective and not polynomially bounded; apply v003 T7(i). $\square$

**Remark R5.2 (the dynamics of $D$).** T5 uses nothing about the long-term behaviour of $D$. The behaviour is not simple. For $x_l=2(4^l-1)$ one has $x_l(x_l+2)/8=4^{l-1}x_l$, so $x_l$ returns to itself after exactly $l$ steps, with symbols $\mathrm T\,\mathrm Z^{l-1}$: $D$ has a periodic orbit of every length ($x_1=6$). Among $x\le10^4$, $2737$ states reach $1$, $552$ enter one of these cycles, and the remaining $6711$ exceed $3000$ binary digits, where the computation was stopped (check K10).

## 5. One architecture, several languages

**Theorem T6.** For relations on the set of states of $G_2$:
$$\begin{aligned}
\mathrm{Def_{FO}}(\mathcal G_2)&\subsetneq\mathrm{Def_{FO}}(\mathcal R_2)\subseteq\mathrm{Def_{DTC^2}}(\mathcal G_2)=\mathrm{Arith}\\
&\subsetneq\mathrm{Def}_{L^{c}}(\mathcal G_2)=\mathrm{HYP}\subsetneq\mathrm{Def}_{L_{\omega_1\omega}}(\mathcal G_2)=\text{all relations}.
\end{aligned}$$
Here $L^c$ is computable infinitary logic and HYP the hyperarithmetical relations. For every $k\ge2$: $\mathrm{Def_{FO}}(\mathcal G_k)\subsetneq\mathrm{Def_{FO}}(\mathcal R_k)\subseteq\mathrm{Arith}$, $\mathrm{Def}_{L^c}(\mathcal G_k)=\mathrm{HYP}$, and every relation is definable in $L_{\omega_1\omega}$.

*Proof.* The first strict inclusion is C3.1(ii). The relation $\prec$ is computable, since every step increases the state; hence $\mathrm{Def_{FO}}(\mathcal R_k)\subseteq\mathrm{Arith}$. The equality with $\mathrm{Def_{DTC^2}}$ is T5.

*Computable infinitary logic.* The balls of $\mathcal G_k$ are computable from $x$ and $R$, so $\varphi_{x,R}$ is computable from $(x,R)$, and $\Phi_x(z)=\bigwedge_R\varphi_{x,R}(z)$ is a computable infinitary formula (of level $\Pi_3$) which, by T1, holds of $x$ only. A hyperarithmetical set $A$ of tuples is given by a computable family of computable infinitary combinations $\theta_{\bar a}$ of truth values with $\theta_{\bar a}$ true iff $\bar a\in A$; then $A(\bar z)\iff\bigvee_{\bar a}\big(\bigwedge_i\Phi_{a_i}(z_i)\wedge\theta_{\bar a}\big)$. Conversely a computable infinitary formula defines a hyperarithmetical relation in a computable structure. Both facts are classical.

*Full infinitary logic.* $A(\bar z)\iff\bigvee_{\bar a\in A}\bigwedge_i\Phi_{a_i}(z_i)$ (this is v002 C9.2(i)).

*Strictness.* The set of true arithmetic sentences, coded by states, is hyperarithmetical and not arithmetical; there are only countably many hyperarithmetical relations. $\square$

Whether $\mathrm{Def_{FO}}(\mathcal R_2)=\mathrm{Arith}$ is open.

## 6. Independent doors

Common refinement is the property studied in the Common Refinement investigation [CR], where for cancellative commutative monoids it is identified with primality of all elements.

**Theorem T7 (common refinement).** Let $M$ be a commutative cancellative monoid with no unit but $1$, in which every element is a product of atoms, and let $A$ be the set of atoms. If $M$ has common refinement (whenever $ab=cd$ there are $e,f,g,h$ with $a=ef$, $b=gh$, $c=eg$, $d=fh$), then $M$ is the free commutative monoid on $A$ and $\mathrm{Aut}(M,\mid)\cong\mathrm{Sym}(A)$. Hence, if $|A|\ge2$ and the divisibility order of $M$ is rigid, common refinement fails.

*Proof.* Let $p\in A$ divide $cd$, say $pb=cd$. Refinement gives $p=ef$ with $c=eg$, $d=fh$; as $p$ is an atom, $e=p$ or $f=p$, so $p\mid c$ or $p\mid d$. Atoms are prime, so a factorisation into atoms is unique (compare two of them and cancel), and $M$ is free on $A$. An automorphism of the divisibility order fixes the minimum $1$ and permutes the atoms, which cover it. It maps the chain of elements whose only atom divisor is $p$, namely the powers of $p$, onto the chain for the image atom, preserving heights; and each element is the least upper bound of the atom powers below it. So the automorphism is induced by a permutation of $A$, and every permutation induces one. $\square$

*Failure of refinement is not sufficient.* In the submonoid of $(\mathbb N^2,+)$ generated by $(2,0),(1,1),(0,2)$ the equation $(2,0)+(0,2)=(1,1)+(1,1)$ has no refinement, and the exchange of coordinates is an automorphism.

*A rigid example.* Let $H=\langle2,3\rangle=\mathbb N\setminus\{1\}$, ordered by $a\le b$ iff $b-a\in H$. The covers of $n$ are $n+2,n+3$. An automorphism fixes $0$ and permutes $2,3$. The lower covers of $4$ and of $6$ are $\{2\}$ and $\{3,4\}$, and the upper covers of $2$ and $3$ are $\{4,5\}$ and $\{5,6\}$; an exchange of $2,3$ would fix $5$ and exchange $4,6$, which have different numbers of lower covers. So $2$ and $3$ are fixed. Then $4$ is the only element with lower covers $\{2\}$, and each $n\ge5$ is the only element with lower covers $\{n-3,n-2\}$; by induction all elements are fixed.

**Proposition P8 (a distinguished origin).** Let $M$ be a finitely generated commutative cancellative monoid with no unit but $1$. Then either the covering graph of its divisibility order has a non-identity automorphism, or every element of $M$ is definable in it. The distributed regime does not occur.

*Proof.* $M$ is generated by finitely many atoms, and $y$ covers $x$ iff $y=xa$ with $a$ an atom. By cancellation the covering graph is locally finite; it is connected, and $1$ is the only element without a lower cover, hence definable. Apply T2. $\square$

**Theorem T9 (symbolic words).** Let $\Sigma$ be a finite alphabet, $w\in\Sigma^{\mathbb Z}$, and $M_w=(\mathbb Z;\mathrm{Succ},(P_a)_{a\in\Sigma})$.
(i) $M_w$ is rigid iff $w$ has no period.
(ii) If $M_w$ is rigid, it is definable iff some finite word occurs in $w$ a finite, non-zero number of times, and distributed iff every word occurring in $w$ occurs infinitely often.

*Proof.* (i) An automorphism preserves the successor, hence is a translation; it preserves the letters iff its length is a period. (ii) An isomorphism of pointed balls preserves the centre and the successor, so $(B_R(i),i)\cong(B_R(j),j)$ iff the words $w_{i-R}\dots w_{i+R}$ and $w_{j-R}\dots w_{j+R}$ are equal. If a word occurs finitely often, so does every occurring word of odd length that contains it; hence some finite word occurs a finite non-zero number of times iff some word of odd length does. Apply T2(d). $\square$

**Corollary C9.1.** Take the Fibonacci substitution $a\to ab$, $b\to a$. On the one-sided fixed point, indexed by $\mathbb N$, every position is definable. On a two-sided word with the same finite factors, no position is definable, although the structure is rigid.

*Proof.* In the first case position $0$ is the only one without predecessor. In the second the word is aperiodic and every factor occurs infinitely often. $\square$

**Proposition P10 (the hypotheses are needed).**
(i) Local finiteness cannot be omitted from T1.
(ii) Connectivity cannot be omitted from T2.
(iii) Rigidity cannot be omitted from T1.

*Proof.* (i) Let $A$ be the disjoint union of one directed path with $n$ vertices for each $n\ge1$, and let $B$ be a copy of $A$ together with one infinite ray. Take elements $c,a,b$, copies of $A$ and of $B$, the path relation $E$ inside them, and a relation $F$ with $F(c,a)$, $F(c,b)$, $F(a,v)$ for $v$ in the copy of $A$ and $F(b,v)$ for $v$ in $B$. This structure is connected and rigid: $c$ is the only element with an $F$-successor that has $F$-successors, the sets below $a$ and below $b$ are not isomorphic, and their components are pairwise non-isomorphic directed paths and one ray. By locality (the Fagin–Stockmeyer–Vardi form of Hanf's theorem for bounded degree), $A\equiv B$. A strategy for the games between $A$ and $B$ in both directions, with $c$ fixed and $a,b$ exchanged, shows $(M,a)\equiv(M,b)$. So the distinct elements $a,b$ have the same type.
(ii) Take the disjoint union of a one-sided ray with all letters $c$ and the two-sided word of C9.1 over $\{a,b\}$. It is rigid. Every position of the ray is definable. No position of the other component is: truth at a position is determined by its ball (Gaifman), and each such ball occurs infinitely often.
(iii) In the free commutative monoid on two atoms the atoms have the same type. $\square$

## References

- [v001], [v002], [v003] — IAS-I, `../IAS-I_v001/`, `../IAS-I_v002/`, `../IAS-I_v003/`.
- [CR] *UNNS Common Refinement*, `05_UNNS/definitions/ROUTE_TRACEABILITY_EQUIVALENCE.md` (see `../SOURCES.md`).
- H. Gaifman, On local and non-local properties, in *Proceedings of the Herbrand Symposium*, North-Holland, 1982, 105–135.
- R. Fagin, L. Stockmeyer, M. Vardi, On monadic NP vs. monadic co-NP, *Information and Computation* **120** (1995), 78–92.
- D. Marker, *Model Theory: An Introduction*, Springer, 2002 (omitting types, prime and atomic models).
- C. J. Ash, J. Knight, *Computable Structures and the Hyperarithmetical Hierarchy*, Elsevier, 2000.
- N. Immerman, *Descriptive Complexity*, Springer, 1999 (transitive closure logics).
- W. Sierpiński, Sur une propriété topologique des ensembles dénombrables denses en soi, *Fund. Math.* **1** (1920), 11–16.
