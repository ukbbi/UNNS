# IAS-I v006 — Statements and proofs

UNNS Research Collective. Review state of every result in this file: **PENDING**.

## 0. Setting and inherited results

For $k\ge2$ and $N\ge1$ put $r_N=(N+1)^k/N^{k-1}$. In the grammar $G_k$ a step with *label* $N$ takes $x\in\mathbb Z_{>0}$ to $xr_N$ and is legal when $N^{k-1}\mid x$. The **cover graph** $\mathcal G_k=(\mathbb Z_{>0},\lessdot)$ has an edge $x\lessdot y$ for every single step. The fraction $r_N$ is in lowest terms, so distinct labels give distinct values $r_N$.

A **self-embedding** of $\mathcal G_k$ is an injective map $f$ with $x\lessdot y\iff f(x)\lessdot f(y)$. Write $x\sqsubseteq y$ if some self-embedding takes $x$ to $y$ [v005, T2], and $m_c(x)=cx$.

Inherited results, all PENDING within IAS-I:

- [v001, T3, C3.1] — the covering pairs of the reachability order $\mathcal R_k$ are exactly the single steps, and the label of a step is unique.
- [v002, L2] — $r_1r_f\ne r_ar_e$ for all integers $a,e\ge2$ and $f\ge1$.
- [v002, T4] — the only map $\sigma$ with $x\lessdot\sigma x$ and with $x\lessdot y\Rightarrow\sigma x\lessdot\sigma y$ is $\sigma x=2^kx$.
- [v002, T9] — $\mathcal G_k$ has no automorphism other than the identity.
- [v005, L1] — a self-embedding of $\mathcal G_k$ with a fixed state is the identity.
- [v005, P6] — $m_c$ is a self-embedding of $\mathcal G_k$ for every $c\ge1$ (for $k=2$, [SC, Theorem 2]).

## 1. The reduction

**Proposition P1.** Let $f$ be a self-embedding of $\mathcal G_k$ and $c=f(1)$. Then $f=m_c$ if and only if $f(\mathbb Z_{>0})\subseteq c\,\mathbb Z_{>0}$.

*Proof.* One direction is clear. Suppose $f(\mathbb Z_{>0})\subseteq c\mathbb Z_{>0}$ and put $g(x)=f(x)/c$. The map $g$ is injective, and since $m_c$ preserves and reflects covers,
$$x\lessdot y\iff c\,g(x)\lessdot c\,g(y)\iff g(x)\lessdot g(y).$$
So $g$ is a self-embedding with $g(1)=1$. By [v005, L1] it is the identity. $\square$

## 2. Self-embeddings that leave the scale copy

A state is a **leaf** if it has exactly one neighbour. A state has an upper cover for every label, and label $1$ is always legal; hence a leaf has no label other than $1$ and no lower cover. A lower cover of $y$ corresponds to $d\ge2$ with $d^k\mid y$. Therefore the leaves of $\mathcal G_k$ are the $(k-1)$-free states, whose only neighbour is $2^kx$: for $k=2$ the single state $1$, for $k\ge3$ infinitely many states, among them all squarefree integers.

**Theorem T2 (the root can leave the scale copy).** Let $k\ge2$ and $q\ge3$. The map
$$f(1)=(2q-1)^{k-1},\qquad f(x)=q^kx\quad(x\ge2)$$
is a self-embedding of $\mathcal G_k$, and $f\ne m_c$ for every $c$.

*Proof.* This is the case $L=\{1\}$ of the following argument, which does not use $k\ge3$ when $x=1$. $\square$

**Theorem T3 (continuum many self-embeddings, $k\ge3$).** Let $k\ge3$, $q\ge3$, and let $\Lambda_q$ be the set of squarefree integers prime to $q(2q-1)$. For every $L\subseteq\Lambda_q$ the map
$$f_L(x)=\begin{cases}x\,(2q-1)^{k-1}&(x\in L)\\ q^kx&(x\notin L)\end{cases}$$
is a self-embedding. Distinct sets $L$ give distinct maps; hence $\mathcal G_k$ has $2^{\aleph_0}$ self-embeddings (there are no more, since only $2^{\aleph_0}$ maps $\mathbb Z_{>0}\to\mathbb Z_{>0}$ exist).

