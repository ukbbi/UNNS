# IAS-I v005 — Statements and proofs

UNNS Research Collective. Review state of every result in this file: **PENDING**.

## 0. Setting

For $k\ge2$ let $r_N=(N+1)^k/N^{k-1}$ ($N\ge1$). A step of $G_k$ with label $N$ takes a state $x\in\mathbb Z_{>0}$ to $xr_N$ and is legal when $N^{k-1}\mid x$. Write $x\prec y$ if a non-empty sequence of legal steps leads from $x$ to $y$, $x\lessdot y$ for the covering relation of $\prec$, $\mathcal R_k=(\mathbb Z_{>0},\prec)$ and $\mathcal G_k=(\mathbb Z_{>0},\lessdot)$.

All structures have a finite relational language. $M$ is *locally finite* (connected) if its Gaifman graph is; $B_R(x)$ is the substructure induced on the elements within distance $R$ of $x$. A **self-embedding** of $M$ is an injective map $M\to M$ that preserves and reflects all relations, and $M$ is **rigid** if its only automorphism is the identity.

**Levels of formulas.** In $L_{\omega_1\omega}$: a $\Sigma_1$ formula is a countable disjunction of existential formulas, a $\Pi_1$ formula a countable conjunction of universal ones; a $\Sigma_2$ formula is a countable disjunction of formulas $\exists\bar y\,\pi$ with $\pi\in\Pi_1$, and a $\Pi_2$ formula a countable conjunction of formulas $\forall\bar y\,\sigma$ with $\sigma\in\Sigma_1$. A d-$\Sigma_2$ sentence is the conjunction of a $\Sigma_2$ and a $\Pi_2$ sentence. A formula is *computable* if its disjunctions and conjunctions are computably enumerated; *finitary* formulas are those of first-order logic. An element $x$ is $\Gamma$-*definable* if some $\Gamma$ formula without parameters holds of $x$ only. Classically, $\Sigma_1$ formulas are preserved under embeddings and $\Pi_1$ formulas are preserved from a structure to its substructures.

**Inherited inputs.**

- **v001, T3, C3.1:** the covering pairs of $\mathcal R_k$ are exactly the single legal steps.
- **v002, T1, T9:** $\mathcal G_k$ is connected, and $\mathcal R_k$ has no automorphism except the identity.
- **v003, G0, C9.5, T6:** one definable vertex makes every vertex of a connected, locally finite, rigid directed graph definable; every integer is definable in $\mathcal G_2$ by a formula computable from the integer; for $k\ge3$ no state of $\mathcal G_k$ is first-order definable.
- **v004, T1, T2, C2.1–C2.3, T5, P8, C9.1:** in a locally finite rigid structure distinct elements differ at a finite radius; a connected one is *definable* (every element definable, each with a radius at which its pointed ball occurs once) or *distributed* (none definable, every pointed ball occurring infinitely often); $\mathcal G_2$ is definable and $\mathcal G_k$, $k\ge3$, distributed; the observation ultrametric $\delta(x,y)=2^{-R(x,y)}$, $R(x,y)$ being the least radius at which the pointed balls differ; arithmetic in $\mathcal G_2$ through paired iteration; finitely generated monoids; the Fibonacci words.

These results carry the review state of their own version.

## 1. Self-embeddings and the levels of identity

Throughout this section $M$ is connected, locally finite and rigid.

**Lemma L1 (a fixed point).** A self-embedding $f$ of $M$ that fixes some element $a$ is the identity. Injectivity and preservation of the relations suffice.

*Proof.* $f$ takes adjacent elements to adjacent elements, so $f(B_R(a))\subseteq B_R(a)$ for every $R$. The ball is finite and $f$ injective, so $f(B_R(a))=B_R(a)$; hence $f$ is onto. For each relation symbol, $f$ maps the finite set of tuples of that relation within $B_R(a)$ injectively into itself, hence onto itself; so $f$ reflects the relations. Thus $f$ is an automorphism, and $f=\mathrm{id}$. $\square$

**Theorem T2 (the embedding order).** Put $x\sqsubseteq y$ if some self-embedding of $M$ takes $x$ to $y$. Then $\sqsubseteq$ is a partial order on $M$.

*Proof.* Identity and composition give reflexivity and transitivity. If $fx=y$ and $gy=x$, then $gf$ fixes $x$, so $gf=\mathrm{id}$ by L1. Hence $g$ is onto, therefore an automorphism, therefore the identity, and $y=x$. $\square$

For $x\in M$ and $R\ge0$ let $n=|B_R(x)|$. Let $E_{x,R}(z)$ say: *there are distinct $v_1,\dots,v_n$ with $v_1=z$ satisfying exactly the atomic relations that an enumeration $x=a_1,\dots,a_n$ of $B_R(x)$ satisfies.* Let $U_{x,R}(z)$ say: *there are no $n+1$ distinct elements within distance $R$ of $z$.* Distance at most $R$ is an existential condition, so $E_{x,R}$ is existential and $U_{x,R}$ universal.

