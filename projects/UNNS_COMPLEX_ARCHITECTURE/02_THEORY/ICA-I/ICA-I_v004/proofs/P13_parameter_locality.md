# P13 — Locality with finite parameters (T48, T49)

UNNS Research Collective. Setting and notation as in P10 (v003): $\mathfrak G=(D,E)$, Gaifman distance $d$, balls $N_r(\cdot)$ finite (Fact L).

## T49a — block far-tuple lemma
For a finite tuple $\bar z=(z_1,\dots,z_m)$ write $\mathrm{tp}_q^r(\bar z)$ for the first-order type of rank $q$ of the pointed structure $(N_r(\bar z),\bar z)$, the induced substructure on the union of the balls with the $z_j$ as constants. There are finitely many such types.

**Statement.** Let $\varphi(\bar z_1,\dots,\bar z_k)$ be first-order, blocks $\bar z_j$ of lengths $m_j$. There are $r,q$ such that, whenever the blocks are pairwise more than $2r+1$ apart ($d(u,w)>2r+1$ for $u,w$ in different blocks),
$$\mathfrak G\models\varphi(\bar z_1,\dots,\bar z_k)\ \text{ depends only on }\ \bigl(\mathrm{tp}_q^r(\bar z_1),\dots,\mathrm{tp}_q^r(\bar z_k)\bigr).$$

*Proof.* Gaifman's theorem gives $\varphi$ as a Boolean combination of basic local sentences (constants of $\mathfrak G$) and $r$-local formulas $\psi(\bar z_1,\dots,\bar z_k)$ with $r$ depending on $\varphi$ only. If the blocks are pairwise $>2r+1$ apart, $N_r(\bar z_1,\dots,\bar z_k)$ is the disjoint union of the $N_r(\bar z_j)$ with no edge between different parts. By the Feferman–Vaught theorem for disjoint unions, the truth of $\psi$ is determined by the rank-$q$ types of the parts, $q$ the maximal rank of the finitely many $\psi$. ∎

P10's T38 is the case in which every block is a single element.

## T48 — oriented multiplication by $i$ is not first-order definable, even with finitely many parameters
**Statement.** $J_+=\{(x,y):y=ix\}$ is not definable in $(\mathfrak G;\bar a)$ for any finite tuple $\bar a$ of elements of $D$.

*Proof.* Suppose $\varphi(x,y;\bar a)$ defines $J_+$. Take $r,q$ from T49a with the blocks $(x,y)$ and $\bar a$. Complex conjugation $\sigma$ is an automorphism of $G_2$ (T17: it maps edges to edges, since $\bar N$ is an admissible label for $\bar x$ with multiplier $\overline{r_N}$).
Choose a positive integer $x$ such that $d(x,a_j)>2r+1$ and $d(ix,a_j)>2r+1$ for all $j$, and also $d(-ix,a_j)>2r+1$. Possible: each ball $N_{2r+1}(a_j)$ is finite, and $x\mapsto ix,-ix$ are injective, so only finitely many positive integers $x$ violate one of the conditions.
Then $\sigma$ restricts to an isomorphism of pointed structures
$$(N_r(x,ix);x,ix)\ \cong\ (N_r(x,-ix);x,-ix),$$
because $\sigma(x)=x$ and $\sigma(ix)=-ix$. So the blocks $(x,ix)$ and $(x,-ix)$ have the same type of every rank; the block $\bar a$ is the same in both tuples. Both tuples have their blocks pairwise $>2r+1$ apart. By T49a, $\varphi(x,ix;\bar a)\iff\varphi(x,-ix;\bar a)$. But $(x,ix)\in J_+$ and $(x,-ix)\notin J_+$ ($ix\ne-ix$). Contradiction. ∎

Remark. Conjugation is an automorphism of $G_2$ but not a symmetry of $(\mathfrak G;\bar a)$ when $\bar a$ is moved by it; the proof uses only that it fixes the ball around $x$ pointwise on the pointed block, which is why the parameter block needs no condition except distance. Naming $1,i$ makes $\mathrm{Aut}(G_2;1,i)$ trivial (global rigidity), yet $J_+$ stays inaccessible to first-order logic.

## T49 — consolidated parameter-robust obstruction
**Statement.** None of the following relations is first-order definable in $(\mathfrak G;\bar a)$ for any finite parameter tuple $\bar a$: (a) divisibility $x\mid y$; (b) multiplication $z=xy$; (c) addition $z=x+y$; (d) valuation comparison $v_\pi(x)\le v_\pi(y)$; (e) same dyadic component; (f) oriented quarter-turn $y=ix$ (T48).

*Proof.* Throughout, $\varphi$ is a formula with parameters $\bar a$, $r,q$ come from T49a, $\delta=2r+1$, and $F=N_\delta(\bar a)$ is finite. The parameter block is the same in all tuples compared.
(a) As in T39 (write it out: take $\kappa=\mathrm{tp}^r_q$; choose $z\in K\setminus F$, then a prime $p\notin F$ with $p\nmid z$ and $d(p,z)>\delta$, then $y\in K\cap p\mathcal D$ outside $N_\delta(p)\cup F$; each exclusion is finite and each candidate set infinite), but choose $p,z,y$ also outside $F$: every set of candidates used there is infinite and $F$ is finite. The pairs $(p,y),(p,z)$ are far from one another and from $\bar a$, with equal class pairs; the contradiction is the same.
(d) and (e): same modification of T40 and E01: choose $x\notin F$, then $y_1,y_2$ outside $N_\delta(x)\cup F$ with the required classes; all exclusions are finite. Here $r$ and $q$ depend only on $\varphi$ and the block lengths, so the choices are not circular.
(b) $\mathrm{Div}(x,z)\iff\exists y\,\mathrm{Mul}(x,y,z)$, with the same parameters.
(c) *Block proof.* Suppose $\varphi(x,y,z;\bar a)$ defines $\{z=x+y\}$. There are infinitely many states, finitely many rank-$q$ types of balls $N_r(x)$, so choose distinct $x\ne x'$ outside $F$ with $\mathrm{tp}^r_q(x)=\mathrm{tp}^r_q(x')$. Choose $y$ so that $y\ne-x$ and $y$, $x+y$ lie outside $N_\delta(x)\cup N_\delta(x')\cup F$ (finitely many exclusions for $y$, and finitely many for $x+y$ because $y\mapsto x+y$ is injective). Put $B=(y,x+y)$, a block whose two elements may be close to each other. The tuples $(x;B;\bar a)$ and $(x';B;\bar a)$ have blocks pairwise $>\delta$ apart, and equal types block by block. By T49a, $\varphi(x,y,x+y;\bar a)\iff\varphi(x',y,x+y;\bar a)$. The left side holds. The right side would say $x'+y=x+y$, hence $x'=x$. Contradiction. ∎

Comparison with v003's counting proof of T42 (P10): the block proof is shorter and needs neither the divisor bound nor the ball-size lemma, because it treats $\{y,x+y\}$ as a single block and varies the first summand between two states of the same type. The counting proof is retained in v003 as an independent argument for the parameter-free case. Both rely on Gaifman's theorem and Feferman–Vaught.

## Scope
The statements concern first-order logic over $(D,E)$ with finitely many named elements. They do not exclude definability with infinitely many parameters or in stronger logics (see P14, P15 for FO+TC and FO+DTC).