*Proof.* Put $D=2q-1$ and $y_x=xD^{k-1}$ for $x\in L$. If $x\in L$ then $2^kx$ is not squarefree, so $2^kx\notin L$.

*The edge.* $D^{k-1}\mid y_x$ and $y_x\,r_D=x(2q)^k=q^k\cdot2^kx$. So $y_x\lessdot f_L(2^kx)$.

*Injectivity.* $y_x$ is prime to $q$, hence is not a multiple of $q^k$; and $x\mapsto y_x$ is injective.

*No other upper cover of $y_x$ is a multiple of $q^k$.* Let $M^{k-1}\mid y_x$. A prime of $x$ occurs in $y_x$ exactly once ($x$ is squarefree and prime to $D$), and $k-1\ge2$; hence $M\mid D$. Now $y_xr_M=(y_x/M^{k-1})(M+1)^k$ with the first factor prime to $q$, so $q^k\mid y_xr_M$ iff $q\mid M+1$. If $M<D$ then $M\le D/3$ ($D$ is odd), so $M+1\le(2q+2)/3<q$. Hence $M=D$. (For $x=1$ the relation $M\mid D$ holds for every $k\ge2$.)

*No lower cover of $y_x$ is a multiple of $q^k$.* Let $d\ge2$ and $d^k\mid y_x$. Primes of $x$ cannot divide $d$, and comparison of exponents gives $d\mid D$ with $d<D$; so $d\le D/3<q$. The lower cover is $w=(y_x/d^k)(d-1)^{k-1}$ with $y_x/d^k$ prime to $q$. But $0<(d-1)^{k-1}<q^k$. So $q^k\nmid w$.

*No two relocated states are adjacent.* If $y_z=y_xr_M$ with $x,z\in L$, then $zM^{k-1}=x(M+1)^k$, so $(M+1)^k\mid z$, impossible for squarefree $z$.

*Conclusion.* For $x,z\notin L$ adjacency and direction are preserved and reflected by $m_{q^k}$. For $x\in L$ and $z\notin L$, $x$ and $z$ are adjacent iff $z=2^kx$, and by the above $y_x$ and $q^kz$ are adjacent iff $z=2^kx$, in the same direction. For $x,z\in L$ neither pair is adjacent. Finally $\Lambda_q$ contains all primes larger than $2q$, so it is infinite. $\square$

**Theorem T4 (the embedding order is not divisibility, $k\ge3$).** Let $k\ge3$ and let $x\ge3$ be squarefree. The map
$$f(x)=(2x-1)^{k-1},\qquad f(z)=x^{k-1}z\quad(z\ne x)$$
is a self-embedding of $\mathcal G_k$. Hence $x\sqsubseteq(2x-1)^{k-1}$ although the two integers are coprime. For example $3\sqsubseteq25$ in $\mathcal G_3$.

*Proof.* Put $D=2x-1$ and $y=D^{k-1}$; $x$ is a leaf. We have $y\,r_D=(2x)^k=x^{k-1}\cdot2^kx$, and $2^kx\ne x$. Since $y$ is prime to $x$ and $x>1$, $y$ is not a multiple of $x^{k-1}$.

*Upper covers.* $M^{k-1}\mid y$ gives $M\mid D$, and $x^{k-1}\mid y\,r_M$ iff $x^{k-1}\mid(M+1)^k$. As $x$ is squarefree this forces $x\mid M+1$. If $M<D$ then $M+1\le D/3+1<x$ (since $x>2$). Hence $M=D$.

*Lower covers.* $d\ge2$ with $d^k\mid D^{k-1}$ gives $d\mid D$, $d<D$, so $d\le D/3<x$. The lower cover is $(y/d^k)(d-1)^{k-1}$ with $y/d^k$ prime to $x$; it is a multiple of $x^{k-1}$ iff $x\mid d-1$, impossible since $0<d-1<x$.

So the only vertex of the form $x^{k-1}z$ adjacent to $y$ is $x^{k-1}\cdot2^kx$, with the correct direction. $\square$

*Remark.* The maps of T2, T3 (for $L\ne\varnothing$) and T4 are not scalings, so by P1 each of them leaves the scale copy $f(1)\,\mathbb Z_{>0}$. Those of T2 and T3 still satisfy $x\mid f(x)$ for $x\ge2$; those of T4 do not. By T4 every property of a state that is preserved by embeddings, in particular every existential one, passes from $x$ to $(2x-1)^{k-1}$.