**Theorem T3 (the levels of an element).** Let $x\in M$.

- (i) $E_{x,R}(z)\wedge U_{x,R}(z)$ holds iff $(B_R(z),z)\cong(B_R(x),x)$.
- (ii) $\bigwedge_R(E_{x,R}\wedge U_{x,R})$ defines $x$. Hence every element is $\Pi_2$-definable.
- (iii) $x$ is $\Pi_1$-definable iff $x$ is $\sqsubseteq$-minimal.
- (iv) $x$ is $\Sigma_1$-definable iff it is definable by a finitary existential formula; such an $x$ is $\sqsubseteq$-maximal.
- (v) If some element $b$ is $\sqsubseteq$-minimal, then every element is $\Sigma_2$-definable.
- (vi) If $M$ is definable, there is $R$ such that the finitary formula $E_{x,R}\wedge U_{x,R}$ defines $x$.

If the balls of $x$ (and of $b$) are computable, the formulas in (ii), (iii) and (v) can be chosen computable.

*Proof.* (i) If the balls are isomorphic, the witnesses exist and $|B_R(z)|=n$. Conversely, a shortest path from $x$ to $a_i$, with the tuples witnessing it, lies inside $B_R(x)$ and is copied among the $v_j$; so every $v_i$ is within distance $R$ of $z$. These are $n$ distinct elements of $B_R(z)$, which has at most $n$. So they exhaust it, and $a_i\mapsto v_i$ is an isomorphism.

(ii) By (i) the conjunction says that all pointed balls of $z$ agree with those of $x$; apply [v004, T1].

(iii) Let $\Psi_x(z)$ be the conjunction, over all finite connected pointed structures $(A,a)$ that do not embed into $M$ with $a\mapsto x$, of the universal formulas saying that no copy of $(A,a)$ sits at $z$. Thus $\Psi_x(z)$ says that every finite connected pattern around $z$ also occurs around $x$. We claim that $M\models\Psi_x(z)$ iff $z\sqsubseteq x$. If $fz=x$, compose copies with $f$. Conversely, each $B_R(z)$ then embeds into $M$ with $z\mapsto x$, and the image lies in $B_R(x)$. There are finitely many such embeddings for each $R$, and restriction takes those of radius $R+1$ to those of radius $R$. By König's lemma there is a compatible sequence; its union is a self-embedding with $z\mapsto x$, every tuple lying in some ball. Hence if $x$ is minimal, $\Psi_x$ defines $x$. Conversely, let $\pi\in\Pi_1$ define $x$ and let $fz=x$. Since $\pi$ holds of $fz$, it holds of $z$, so $z=x$. Whether $(A,a)$ embeds at $x$ is decided inside $B_{|A|}(x)$.

(iv) Some disjunct $\exists\bar y\,\theta$ of the definition holds at $x$ and already defines $x$; here $\theta$ may be a countable conjunction of quantifier-free formulas, which in finitely many variables over a finite relational language is equivalent to a single one. If $fx=y$, the formula holds at $y$, so $y=x$.

(v) *There is $R\ge d(b,x)$ such that every automorphism of the pointed ball $(B_R(b),b)$ fixes $x$.* Otherwise, for every such $R$ the automorphisms of $(B_R(b),b)$ moving $x$ form a non-empty finite set, closed under restriction to smaller radii $\ge d(b,x)$. König's lemma gives a compatible sequence, whose union is an automorphism of $M$ moving $x$. This extends the argument of [v002, C9.3]. Let $\sigma(w,z)$ say that there is a copy of $B_R(b)$ with $b$ at $w$ and $x$ at $z$. At $w=b$ such a copy lies in $B_R(b)$ and has the same size, so it is an automorphism of the ball fixing $b$; hence $z=x$. So
$$\theta_x(z)\;=\;\exists w\,\big(\Psi_b(w)\wedge\sigma(w,z)\big)$$
is a $\Sigma_2$ formula, and by (iii) it holds of $x$ only. A suitable $R$ is found by a finite search.

(vi) [v004, T2(e)] and (i). $\square$

**Theorem T4 (a Scott sentence).** If $M$ has a $\sqsubseteq$-minimal element $b$, then $M$ has a Scott sentence of complexity d-$\Sigma_2$, computable if the balls of $b$ are. If $M$ is infinite, it has no $\Sigma_2$ Scott sentence; if some element of $M$ is not $\Sigma_1$-definable, it has no $\Pi_2$ Scott sentence. When both hold, its Scott complexity is therefore exactly d-$\Sigma_2$.

