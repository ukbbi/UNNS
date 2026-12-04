# IAS-I v006 — Intrinsic Self-Embeddings and Structural Scale

UNNS Research Collective. 30 November 2026.

## Question

Multiplication by $c$ places a copy of the architecture inside itself: $m_c(x)=cx$ is a self-embedding of the cover graph $\mathcal G_k$ [v005, P6]. **Are these the only self-embeddings?** Equivalently, is the structural self-similarity of the architecture exhausted by its scale copies? This is [v005, OP25].

The starting point is an exact reduction (P1), proposed in the UNNS Research Collective review of v005: for a self-embedding $f$,
$$f=m_{f(1)}\iff f(\mathbb Z_{>0})\subseteq f(1)\,\mathbb Z_{>0}.$$
So the question is whether a self-embedding anchored at $c=f(1)$ can leave the scale copy $c\,\mathbb Z_{>0}$.

## Principal results

**1. It can: the answer is no for every $k\ge2$** (T2). For every $q\ge3$ the map
$$f(1)=(2q-1)^{k-1},\qquad f(x)=q^kx\quad(x\ge2)$$
is a self-embedding and not a scaling. For $k=2$ the smallest example is
$$f(1)=5,\qquad f(x)=9x\quad(x\ge2).$$
It works because $5\lessdot36=9\cdot4$ and no other cover of $5$ is a multiple of $9$: the state $5$ plays the part of $1$ for the copy $9\,\mathbb Z_{>0}$.

**2. For $k=2$ one edge decides the whole map** (T7, T10). A self-embedding preserves the translation step $x\to4x$ either at every state $x\ge2$ or at none. If it preserves it at a single $x_0\ge2$, then there is an integer $c$ with $f(x)=cx$ for all $x\ge2$, and $c=f(x_0)/x_0$. The same holds for every map that preserves covers and keeps distinct upper covers distinct.

**3. Exact classification of the translation-preserving self-embeddings of $\mathcal G_2$** (T11). They are the maps
$$f_{c,d}(1)=\frac{4c(d-1)}{d^2},\qquad f_{c,d}(x)=cx\quad(x\ge2),\qquad d^2\mid4c,\quad d=2\text{ or }d\ge5.$$
The value $d=2$ gives the scaling $m_c$. Every other value places the root outside the scale copy. These maps form a non-commutative monoid; the scale $c$ is a homomorphism onto $(\mathbb Z_{>0},\cdot)$ with finite fibres (C11.2).

**4. For $k\ge3$ there are continuum many self-embeddings** (T3). The squarefree states are leaves, and suitable ones can be relocated independently of one another.

**5. For $k\ge3$ the embedding order is not divisibility** (T4). For squarefree $x\ge3$,
$$x\sqsubseteq(2x-1)^{k-1},$$
although the two integers are coprime. For example $3\sqsubseteq25$ in $\mathcal G_3$: every existential property of the state $3$ holds of the state $25$.

**6. The algebra of nesting is not multiplication** (C2.1, C3.1). The monoid of all self-embeddings is left cancellative, not right cancellative and not commutative, for every $k\ge2$: for instance $f\circ m_2=m_{q^k}\circ m_2$ although $f\ne m_{q^k}$, so two different copies can agree after restriction to a deeper copy. For $k\ge3$, fixing the image of the root and of every non-leaf state still leaves $2^{\aleph_0}$ self-embeddings.

## The two cases side by side

| | $k=2$ | $k\ge3$ |
|---|---|---|
| leaves (states with one neighbour) | one: the state 1 | all $(k-1)$-free states |
| self-embeddings other than scalings | yes (T2, T11) | yes (T2–T4) |
| freedom found | the image of the state 1; no other freedom among translation-preserving maps | the images of infinitely many leaves, independently |
| number of self-embeddings | countably many preserve a translation step; others not excluded (OP31) | $2^{\aleph_0}$ |
| $x\sqsubseteq y\iff x\mid y$ | open (OP33); true for translation-preserving maps (C11.3) | **false** (T4) |

## The mechanism for $k=2$

Three facts combine.

- **The translation propagates** (L5): along a step with label at least 2, a preserved translation edge stays preserved, in both directions.
- **These steps connect everything** (L6): the states $x\ge2$ form one component without using the step $x\to4x$. The proof passes to the quotient semigroup and finds that it collapses to a single idempotent.
- **A coincidence theorem** (T8): for odd $p\ge5$ the equation $r_l\,r_{p(p-2)}=r_m\,r_p$ has only the solution $l=p$, $m=p(p-2)$. The two states reached from $(p-2)x$ by these labels differ by primes smaller than $p$, so the image of the label $p$ is forced, and the factor $f(x)/x$ passes from smaller primes to $p$.

Labels 2 and 3 start the induction (L9), where a relation of length six, $r_2^2r_3^4=4^7$, has only one possible image.

## What the results say together

The architecture contains copies of itself that are not its scale copies. Self-similarity and scale are therefore distinct structural notions. For $k=2$ the difference, among maps that preserve one translation step, is exactly the placement of one state: the scale is determined by any single preserved edge, and only the root has a choice, governed by the square divisors of $4c$. For $k\ge3$ the freedom is large. The number of leaves follows the divide between the definable and the distributed regimes of [v004]: one for $k=2$, infinitely many for $k\ge3$.

T10 also gives a second proof that $\mathcal G_2$ is rigid (C11.4), from [v002, T4], without counting covers.

Finite exclusions (F12) cover the remaining possibility on a test range: for $2\le x\le6$ and $y\le30$ with $x\nmid y$, no self-embedding of $\mathcal G_2$ takes $x$ to $y$, except possibly for the two pairs $(2,27)$ and $(5,8)$, where the search limit was reached.

## Relation to established theory

Self-embeddings of relational structures and their monoids, and the preservation of existential formulas under embeddings, are classical. The arithmetic tools are elementary: a quotient semigroup, concavity and divisibility estimates for T8, and unique factorisation. The scaling maps for $k=2$ are [SC, Theorem 2]. The statements specific to this investigation are T2–T4, T7, T8 in the form used here, T10 and T11. No priority review has been made.

## Dependencies

P1 uses [v005, L1, P6]; L1 rests on the rigidity theorem [v002, T9]. T2–T4 use the cover theorem [v001, T3] and [v005, P6]. L5 uses [v002, L2]. L6 and T8 are self-contained. T10 uses L5, L6, T8 and L9 and does not use rigidity. T11 uses T10 and [v005, P6]. C11.4 uses [v002, T4] and T10. These inputs are themselves PENDING within IAS-I.

## Verification

Sixteen finite checks (`run_all.py`) test the three constructions against complete neighbourhoods and on finite induced sets, the algebraic ingredient of L5, connectivity without the translation, the coincidence theorem by a direct scan and by an exhaustive solution of one branch of its proof, the six-step word, the move sequences and induction identities of T10, the root values of T11 for $c\le1500$, the composition law, the cancellation and fibre statements, and the finite exclusions. The general theorems rest on the written proofs. All results are **PENDING** review. Independent reading is most needed for T8 and T10, on which the classification rests.