**Corollary C2.1 (the monoid of all self-embeddings).** Let $k\ge2$ and let $\mathcal E_k$ be the set of self-embeddings of $\mathcal G_k$ with composition $(f\circ g)(x)=f(g(x))$ and neutral element $\mathrm{id}$. Compositions of self-embeddings are self-embeddings. Then:

1. $\mathcal E_k$ is left cancellative: $f\circ g=f\circ h$ implies $g=h$.
2. $\mathcal E_k$ is not right cancellative: for $q\ge3$ and $f_q$ the map of T2, $f_q\circ m_2=m_{q^k}\circ m_2$ while $f_q\ne m_{q^k}$.
3. $\mathcal E_k$ is not commutative: $f_q\circ m_2\ne m_2\circ f_q$.

*Proof.* (1) $f$ is injective. (2) The image of $m_2$ is $2\mathbb Z_{>0}$, which does not contain $1$, the only state at which $f_q$ and $m_{q^k}$ differ; so $f_q(2x)=2q^kx=m_{q^k}(2x)$ for all $x$. And $f_q(1)=(2q-1)^{k-1}\ne q^k=m_{q^k}(1)$, because $2q-1$ is prime to $q$ and $q^k>1$. (3) $(f_q\circ m_2)(1)=f_q(2)=2q^k$, while $(m_2\circ f_q)(1)=2(2q-1)^{k-1}$; these differ for the same reason. $\square$

For $k=2$ this extends C11.2, which concerns the classified submonoid, to the whole monoid of self-embeddings, and for every $k\ge2$ it shows that the composition law of nested copies is not that of multiplication, which is commutative and cancellative.

**Corollary C3.1 (the origin does not determine the embedding, $k\ge3$).** Let $k\ge3$ and $q\ge3$. The maps $f_L$ of T3 with $L\subseteq\Lambda_q\setminus\{1\}$ satisfy $f_L(1)=q^k$ and agree with $m_{q^k}$ outside $L$, in particular on every state that is not a leaf. Hence
$$\operatorname{card}\{f\in\mathcal E_k:\ f(1)=q^k\}=2^{\aleph_0}.$$

*Proof.* $\Lambda_q\setminus\{1\}$ contains all primes larger than $2q$, so it is infinite and has $2^{\aleph_0}$ subsets; distinct subsets give distinct maps (T3). The upper bound is that of T3. $\square$

This does not conflict with [v005, L1]: none of these maps has a fixed state.

## 3. The translation step

Let $f$ be a **cover morphism** of $\mathcal G_k$ ($x\lessdot y\Rightarrow f(x)\lessdot f(y)$) that is **upper-injective**: distinct upper covers of one state have distinct images. Every self-embedding is such a map. By [v001, T3, C3.1] there is a unique label $\beta(x,a)$ with
$$f(xr_a)=f(x)\,r_{\beta(x,a)}\qquad(a^{k-1}\mid x),$$
and for fixed $x$ the map $a\mapsto\beta(x,a)$ is injective. We say that $f$ **preserves the translation at $x$** if $f(2^kx)=2^kf(x)$, that is $\beta(x,1)=1$.

**Lemma L5 (propagation).** Let $k\ge2$, $a\ge2$ and $a^{k-1}\mid x$. Then $f$ preserves the translation at $x$ iff it preserves it at $xr_a$; and in that case $\beta(2^kx,a)=\beta(x,a)$.

*Proof.* The four states $x$, $2^kx$, $xr_a$, $2^kxr_a$ form a commuting square of steps. Applying $f$ along both sides,
$$r_{\beta(x,1)}\,r_{\beta(2^kx,a)}=r_{\beta(x,a)}\,r_{\beta(xr_a,1)}. \tag{S}$$
Suppose $\beta(x,1)=1$. Then $\beta(x,a)\ne1$. If also $\beta(xr_a,1)\ge2$, (S) contradicts [v002, L2]. Hence $\beta(xr_a,1)=1$, and (S) gives $\beta(2^kx,a)=\beta(x,a)$. Conversely suppose $\beta(xr_a,1)=1$ and $b=\beta(x,1)\ge2$. Here $\beta(x,a)\ne b$, so $\beta(x,a)$ is either $1$ or at least $2$. If it is at least $2$, then (S) reads $r_1r_{\beta(x,a)}=r_br_{e}$ with $e=\beta(2^kx,a)$, so [v002, L2] gives $e=1$, and then $b=\beta(x,a)$, a contradiction. If $\beta(x,a)=1$, (S) reads $r_br_{\beta(2^kx,a)}=r_1r_1$, which is impossible by [v002, L2] when $\beta(2^kx,a)\ge2$, and gives $r_b=r_1$ when $\beta(2^kx,a)=1$, contrary to $b\ge2$. Hence $b=1$. $\square$