*Proof.* Let $\delta_R(w,y)$ say that $y$ is within distance $R$ of $w$, and let $\Phi$ be the conjunction of
$$\exists w\,\Psi_b(w),\qquad\forall w\forall y\bigvee_R\delta_R(w,y),\qquad\forall w\Big(\Psi_b(w)\to\bigwedge_R\big(E_{b,R}(w)\wedge U_{b,R}(w)\big)\Big).$$
The first is $\Sigma_2$ and the others are $\Pi_2$. $M\models\Phi$, because $\Psi_b$ holds at $b$ only. Let $N\models\Phi$ and take $w$ with $\Psi_b(w)$. By T3(i), whose proof uses only the finiteness of $B_R(b)$, $(B_R(w),w)\cong(B_R(b),b)$ for all $R$. By König's lemma the isomorphisms can be chosen compatibly, and their union maps $M$ isomorphically onto the union of the $B_R(w)$, which is $N$ by connectivity.

A $\Sigma_2$ sentence true in $M$ has a true disjunct $\exists\bar y\,\pi$ with witnesses $\bar a$. The finite substructure on $\bar a$ (on any one element if $\bar a$ is empty) satisfies $\pi(\bar a)$, hence the sentence, and is not isomorphic to an infinite $M$. By Montalbán's theorem [Mon], a countable structure has a $\Pi_2$ Scott sentence iff every automorphism orbit is $\Sigma_1$-definable; here orbits are single elements. $\square$

**Theorem T5 (rooted structures).** Suppose $M$ has at least two elements and a **root**: an element $o$ with $o\sqsubseteq x$ for every $x$. Then:

- (i) $o$ is $\Pi_1$-definable and not $\Sigma_1$-definable;
- (ii) every $x\ne o$ is both $\Sigma_2$- and $\Pi_2$-definable, and is neither $\Sigma_1$- nor $\Pi_1$-definable;
- (iii) the Scott complexity of $M$ is exactly d-$\Sigma_2$.

*Proof.* A root is the least element of the order of T2, hence its only minimal element. (i) T3(iii). Taking $x\ne o$ and a self-embedding with $o\mapsto x$ shows that $o$ is not maximal; use T3(iv). (ii) T3(v) and T3(ii) give the two definitions. $x$ is not minimal. Let $fo=x$. If $fx=x$, then $f=\mathrm{id}$ by L1 and $x=o$; so $x\sqsubseteq fx\ne x$, and $x$ is not maximal. (iii) A rigid connected locally finite structure with two elements and a root is infinite, since a self-embedding of a finite structure is an automorphism. Apply T4. $\square$

## 2. The nesting family

**Proposition P6 (scaling).** Let $k\ge2$ and $c\ge1$. The map $m_c(x)=cx$ is an isomorphism of $\mathcal G_k$ onto its substructure induced on $c\mathbb Z_{>0}$, and it preserves labels.

*Proof.* If $y/x=r_N$ for positive integers $x,y$, then $N^{k-1}\mid x$, because $\gcd(N,N+1)=1$. So by [v001, T3, C3.1] $x\lessdot y$ iff $y/x=r_N$ for some $N$, a condition on the ratio alone. $\square$

For $k=2$ this is the scale-copy theorem of UNNS-SCALE-I [SC, Theorem 2], stated there for the undirected arithmetic graph with labels and directions.

By the same theorem on covers, the upper covers of $x=\prod p^{a_p}$ correspond to the $N$ with $N^{k-1}\mid x$ and the lower covers to the $N$ with $(N+1)^k\mid x$. So $x$ has $\prod_p(\lfloor a_p/(k-1)\rfloor+1)+\prod_p(\lfloor a_p/k\rfloor+1)-1$ neighbours, which for $k=2$ is the degree identity [SC, Lemma 0].

**Theorem T7 (the identity profile of the nesting laws).** For every $k\ge2$ the state $1$ is a root of $\mathcal G_k$. Consequently:

- (i) $1$ is $\Pi_1$-definable and not $\Sigma_1$-definable;
- (ii) every $x\ge2$ is both $\Sigma_2$- and $\Pi_2$-definable, and is neither $\Sigma_1$- nor $\Pi_1$-definable;
- (iii) $\mathcal G_k$ has Scott complexity exactly d-$\Sigma_2$;
- (iv) all the defining formulas and the Scott sentence can be chosen computable, uniformly in the state.

*Proof.* $\mathcal G_k$ is connected [v002, T1], locally finite, and rigid: an automorphism of $\mathcal G_k$ preserves the transitive closure $\prec$, and [v002, T9] applies. By P6, $m_x$ takes $1$ to $x$. Apply T3 and T5. Balls are computable, because the upper covers of $x$ are given by the finitely many $N$ with $N^{k-1}\mid x$ and the lower covers by the finitely many $N$ with $(N+1)^k\mid x$. $\square$

Explicitly: $1$ is the only state all of whose finite patterns occur around $1$; and for each $x$ there is a finite pattern $\sigma_x$ with
$$z=x\iff\exists w\,\big(\Psi_1(w)\wedge\sigma_x(w,z)\big)\iff\bigwedge_R\big(E_{x,R}(z)\wedge U_{x,R}(z)\big).$$

**Corollary C7.1 (what finite formulas attain).**

- (i) For $k=2$ the levels of T7 are attained in first-order logic. The universal formula $\forall u\forall v\,(z\lessdot u\wedge z\lessdot v\to u=v)$ defines $1$. Every $x\ge2$ is defined by a finitary formula $\exists w\,(\pi(w)\wedge\sigma_x(w,z))$, with $\pi$ that universal formula, and also by a finitary conjunction of an existential and a universal formula, both computably in $x$. No $x\ge2$ has an existential or a universal definition, and $1$ has no existential one.
- (ii) For $k\ge3$ the infinitary levels are the same as for $k=2$, and no finitary formula of any level defines any state.

*Proof.* (i) A state $z\ge2$ has the upper covers $4z$ and $(z+1)^2$, distinct since $(z-1)^2\ne0$; the state $1$ has one. So $\pi=\Psi_1$ up to equivalence, and the first form is T3(v). The second is T3(vi); by [v003, C9.5] there is a computable formula defining $x$, and the effective form of Gaifman's theorem yields from it a radius at which the ball of $x$ occurs only once. The negative statements are T7. (ii) [v003, T6] and T7. $\square$

Beyond the cover theorem, the first form uses of the inherited results only connectivity and rigidity: it is the argument of [v003, G0] with the levels recorded.

**Theorem T8 (the scaling limit).** Let $\Gamma_k=(\mathbb Q_{>0},\lessdot)$, where $q\lessdot q'$ iff $q'/q=r_N$ for some $N\ge1$.

- (i) $\Gamma_k$ is the union of an increasing chain of induced substructures isomorphic to $\mathcal G_k$.
- (ii) Every $\Pi_2$ sentence of $L_{\omega_1\omega}$ true in $\mathcal G_k$ is true in $\Gamma_k$.
- (iii) $\Gamma_k$ is connected, every element has infinitely many upper and lower covers, and the multiplications $q\mapsto cq$, $c\in\mathbb Q_{>0}$, are automorphisms. So all elements of $\Gamma_k$ are alike.
- (iv) The numbers $r_N$, $N\ge1$, generate the multiplicative group $\mathbb Q_{>0}$.

*Proof.* (i) Put $A_n=\frac1{n!}\mathbb Z_{>0}$. The map $q\mapsto n!\,q$ is an isomorphism of $A_n$, with the induced relation, onto $\mathcal G_k$, since the relation depends on ratios only (P6). The $A_n$ increase and exhaust $\mathbb Q_{>0}$. (ii) Take a conjunct $\forall\bar y\,\sigma(\bar y)$ and $\bar y$ in $\Gamma_k$. Some $A_n$ contains $\bar y$ and satisfies $\sigma(\bar y)$, and $\Sigma_1$ formulas are preserved under extensions. (iii) Connectivity passes to the union. In $\mathbb Q_{>0}$ every label is available, and distinct labels give distinct ratios. The multiplications preserve ratios. (iv) By (iii) every $q$ is joined to $1$ by a path. $\square$

For example, the $\Sigma_2$ sentence "some state has at most one upper cover" holds in $\mathcal G_2$ and fails in $\Gamma_2$.

**Proposition P9 (scaling and the order).** For every $k\ge2$ the map $m_2$ preserves $\prec$ and does not reflect it:
$$2^{k-1}\prec 3\cdot4^k,\qquad 2^{k-2}\not\prec 3\cdot 2^{2k-1}.$$
So $m_2$ is a self-embedding of $\mathcal G_k$ and not of $\mathcal R_k$.

*Proof.* A path of steps stays legal after multiplication, so $\prec$ is preserved. The label $2$ is legal at $2^{k-1}$ and gives $3^k$; the label $3$ is legal there and gives $3\cdot4^k=2\cdot(3\cdot2^{2k-1})$. From $2^{k-2}$ only the label $1$ is legal, giving $4^{k-1}$, which is smaller than the target $y=3\cdot2^{2k-1}$. Steps increase the state. For $k\ge3$ the labels legal at $4^{k-1}$ are $1,2,4$, and the results $2^{3k-2}$, $2^{k-1}3^k$ and $5^k$ all exceed $y$. For $k=2$ the state is $4$ and $y=24$: the successors are $16,18,25$; the last exceeds $24$, and since $r_N\ge4$ for $k=2$, every successor of $16$ or $18$ is at least $64$. $\square$

**Proposition P10 (the undirected graph).** Let $G$ be the undirected arithmetic graph on $\mathbb Z_{>0}$, joining $x$ and $y$ when one is a single step of $G_2$ from the other [ISH].