## 4. The grammar $G_2$: connectivity without the translation

From here to the end of §6, $k=2$, $r_N=(N+1)^2/N$, and a label $N$ is legal at $x$ when $N\mid x$.

**Lemma L6.** The steps with labels $N\ge2$, direction forgotten, connect all states $x\ge2$.

*Proof.* Let $\sim$ be the equivalence relation they generate on $\{2,3,\dots\}$. A legal step from $x$ is legal from $tx$ with the same label, so $\sim$ is compatible with multiplication, and $S=\{2,3,\dots\}/\!\sim$ is a commutative semigroup. The step with label $N$ from the state $N$ gives $[N]=[N+1]^2$ for all $N\ge2$. Put $g=[2]$. Then $[3]=[4]^2=g^4$ and $g=[3]^2=g^8$. So $\{g,\dots,g^7\}$ is a cyclic group with identity $g^7$. Next $[5]=[6]^2=(g\cdot g^4)^2=g^{10}$ and $g^2=[4]=[5]^2=g^{20}$. As $g^8=g$, $g^{20}=g^6$; hence $g^2=g^6$, so $g^4$ is the identity of the group, and together with $g^7$ this shows that $g$ is the identity. Thus $g^2=g$ and $[2]=[3]=[4]=[5]=g$. Let $p\ge7$ be prime and suppose $[q]=g$ for all primes $q<p$. Then $[n]=g$ for every $n\ge2$ composed of smaller primes, and $[p]=[p+1]^2=g^2=g$. $\square$

**Theorem T7 (all or nothing).** An upper-injective cover morphism of $\mathcal G_2$ preserves the translation either at every state $x\ge2$ or at no state $x\ge2$.

*Proof.* By L5 the set of states $x\ge2$ at which it is preserved is closed under steps with labels $a\ge2$, forwards and backwards. Apply L6. $\square$

## 5. A coincidence theorem

**Theorem T8.** Let $p\ge5$ be odd and $l,m\ge1$ with
$$r_l\,r_{p(p-2)}=r_m\,r_p .$$
Then $l=p$ and $m=p(p-2)$.

*Proof.* Put $Q=(p-1)^2=p(p-2)+1$, $w=(p+1)/(l+1)$ and $w'=Q/(m+1)$. Then
$$r_l=\frac{(p+1)^2}{w(p+1-w)},\quad r_m=\frac{Q^2}{w'(Q-w')},\quad r_p=\frac{(p+1)^2}{p},\quad r_{p(p-2)}=\frac{Q^2}{p(p-2)},$$
and the equation becomes
$$w'(Q-w')=(p-2)\,w\,(p+1-w).\tag{E0}$$
Write $w=a/b$ in lowest terms. From $a(l+1)=b(p+1)$ we get $p+1=ha$ and $l+1=hb$ for an integer $h$. Here $w(p+1-w)=a^2l/b^2$, and this fraction is reduced since $b\mid l+1$. In the same way the reduced denominator of $w'(Q-w')$ is the square of the reduced denominator $b'$ of $w'$. By (E0), $b'^2\mid b^2$, so $b'\mid b$. Hence $w'=(a-j)/b$ for an integer $j$ with $c=a-j\ge1$. Substituting in (E0),
$$(p-3)\,a\,(a-b)=j\,(bQ-2a+j).\tag{E1}$$
Since $l,m\ge1$: $a\le p+1$ and $c\le bQ/2$. As $p+1<Q/2$, we have $bQ-2a+j=bQ-a-c\ge bQ/2-a>0$. So $j$ has the sign of $a-b$. If $j=0$ then $a=b=1$, whence $w=w'=1$, $l=p$ and $m=Q-1=p(p-2)$.