- (i) Every integer is first-order definable in $G$ if and only if $\mathrm{Aut}(G)$ is trivial.
- (ii) No state is $\Sigma_1$-definable in $G$, and no $x\ge2$ is $\Pi_1$-definable.
- (iii) If $\mathrm{Aut}(G)$ is trivial, then $G$ has the identity profile of T7, with $1$ defined by "at most one neighbour" and the other levels attained by finitary formulas of the two forms in C7.1(i).

*Proof.* $G$ is connected [v002, T1] and locally finite. The vertex $1$ has degree one and every $x\ge2$ has at least the two neighbours $4x$ and $(x+1)^2$. The maps $m_c$ are self-embeddings of $G$ [SC, Theorem 2]. (ii) Preservation: $\Sigma_1$ formulas pass from $x$ to $2x$, and $\Pi_1$ formulas from $x=m_x(1)$ to $1$. (i) Definable elements are fixed by all automorphisms. Conversely, if $G$ is rigid, the definable vertex $1$ makes every vertex definable [v003, G0; v004, T2]. (iii) $1$ is then a root; apply T5, then T3(v) with $\pi$ the formula "at most one neighbour", and T3(vi). $\square$

Triviality of $\mathrm{Aut}(G)$ is the open conjecture U4.3-Cj2 [U4], whose statement already notes that it would make every vertex definable. P10(i) proves that implication and its converse, and does not decide the conjecture.

## 3. Observation geometry

**Theorem T11 (observationally null scalings).** Let $k\ge2$ and let $(m_i)$ be a sequence of positive integers. Then $\delta(m_ix,x)\to0$ for every state $x$ of $\mathcal G_k$ if and only if all but finitely many $m_i$ are free of $(k-1)$-th powers $d^{k-1}>1$ and every prime divides only finitely many $m_i$. In particular, for $k=2$ only sequences that are eventually $1$ have this property.

*Proof.* *Necessity.* The state $1$ has one upper cover, so for large $i$ the state $m_i$ has one: no $N\ge2$ with $N^{k-1}\mid m_i$. For a prime $p$ the state $p^{k-2}$ also has one upper cover; if $p\mid m_i$ then $p^{k-1}\mid m_ip^{k-2}$, which gives a second. So $p\nmid m_i$ for large $i$.

*Sufficiency.* Fix $x$ and $R$. For large $i$ the number $m=m_i$ has no $(k-1)$-th power divisor and no prime factor dividing an element of $B_R(x)$. Let $z$ be such an element. If $N^{k-1}\mid mz$, then $N^{k-1}\mid z$: a prime $p\mid N$ dividing $m$ would not divide $z$, so that $p^{k-1}\mid m$; hence no prime of $N$ divides $m$. In the same way $(N+1)^k\mid mz$ implies $(N+1)^k\mid z$. Hence the covers of $mz$ are $m$ times the covers of $z$, and by induction on the radius $(B_R(mx),mx)\cong(B_R(x),x)$ through multiplication by $m$. $\square$

For $k=2$ the last assertion also follows from the boundary law of UNNS-SCALE-I [SC2, Corollary A3]: for $B>1$ the vertex $Bx$ has strictly more neighbours than $x$.

**Corollary C11.1 (elementary scalings).** Let ${}^*\mathbb N$ be an elementary extension of $(\mathbb Z_{>0};+,\cdot)$, ${}^*\mathcal G_k$ the cover graph defined in it by the same arithmetical formula, and $m\in{}^*\mathbb N$. The map $m_m:\mathcal G_k\to{}^*\mathcal G_k$ is elementary if and only if $m$ has no divisor $d^{k-1}>1$ and no standard prime divisor.

*Proof.* Necessity is the first part of the proof of T11, since "exactly one upper cover" is first-order. Sufficiency: for standard $z$ the hypotheses give $\gcd(m,z)=1$, and the divisibility fact used above is an arithmetical truth, so it holds in ${}^*\mathbb N$: $N^{k-1}\mid mz$ implies $N^{k-1}\mid z$, hence $N$ is standard, and likewise for $(N+1)^k$. A ratio $mz'/mz=z'/z$ equals $r_N$ only for standard $N$. So for standard $\bar x$ and $r$ the $r$-neighbourhood of $m\bar x$ in ${}^*\mathcal G_k$ is $m$ times that of $\bar x$ in $\mathcal G_k$, as induced structures. The two graphs are elementarily equivalent, so the local sentences of Gaifman's theorem agree. Hence $\mathcal G_k\models\varphi(\bar x)$ iff ${}^*\mathcal G_k\models\varphi(m\bar x)$. $\square$

For $k\ge3$ one may take $m$ a non-standard prime: then $x\mapsto mx$ is a second elementary copy of $\mathcal G_k$, disjoint from the first, which realises every type $\mathrm{tp}(x)$ again (compare v004, C2.1). For $k=2$ the condition forces $m=1$, as it must when every integer is definable.

**Theorem T12 (definable maps in the distributed regime).** Let $M$ be connected, locally finite, rigid and distributed.

- (i) Let $\varphi(x,y,\bar p)$ be a first-order formula such that for the given parameters $\bar p$ each $x$ has only finitely many $y$. There is $D$ such that $\varphi(x,y,\bar p)$ implies that $y$ is within distance $D$ of $x$ or of a parameter.
- (ii) Every parameter-free definable total function $f:M\to M$ is Lipschitz for $\delta$: there is $c$ with $\delta(fx,fx')\le2^c\,\delta(x,x')$. Hence $f$ extends uniquely to a Lipschitz map of the completion of $(M,\delta)$.

*Proof.* (i) By Gaifman's theorem take $r$ such that $\varphi$ is a Boolean combination of local sentences and of formulas evaluated in the $r$-neighbourhood of the free elements, and put $D=2r+1$. Suppose $\varphi(x,y,\bar p)$ holds with $y$ farther than $D$ from $x$ and from $\bar p$. The neighbourhood of $(x,y,\bar p)$ is then the disjoint union of that of $(x,\bar p)$ and $B_r(y)$. The pointed ball $(B_r(y),y)$ occurs infinitely often [v004, C2.1], so there are infinitely many $y'$ with an isomorphic ball and farther than $D$ from $x$ and $\bar p$; each satisfies $\varphi(x,y',\bar p)$, a contradiction.

(ii) Take $r$ and $D$ as in (i) without parameters, and $c=D+r$. Let $R=R(x,x')$ and suppose $R>c$. There is an isomorphism $\beta:(B_{R-1}(x),x)\to(B_{R-1}(x'),x')$. Since $d(x,fx)\le D$, the $r$-neighbourhood of $(x,fx)$ lies in $B_{R-1}(x)$, and $\beta$ maps it isomorphically onto that of $(x',\beta fx)$. So $\varphi$ holds at $(x',\beta fx)$, that is $fx'=\beta fx$. Then $\beta$ identifies the balls of radius $R-1-D$ about $fx$ and $fx'$, so $R(fx,fx')\ge R-D$ and $\delta(fx,fx')\le2^D\delta(x,x')$. If $R\le c$, then $\delta(x,x')\ge2^{-c}$ and $\delta(fx,fx')\le1$. $\square$

**Proposition P13 (identity as information).** Let $M$ be connected, locally finite and rigid, $\mu$ a probability on $M$ with all $\mu(x)>0$ and finite entropy, $X$ distributed by $\mu$, and $\pi_R X$ the isomorphism type of $(B_R(X),X)$. Put $\iota_R(x)=\log\big(\mu[x]_R/\mu(x)\big)$, where $[x]_R=\{y:\pi_Ry=\pi_Rx\}$.

- (i) For every $x$, $\iota_R(x)$ decreases to $0$; and $H(X\mid\pi_RX)=\mathbb E\,\iota_R(X)\to0$.
- (ii) $M$ is definable iff for every $x$ there is $R$ with $\iota_R(x)=0$; it is distributed iff $\iota_R(x)>0$ for all $x$ and $R$.

*Proof.* (i) The sets $[x]_R$ decrease to $\{x\}$ [v004, T1], so $\mu[x]_R\to\mu(x)$. As $0\le\iota_R(x)\le-\log\mu(x)$, which is integrable, dominated convergence applies. (ii) Since $\mu$ has full support, $\iota_R(x)=0$ iff $[x]_R=\{x\}$; use [v004, T2, C2.1]. $\square$

In both regimes, then, finite observation removes all average uncertainty about the element. The regimes differ in whether the uncertainty about an individual element ever vanishes at a finite radius.

## 4. Reconstruction through paired iteration

**FO(DTC$^2$)** is first-order logic with deterministic transitive closure on single elements and on pairs, as in [v004, §4].

**Theorem T14 (a general principle).** Let $M$ be any structure, $o\in M$ an element and $s$ a function, both definable in FO(DTC$^2$) without parameters, such that $o,so,s^2o,\dots$ are defined and pairwise distinct. Then FO(DTC$^2$) defines in $M$ the set $I=\{s^no\}$ and on it the relations $s^ao,s^bo,s^co$ with $c=a+b$ and with $c=ab$. Consequently true arithmetic is computably reducible to the FO(DTC$^2$) theory of $M$. The function $s$ need not be injective on $M$.