**Case $j<0$.** Put $i=-j\ge1$; then $a<b$ and $(p-3)a(b-a)=\varphi(i)$ with $\varphi(i)=i(bQ-2a-i)$, where $1\le i\le bQ/2-a$. The function $\varphi$ is concave, so $\varphi(i)\ge\min\{\varphi(1),\varphi(bQ/2-a)\}$. Since $(p-3)a\le(p-3)(p+1)=Q-4$,
$$\varphi(1)-(p-3)a(b-a)\ge(bQ-2a-1)-(Q-4)(b-a)=4b+(Q-6)a-1>0.$$
Also $\varphi(bQ/2-a)=(bQ/2-a)^2>b^2(Q/2-1)^2\ge b^2(p-3)^2$, while $(p-3)a(b-a)\le(p-3)b^2/4$. So $\varphi(i)>(p-3)a(b-a)$, a contradiction.

**Case $j>0$.** Then $a>b$ and $1\le j\le a-1$. Since $p\equiv-1$ and so $Q\equiv4\pmod a$, (E1) gives $a\mid j(4b+j)$. Put $n=j(4b+j)/a\ge1$. Inserting $p-3=ha-4$ and $Q=(ha-2)^2$ in (E1) and dividing by $a$ gives
$$(p-3)\,E=n-2j,\qquad E=a-b-jbh.\tag{E2}$$

- $E\ge1$. Then $n\ge2j+p-3$. Also $a>b(1+jh)\ge b(1+j)$, so $4bj<4a$, and $na=4bj+j^2<4a+ja$. Hence $2j+p-3\le n<j+4$, so $j+p<7$: $p=5$, $j=1$ and $n=4$. Then $4a=na=4b+1$, impossible.
- $E=0$. Then $n=2j$, so $4b+j=2a$. With $a=b(1+jh)$ this gives $j(2bh-1)=2b$. Since $2bh-1$ is prime to $b$, it divides $2$; hence $b=h=1$, $j=2$, $a=3$ and $p=ha-1=2$, excluded.
- $E\le-1$. Then $1\le n\le2j-(p-3)$, so $2j\ge p-2$, and $2j\ge p-1$ as $p$ is odd. If $h\ge2$ then $j\le a-1\le(p-1)/2$, so $j=(p-1)/2$, $a=(p+1)/2$ and $n\le2$. But $na=j(4b+j)\ge(p-1)(p+7)/4>p+1\ge na$. If $h=1$ then $a=p+1$ and $b=l+1\ge2$. From $n\le2j+4-a$ we get $j(4b+j)=na\le a(2j+4-a)$, that is $c^2+4bj\le4a$, while $2j\ge a-2$. For $b\ge3$ this gives $1+6(a-2)\le4a$, so $a\le5$. For $b=2$ it reads $c^2+8(a-c)\le4a$, so $4a\le8c-c^2\le16$ and $a\le4$. Both contradict $a=p+1\ge6$. $\square$

## 6. Core rigidity and classification for $\mathcal G_2$

**Lemma L9 (labels 2 and 3).** Let $f$ be an upper-injective cover morphism of $\mathcal G_2$ that preserves the translation at every $x\ge2$. Then $\beta(x,2)=2$ for every even $x$, and $\beta(x,3)=3$ for every $x$ divisible by $3$.

*Proof.* Write $A(y)=\beta(y,2)$ and $B(y)=\beta(y,3)$ where defined. By L5, $A(4y)=A(y)$ and $B(4y)=B(y)$.

*(1)* Let $4\mid x$. The labels $2,2,3,3,3,3$ are legal in this order from $x$, and $r_2^2r_3^4=4^7$. Hence $f(4^7x)=f(x)\prod r_{c_i}$, where $c_1,\dots,c_6$ are the image labels, and also $f(4^7x)=4^7f(x)$. So $\prod r_{c_i}=4^7$. No $c_i$ equals $1$, which is the image of label $1$. For $n\ge2$ the values $r_n$ increase and $r_n\ge9/2$; hence $r_{c_i}\le4^7(2/9)^5<9$, so $c_i\in\{2,\dots,6\}$. Let $n_c$ count the $c_i$ equal to $c$. The prime $7$ gives $n_6=0$; the prime $5$ gives $n_5=2n_4$; the prime $3$ gives $2n_2-n_3+2n_5=0$. With $\sum n_c=6$ this reads $3n_2+7n_4=6$. So $n_4=n_5=0$, $n_2=2$, $n_3=4$.

Every value of $A$ and of $B$ occurs among such $c_i$: $A(y)=A(4^My)$ is a first term; and if $3\mid y$, then $x=4^My/(r_2^2r_3^3)=4^My/3072$ is divisible by $4$ for large $M$, and the sixth label of the word from $x$ is $3$ at $4^My$. Hence $A,B\in\{2,3\}$.

*(2)* Let $6\mid y$. Then $A(y)\ne B(y)$. The square with labels $2,3$ at $y$ is legal, so $r_{B(y)}r_{A(yr_3)}=r_{A(y)}r_{B(yr_2)}$. As $r_2,r_3$ are multiplicatively independent, the multisets of labels agree. Since $B(y)\ne A(y)$, it follows that $B(yr_2)=B(y)$ and $A(yr_3)=A(y)$.

*(3)* Fix $t$ prime to $6$. Because of the period under multiplication by $4$, $A$ and $B$ at $y=2^e3^vt$ depend only on $(e\bmod2,v)$; write $A(e,v)$ ($v\ge0$) and $B(e,v)$ ($v\ge1$). Now $yr_3=2^{e+4}3^{v-1}t$ and $yr_2=2^{e-1}3^{v+2}t$. By (2), for $v\ge1$:
$$A(e,v-1)=A(e,v),\qquad B(e+1,v+2)=B(e,v),\qquad\{A(e,v),B(e,v)\}=\{2,3\}.$$
So $A(e,v)=a_e$ is independent of $v$ and $B(e,v)=5-a_e$; the second relation gives $a_0=a_1=a$. Thus on this fibre $A\equiv a$ and $B\equiv5-a$. In (1), two of the $c_i$ are then equal to $a$ and four to $5-a$. Hence $a=2$. $\square$

**Theorem T10 (core rigidity).** Let $f$ be an upper-injective cover morphism of $\mathcal G_2$ that preserves the translation at one state $x_0\ge2$. Then there is $c\ge1$ with $f(x)=cx$ for all $x\ge2$.

*Proof.* By T7 the translation is preserved at every $x\ge2$. Put $g(x)=f(x)/x$. We have $g(4x)=g(x)$, and by L9, $g(xr_2)=g(x)$ and $g(xr_3)=g(x)$ whenever the step is legal. For a prime $p$ let $J_p$ be the statement: $g(z)=g(zu)$ whenever $z,zu\ge2$ and the rational $u$ is composed of primes smaller than $p$.

*$J_5$.* The values $r_1=4$, $r_2=9/2$, $r_3=16/3$ generate the group $\langle2,3\rangle$; write $u=4^nr_2^{\alpha}r_3^{\gamma}$. Start from $4^Mz$ with $M$ large. Perform first the moves that raise the exponent of $3$ (steps $r_2$ if $\alpha>0$, reversed steps $r_3$ if $\gamma<0$) and then those that lower it (steps $r_3$ if $\gamma>0$, reversed steps $r_2$ if $\alpha<0$). The exponent of $3$ first increases from that of $z$ and then decreases to that of $zu$, so it stays non-negative, and it is at least $1$ before every step $r_3$ and after every reversed step $r_3$. The exponent of $2$ stays large. So every move is legal, $g$ is unchanged along the way, and the end state is $4^{M-n}zu$. With $g(4x)=g(x)$ this gives $g(z)=g(zu)$.