*Proof.* $I$ is the closure of $o$ under the step $u\to su$. For $p,q,r\in I$ let $\mathrm{Add}(p,q,r)$ say that the closure of the pair step $(u,w)\to(su,sw)$ leads from $(p,o)$ to $(r,q)$. With $p=s^ao$ and $q=s^bo$ the walk visits $(s^{a+i}o,s^io)$, and its second entry equals $q$ exactly for $i=b$. So $\mathrm{Add}$ holds iff $r=s^{a+b}o$. Let $\mathrm{Mul}(p,q,r)$ say that the closure of the step $(u,w)\to(u',sw)$, where $\mathrm{Add}(u,p,u')$, leads from $(o,o)$ to $(r,q)$. The walk visits $(s^{ia}o,s^io)$, so $\mathrm{Mul}$ holds iff $r=s^{ab}o$. Only forward steps are used. $\square$

[v004, T5] walks one coordinate backwards, which is legitimate there because $x\mapsto4x$ is injective.

**Corollary C14.1 (three architectures).** In each of the following, FO(DTC$^2$) defines exactly the arithmetical relations on the elements: (a) the cover graph $\mathcal G_2$; (b) the cover graph of the monoid $H=\langle2,3\rangle=\mathbb N\setminus\{1\}$ [v004, §6]; (c) $(\mathbb N;\mathrm{Succ},(P_a)_{a\in\Sigma})$ for a computable word over a finite alphabet.

*Proof.* In each case the relations are computable, so every definable relation is arithmetical. (a) is [v004, T5]. (c): $o=0$, $s=\mathrm{Succ}$, and every element lies in $I$. (b): the covers of $u$ are $u+2$ and $u+3$; $0$ is the only element without a lower cover. Let
$$S(u,v):\quad u\lessdot v\;\wedge\;\exists a\,\exists w\,\exists b\,(v\lessdot a\lessdot w\;\wedge\;u\lessdot b\lessdot w).$$
A path of three covers and one of two covers from $u$ to $w$ force $w-u\in[6,9]\cap[4,6]=\{6\}$, so the first path uses steps of $2$ only: $v=u+2$. Conversely $a=u+4$, $w=u+6$, $b=u+3$ are witnesses. So $s u=u+2$ is definable, and $I$ is the set of even numbers. Every element is $s^n0$ or the other upper cover of some $s^n0$, namely $2n+3$. Read $s^m0\in I$ as the number $m$. Say that $q\in I$ *represents* the element $x$ if for some $p\in I$ either $x=p$ and $\mathrm{Add}(p,p,q)$, or $x$ is the other upper cover of $p$ and $q=s^3q'$ where $\mathrm{Add}(p,p,q')$. With $p=s^n0$ these give $q=s^{2n}0$ and $q=s^{2n+3}0$, so $q$ represents $x$ iff $q=s^x0$. This relation transports every arithmetical relation to the elements. $\square$

In (b) the numbering $x\mapsto s^x0$ shows that the cover graph is rigid, since an automorphism fixes $0$, commutes with $s$ and preserves covers; so P15 applies to it. Every relation first-order definable there is definable in $(\mathbb N;+)$, so multiplication is not first-order definable.

**Theorem T15 (iteration restores identity in a distributed structure).** Let $\varphi$ be the substitution $a\to ab$, $b\to a$, put $T(p)=\varphi(p)a$ and $p_j=T^{3j}(aa)$.

- (i) The $p_j$ are palindromes of even length, and each is the centre of the next. Their limit is a two-sided word $w^\circ$ with $w^\circ_{-i}=w^\circ_{1+i}$ for all $i\ge0$, with the same finite factors as the Fibonacci word.
- (ii) In $M=(\mathbb Z;\mathrm{Succ},P_a,P_b)$ for $w^\circ$ no position is first-order definable, and every position is definable in FO(DTC$^2$).
- (iii) FO(DTC$^2$) defines in $M$ exactly the relations that are arithmetical in the integer positions.

*Proof.* (i) Writing $\tilde u$ for the reverse of $u$, one has $\widetilde{\varphi(u)a}=\varphi(\tilde u)a$ for every word $u$: it holds for the letters, and if it holds for $u$ and $v$ then $\widetilde{\varphi(uv)a}=a\,\widetilde{\varphi(v)}\,\widetilde{\varphi(u)}=\varphi(\tilde v)\,a\,\widetilde{\varphi(u)}=\varphi(\tilde v)\,\varphi(\tilde u)\,a$. So $T$ takes palindromes to palindromes. Moreover $T(xq\tilde x)=\varphi(x)\,\varphi(q)\,\varphi(\tilde x)a=\varphi(x)\,T(q)\,\widetilde{\varphi(x)}$, so $T$ keeps a central factor central. The pair (length, number of letters $a$) changes under $T$ from $(\ell,m)$ to $(\ell+m+1,\ell+1)$; modulo 2, starting at $(0,0)$, it returns after three steps. So every $p_j$ is even. The word $aa$ is the centre of $T^3(aa)=abaababaababaaba$, hence by induction each $p_j$ is the centre of $p_{j+1}$, which is longer. The word $aa$ occurs in the Fibonacci word and $T$ takes its factors to factors, since $\varphi$ fixes it and every image of a letter begins with $a$. The Fibonacci word is uniformly recurrent, so the factors of $w^\circ$ are all of its factors.