*Induction.* Assume $J_p$ with $p\ge5$. Let $y\ge1$, $x=py$ and $x'=(p-2)x$; then $g(x')=g(x)$, and both labels $p$ and $p(p-2)$ are legal at $x'$. We have
$$z_1=x'r_p=y(p-2)(p+1)^2,\qquad z_2=x'r_{p(p-2)}=y(p-1)^4 .$$
The ratio $z_2/z_1$ is composed of primes smaller than $p$, since $p+1$ is even with $(p+1)/2<p$. So $g(z_1)=g(z_2)$. Let $l=\beta(x',p)$ and $m=\beta(x',p(p-2))$. Then $g(z_1)=g(x')\,r_l/r_p$ and $g(z_2)=g(x')\,r_m/r_{p(p-2)}$. Hence $r_l\,r_{p(p-2)}=r_m\,r_p$, and T8 gives $l=p$. Therefore $g(z_1)=g(x')=g(py)$. If $y\ge2$, $J_p$ gives $g(z_1)=g(y)$, so $g(py)=g(y)$. If $y=1$, $J_p$ gives $g(z_1)=g(2)$, so $g(p)=g(2)$.

Now let $z\ge2$, write $z=p^ez_0$ with $p\nmid z_0$, and put $z^\ast=z_0$ if $z_0\ge2$ and $z^\ast=2$ if $z_0=1$. The two displayed conclusions give $g(z)=g(z^\ast)$. If $z,zu\ge2$ and $u$ is composed of primes up to $p$, then $(zu)^\ast/z^\ast$ is composed of primes smaller than $p$, so $J_p$ gives $g(z^\ast)=g((zu)^\ast)$ and hence $g(z)=g(zu)$. This is $J_{p'}$ for the next prime $p'$.

So $g$ is a constant $c$ on $\{2,3,\dots\}$, and $c=f(3)-f(2)$ is a positive integer. $\square$

**Corollary C10.1 (one edge decides).** If $f$ is as above with $f(x_0)=y_0$ and $f(4x_0)=4y_0$ for some $x_0\ge2$, then $x_0\mid y_0$ and $f(x)=(y_0/x_0)\,x$ for all $x\ge2$.

*Proof.* T10 gives $f(x)=cx$ on $x\ge2$, and $y_0=cx_0$. $\square$

**Theorem T11 (classification).** The self-embeddings of $\mathcal G_2$ that preserve the translation at some state $x\ge2$ are exactly the maps
$$f_{c,d}(1)=\frac{4c(d-1)}{d^2},\qquad f_{c,d}(x)=cx\quad(x\ge2),$$
with $c\ge1$, $d^2\mid4c$, and either $d=2$ or $d\ge5$. Distinct pairs $(c,d)$ give distinct maps, and $f_{c,2}=m_c$.

*Proof.* By T10, $f(x)=cx$ for $x\ge2$. The state $1$ is covered by $4$ only, so $y=f(1)$ is a lower cover of $f(4)=4c$: $y=4c(d-1)/d^2$ with $d\ge2$ and $d^2\mid4c$. For $d=2$, $y=c$ and $f=m_c$.

$d=3$: here $9\mid c$, $y=8c/9$ is divisible by $8$ and $y\,r_8=9c=f(9)$, although $1$ and $9$ are not adjacent. $d=4$: here $4\mid c$ and $y\,r_1=3c=f(3)$, although $1$ and $3$ are not adjacent. So $d=3,4$ give no embedding.

Let $d\ge5$. Then $4(d-1)<d^2$, so $y<c$; hence $y$ is not among the values $cx$ ($x\ge2$), and neither are its lower covers. Suppose an upper cover $y\,r_M$ equals $cs$ with an integer $s\ge1$ and $M\ne d-1$. Then
$$s\,d^2M=4(d-1)(M+1)^2.$$
Hence $M\mid4(d-1)$ and $d^2\mid4(M+1)^2$, so $t=2(M+1)/d$ is an integer, and $1\le t\le7$ because $M\le4(d-1)$. The equation becomes $sM=t^2(d-1)$. Since $td=2M+2$, we get $2t^2(d-1)\equiv4t-2t^2\pmod M$, so $M\mid2t(t-2)$, where $M=td/2-1$. For $t=2$, $M=d-1$, excluded. For $t=1$: $M\mid2$ and $M\ge3/2$, so $M=2$, $d=6$, and $sM=t^2(d-1)$ reads $2s=5$. For $t=3,4,5,6,7$ we need $M\mid6,16,30,48,70$ with $M\ge13/2,\,9,\,23/2,\,14,\,33/2$; the only candidates are $M=16$ ($t=4$), $15,30$ ($t=5$), $16,24,48$ ($t=6$) and $35,70$ ($t=7$), and none of them gives an integer $d=2(M+1)/t$. So the only upper cover of $y$ of the form $cs$ is $y\,r_{d-1}=4c$. Therefore $y$ is adjacent to $f(x)$, $x\ge2$, only for $x=4$, in the direction $y\lessdot4c$: $f_{c,d}$ is a self-embedding.

Finally $(d-1)/d^2=1/r_{d-1}$ for $k=2$ determines $d$, and $c=f(2)/2$. $\square$

**Corollary C11.1 (the exceptional parameters).** A scale $c$ carries a self-embedding $f_{c,d}\ne m_c$ iff $d^2\mid4c$ for some $d\ge5$. The smallest such scale is $c=9$: $f(1)=5$ and $f(x)=9x$ for $x\ge2$.

*Proof.* The first statement is T11. For $c\le8$ one has $4c\le32<36$, and $25$ divides no multiple of $4$ up to $32$. For $c=9$ the value $d=6$ qualifies. $\square$

**Corollary C11.2 (the monoid).** Let $\mathcal M$ be the set of maps of T11. It is closed under composition: for $(c',d')\ne(1,2)$,
$$f_{c,d}\circ f_{c',d'}=f_{cc',\,d'},$$
and $f_{1,2}$ is the identity. The scale $f_{c,d}\mapsto c$ is a homomorphism of $\mathcal M$ onto $(\mathbb Z_{>0},\cdot)$ with section $c\mapsto m_c$; its fibre over $c$ has $1+\operatorname{card}\{d\ge5:d^2\mid4c\}$ elements. $\mathcal M$ is not commutative, and $f\circ m_{c'}=m_{cc'}$ for every $f\in\mathcal M$ of scale $c$ and every $c'\ge2$.

*Proof.* $y'=f_{c',d'}(1)=1$ means $4c'(d'-1)=d'^2$; as $d'-1$ is prime to $d'^2$ this forces $d'=2$, $c'=1$. So $y'\ge2$, and $f_{c,d}(y')=cy'=4cc'(d'-1)/d'^2$, while on $x\ge2$ the composite is $x\mapsto cc'x$. The pair $(cc',d')$ is admissible. The rest follows; for instance $f_{9,6}\circ m_2=m_{18}$ and $m_2\circ f_{9,6}=f_{18,6}\ne m_{18}$. $\square$

**Corollary C11.3 (the order given by $\mathcal M$).** Some $f\in\mathcal M$ takes $x$ to $y$ iff $x\mid y$. Consequently, if every self-embedding of $\mathcal G_2$ preserves the translation at some state $x\ge2$, then $x\sqsubseteq y\iff x\mid y$ and $\mathcal M$ is the monoid of all self-embeddings.

*Proof.* $m_{y/x}$ gives one direction. For $x\ge2$, $f_{c,d}(x)=cx$ is a multiple of $x$; and $1$ divides everything. $\square$

**Corollary C11.4 (a second proof of rigidity for $k=2$).** $\mathcal G_2$ has no automorphism other than the identity.

*Proof.* By [v002, T4] an automorphism $g$ satisfies $g(4x)=4g(x)$. By T10, $g(x)=cx$ for $x\ge2$. The complement of $\{cx:x\ge2\}$ is $\{g(1)\}$, a single state; for $c\ge2$ it is infinite. So $c=1$ and then $g(1)=1$. $\square$

This proof uses neither the numbers of covers nor the induction of [v002, L6–T9].

## 7. Finite exclusions

**Certificate F12.** Let $x\ge1$ and $B_R(x)$ the set of states within $R$ steps of $x$, with the induced edges. A self-embedding $f$ with $f(x)=y$ and $f(4x)\ne4y$ restricts to an induced embedding of $B_R(x)$ into $\mathcal G_2$ taking $x$ to $y$ and $4x$ elsewhere than $4y$. An exhaustive search that finds no such embedding therefore excludes $f$. The table in `outputs/EXCLUSIONS.json` records, for $2\le x\le6$ and $y\le30$, the smallest radius $R\le4$ at which the search is empty. For every pair decided there with $x\nmid y$, T11 and the certificate together give $x\not\sqsubseteq y$. The table is a computation; pairs for which the search limit was reached are listed as undecided.

## References

- [v001], [v002], [v005] — earlier versions of IAS-I, in `../`.
- [SC] — UNNS-SCALE-I theory, `../SOURCES.md`.