(ii) The first assertion is [v004, C9.1]. Let $\mathrm{Mid}(c)$ say that $c$ has a successor $d$ such that every pair $(u,v)$ in the closure of $(c,d)$ under the step "$u$ to its predecessor, $v$ to its successor" carries equal letters at $u$ and $v$. It holds iff $w^\circ_{c-i}=w^\circ_{c+1+i}$ for all $i\ge0$, that is iff $w^\circ$ is invariant under the reflection $n\mapsto 2c+1-n$. This holds for $c=0$. Two such $c\ne c'$ would compose to a non-zero translation preserving the letters, and $w^\circ$ is aperiodic. So $\mathrm{Mid}$ defines $0$, and every position is a fixed number of successors or predecessors away.

(iii) Apply T14 with $o=0$ and $s=\mathrm{Succ}$; then $I=\mathbb Z_{\ge0}$. A position $x<0$ is represented by the $q\in I$ for which the closure of $(x,0)$ under $(u,v)\to(su,sv)$ contains $(0,q)$, namely $q=-x$. So every arithmetical relation on positions is definable. The word $w^\circ$ is computable, which gives the converse. $\square$

All two-sided words with the factors of the Fibonacci word have the same first-order theory, by locality. Distributed identity is therefore relative to the means of access: in one and the same rigid structure $M$, first-order formulas identify no position and paired iteration identifies every one. Whether it does so for a word of this class without a centre of symmetry is open.

## 5. Other architectures

**Proposition P15 (monoids with rigid covers).** Let $M\ne\{1\}$ be a finitely generated commutative cancellative monoid with no unit but $1$ whose covering graph under divisibility is rigid. Then $1$ is a root of that graph, so T5 applies; it is defined by the universal formula "no lower cover", and every other element has a finitary definition that is a conjunction of an existential and a universal formula.

*Proof.* The graph is connected and locally finite [v004, P8]. By cancellation $y=xa$ with $a$ an atom iff $cy=(cx)a$, so each translation $x\mapsto cx$ is a self-embedding, and it takes $1$ to $c$. The graph is definable [v004, P8]; use T3(vi). $\square$

**Proposition P16 (the two Fibonacci words).** Let $w$ be the fixed point of $a\to ab$, $b\to a$, and $w'$ a two-sided word with the same finite factors; consider the structures with successor and letter predicates.

- (i) In both, the only self-embedding is the identity. So every element is $\Pi_1$-definable and $\Sigma_2$-definable, no element is $\Sigma_1$-definable, and the Scott complexity is d-$\Sigma_2$.
- (ii) In the one-sided structure every position has a finitary universal definition; in the two-sided structure no position has a finitary definition.

*Proof.* (i) A self-embedding preserves the successor, hence is a translation preserving the letters. Both words are aperiodic, and on $\mathbb N$ a translation preserving all letters would give a period; so the translation is $0$. All elements are therefore minimal: T3(iii), (v). A finitary existential formula true at a position $n$ of $w$ has witnesses inside some prefix, which recurs further on; shifting the witnesses gives a second position satisfying it. In $w'$ no position is definable [v004, C9.1]. So T3(iv) and T4 apply. (ii) Let $n$ be a position of $w$. For $m<n$ choose a factor $w_m\dots w_{m+L}$ different from $w_n\dots w_{n+L}$. The universal formula saying that $z$ is preceded by no chain of $n+1$ elements, and that none of these factors, for $m<n$, begins at $z$, holds at $n$ only. The second assertion is [v004, C9.1]. $\square$

## References

- [v001]–[v004] — IAS-I, `../IAS-I_v001/` to `../IAS-I_v004/`.
- [SC] *UNNS-SCALE-I*, theory v001. [SC2] *UNNS-SCALE-I*, theory v002 (see `../SOURCES.md`).
- [ISH] *UNNS Intrinsic–Selected Hierarchy*, v1.4. [U4] *UNNS Arithmetic Dynamics*, U4 specification v001, conjecture U4.3-Cj2.
- [Mon] A. Montalbán, A robuster Scott rank, *Proc. Amer. Math. Soc.* **143** (2015), 5427–5436.
- [AKM] R. Alvir, J. F. Knight, C. McCoy, Complexity of Scott sentences, *Fund. Math.* **251** (2020).
- C. J. Ash, J. Knight, *Computable Structures and the Hyperarithmetical Hierarchy*, Elsevier, 2000.
- H. Gaifman, On local and non-local properties, in *Proceedings of the Herbrand Symposium*, North-Holland, 1982, 105–135.
- W. Hodges, *Model Theory*, Cambridge University Press, 1993 (preservation under embeddings and unions of chains).
- N. Immerman, *Descriptive Complexity*, Springer, 1999 (transitive closure logics).
