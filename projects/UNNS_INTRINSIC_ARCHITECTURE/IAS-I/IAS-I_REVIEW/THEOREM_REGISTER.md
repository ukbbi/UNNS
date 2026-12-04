# IAS-I — Unified theorem register

UNNS Research Collective. Review state of every entry: **PENDING**.

The register lists every statement of the six statement indices, in release order, under one identifier of the form `v00X ID`. The evidence column repeats what the release states about its own argument; the review route says what the reviewer has to do for that kind of evidence. Novelty is recorded separately (`NOVELTY_RECORD.md`) and is not part of the state of a statement.

## R01 — v001: Structural Identity and Access Independence

23 statements.

| Register ID | Statement | Domain | Evidence as stated | Check | Review route | State |
|---|---|---|---|---|---|---|
| v001 T1 | Same reachability order iff the grammar lies between Prim and Cl | integral-image grammars | exact proof | K03 | proof check | PENDING |
| v001 C1.1 | A composite R may be adjoined iff a word with product R is legal from den R | integral-image grammars | exact proof | K05, K06 | proof check | PENDING |
| v001 C1.2 | Restricted domain $D\mathbb Z$: iff such a word is legal from D | integral-image grammars | exact proof | K04, K06 | proof check | PENDING |
| v001 T2 | step ⇒ reach ⇒ core, value; no reversal; core and value independent | integral-image grammars | exact proof | K07, K18 | proof check | PENDING |
| v001 C2.1 | Prim, Cl, value monoid and cores are invariants of the order | integral-image grammars | exact proof | K07 | proof check | PENDING |
| v001 T3 | No ratio of $G_k$ is a product of others | $G_k$, $k\ge2$ | exact proof | K01 | proof check | PENDING |
| v001 C3.1 | One history only from h $N^{k-1}$ to $h(N+1)^k$ | $G_k$, $k\ge2$ | exact proof | K02 | proof check | PENDING |
| v001 C3.2 | atoms ⊆ Prim ⊆ P ⊆ Cl ⊆ M; $G_k$ is its own least presentation | general; $G_k$ | exact proof | K17 | proof check | PENDING |
| v001 Lemma 4.1 | Every composite of $G_2$ has positive drift at every a > 1 | $G_2$ | exact proof | K08 | proof check | PENDING |
| v001 T4 | Adjoining a composite, not already a generator, strictly raises the critical exponent | $G_2$ | conditional on ANS-I T14b and ANS-II T02 | K08 (floating point) | proof check; check of the stated hypothesis | PENDING |
| v001 C4.1 | $G_2$ is the unique minimiser of the exponent in its reachability class | $G_2$ | conditional, as T4 | - | proof check; check of the stated hypothesis | PENDING |
| v001 T5 | Common refinement iff same content; no refinement property | $G_k$, $k\ge2$ | exact proof | K10, K11 | proof check | PENDING |
| v001 C5.1 | GIG pieces are refinement classes | $G_2$ | exact proof | K10 | proof check | PENDING |
| v001 T6 | The two-sided closure relates all integers | $G_2$ | exact proof (connectivity recorded earlier) | K09 | proof check | PENDING |
| v001 C6.1 | That closure adds nothing to multiplication | $G_2$ | exact proof | - | proof check | PENDING |
| v001 T7 | Multiplication with reachability, value, step or undirected step defines addition | $G_k$, $k\ge2$ | exact proof with cited identity | K12, K13, K14 | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v001 C7.1 | Undecidability, against decidability of multiplication alone | $G_k$, $k\ge2$ | corollary of T7 and cited results | - | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v001 C7.2 | No non-identity automorphism, also with divisibility | $G_k$, $k\ge2$ | exact proof | - | proof check | PENDING |
| v001 C7.3 | Orientation definable from the undirected relation and multiplication | $G_k$, $k\ge2$ | exact proof | - | proof check | PENDING |
| v001 C7.4 | With integer states, grammar, order and value monoid determine one another | $G_k$, $k\ge2$ | exact proof | - | proof check | PENDING |
| v001 T8 | Prime permutations preserve history systems (not necessarily grammars), not abscissae | history systems of integral-image grammars | exact proof | K15 | proof check | PENDING |
| v001 C8.1 | The abstract structure fixes the placement of states; grammar-dependent quantities need the presentation | $G_k$, $k\ge2$ | exact proof | - | proof check | PENDING |
| v001 T9 | $k=1$: proper divisibility; least grammar is the primes | $G_1$ | exact proof | K16 | proof check | PENDING |

## R02 — v002: Intrinsic Reconstruction of Arithmetic

20 statements.

| Register ID | Statement | Domain | Evidence as stated | Check | Review route | State |
|---|---|---|---|---|---|---|
| v002 T1 | Single steps, direction forgotten, connect all integers | $G_k$, $k\ge2$ | exact proof | K02 | proof check | PENDING |
| v002 L2 | $r_1r_f\ne r_ar_e$ for $a,e\ge2$ | $k\ge2$ | exact proof | K03 | proof check | PENDING |
| v002 L3 | The largest label eventually admits no square with a fixed label | $k\ge2$ | exact proof | K04 | proof check | PENDING |
| v002 T4 | Only $x\mapsto2^kx$ moves each state to a cover and preserves covering | $k\ge2$ | exact proof | - | proof check | PENDING |
| v002 C4.1 | Isomorphisms intertwine these translations | $k,l\ge2$ | exact proof | - | proof check | PENDING |
| v002 C4.2 | Automorphisms preserve the exponent of 2 | $k\ge2$ | exact proof | K05, K06 | proof check | PENDING |
| v002 T5 | The orders for distinct $k$ are not isomorphic | $k\ge1$ | exact proof | K05 | proof check | PENDING |
| v002 L6 | Form of image labels once some primes are recovered | $k\ge2$ | exact proof | K07 | proof check | PENDING |
| v002 L7 | Automorphisms commute with all sufficiently large moves built on a smooth label | $k\ge2$ | exact proof | K08, K09, K10 | proof check | PENDING |
| v002 L8 | Such moves reach any smooth multiplier while avoiding chosen primes | $k\ge2$ | exact proof | K10 | proof check | PENDING |
| v002 T9 | The bare reachability order is rigid | $k\ge2$ | exact proof | K13 (finite instances, ambient degrees) | proof check | PENDING |
| v002 C9.1 | The abstract order determines integer, grammar and arithmetic | $k\ge2$ | corollary of T5, T9 | - | check of the derivation from the named result | PENDING |
| v002 C9.2 | $L_{\omega_1\omega}$ definability; second-order definability of $+,\cdot$ | $k\ge2$ | exact proof with cited theorem | - | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v002 C9.3 | Finite neighbourhoods separate states; computable numbering | $k\ge2$; $k=2$ | exact proof (no radius bound) | K13 (ambient degrees) | proof check | PENDING |
| v002 C9.4 | $\operatorname{Aut}(G)$ trivial iff orientation invariant (Cj2 ⇔ S2c) | $k\ge2$; $G$ | exact proof | - | proof check | PENDING |
| v002 P10 | $k=1$: automorphisms are the permutations of the primes | $k=1$ | exact proof | K14 | proof check | PENDING |
| v002 P11 | First-order definable arithmetic classes | $G_2$ | exact proof | K15 | proof check | PENDING |
| v002 P12 | If $x+1$ is prime, $4x$ is the only cover meeting all others | $G_2$, $x\ge4$ | exact proof | K11 | proof check | PENDING |
| v002 Conj. C | No coincidence involving the largest label below $x$ | $G_2$ | hypothesis; finite search to $3\cdot10^6$ | K12 | proof check | PENDING |
| v002 P13 | Conjecture C implies first-order definability of $x\mapsto4x$ | $G_2$ | conditional theorem | - | proof check; check of the stated hypothesis | PENDING |

## R03 — v003: Relational Definability and Arithmetic Reconstruction

19 statements.

| Register ID | Statement | Domain | Evidence as stated | Check | Review route | State |
|---|---|---|---|---|---|---|
| v003 T1 | No coincidence between the largest label and an intermediate label (Conjecture C of v002) | $G_2$ | exact proof | K01–K03 | proof check | PENDING |
| v003 L1 | Each intermediate cover shares a cover with another intermediate cover | $G_2$, $\tau(x)\ge4$ | exact proof | K04 | proof check | PENDING |
| v003 T2 | $x\mapsto4x$ and $x\mapsto(x+1)^2$ are first-order definable | $G_2$ | exact proof | K05, K06, K10 | proof check | PENDING |
| v003 C2.1 | The perfect squares are definable | $G_2$ | corollary of T2 | - | check of the derivation from the named result | PENDING |
| v003 T3 | $x\mapsto2x+1$ is definable | $G_2$ | exact proof | K07 | proof check | PENDING |
| v003 T4 | Every residue class modulo a power of 2 is definable | $G_2$ | exact proof | K08, K09 | proof check | PENDING |
| v003 C4.1 | $v_2(x)=j$, $2^j\mid x$ and primes in dyadic classes are definable | $G_2$ | corollary of T4 | - | check of the derivation from the named result | PENDING |
| v003 G0 | Locally finite, connected, rigid, one definable vertex: all vertices definable | general graphs | exact proof | - | proof check | PENDING |
| v003 C9.5 | Every integer is first-order definable; formulas computable | $G_2$ | exact proof (no size bound) | K15 (small cases) | proof check | PENDING |
| v003 C9.6 | The order is the prime model of its theory | $G_2$ | exact proof | - | proof check | PENDING |
| v003 T6 | No state is definable from the covering relation | $G_k$, $k\ge3$ | exact proof with cited theorem | K11 | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v003 T7 | Multiplication is not definable from covers; for $k=2$ nor is addition | $G_k$, $k\ge2$ | exact proof with cited theorems | K16 (step bound) | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v003 P8 | Equivalent forms of full arithmetic reconstruction | $G_2$ | exact proof with cited theorem | K12 | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v003 P9 | $C_k$ gives a definition of $2^kx$ at states with three or more labels | $G_k$, $k\ge3$ | conditional theorem | K17 | proof check; check of the stated hypothesis | PENDING |
| v003 $C_k$ | No coincidence involving the largest label | $G_k$, $k=3,4,5$ tested | hypothesis; finite search | K16; `outputs/TOPLABEL.txt` | proof check | PENDING |
| v003 B1 | The additive successor: all elements definable, no addition | control | classical | - | proof check | PENDING |
| v003 B2 | Divisibility order: prime symmetries | control | v002 P10 | - | proof check | PENDING |
| v003 B3 | Finitely many rules leave primes exchangeable | multiplicative rule sets | exact proof | K13 | proof check | PENDING |
| v003 B4 | Units and ring automorphisms give symmetries | integral domains | exact proof | K14 | proof check | PENDING |

## R04 — v004: Global Structural Accessibility

20 statements.

| Register ID | Statement | Domain | Evidence as stated | Check | Review route | State |
|---|---|---|---|---|---|---|
| v004 L0 | Pointed balls are first-order describable | locally finite structures | exact proof | - | proof check | PENDING |
| v004 T1 | Distinct elements differ at a finite radius and in type | locally finite, rigid | exact proof | K01 | proof check | PENDING |
| v004 T2 | Definable and distributed regimes: eight equivalent conditions | locally finite, connected, rigid | exact proof with cited theorems | - | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v004 C2.1 | Properties of the distributed regime | as T2 | exact proof with cited theorems | - | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v004 C2.2 | Observation metric: discrete, or a copy of $\mathbb Q$ | as T2 | exact proof with cited theorem | - | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v004 C2.3 | $\mathcal G_2$ definable, $\mathcal G_k$ ($k\ge3$) distributed | $G_k$ | corollary | K02 | check of the derivation from the named result | PENDING |
| v004 P2.4 | Bound for the radius at which an integer is unique | $G_2$ | exact proof; table by computation | K03 | re-execution; audit of the arithmetic used | PENDING |
| v004 P2.5 | Continuum many types also for $k=2$ | $G_2$ | exact proof | - | proof check | PENDING |
| v004 T3 | No formula orders an infinite set | locally finite structures | exact proof with cited theorems | - | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v004 C3.1 | Reachability and numerical order not definable from covers; equal symmetries | $G_k$, $k\ge2$ | corollary | - | check of the derivation from the named result | PENDING |
| v004 L4 | The code of the dyadic map separates integers | $\mathbb Z_{>0}$ | exact proof | K05, K06 | proof check | PENDING |
| v004 T5 | FO(DTC$^2$) over covers defines exactly the arithmetical relations | $G_2$ | exact proof | K04, K07, K08 | proof check | PENDING |
| v004 C5.1 | Arithmetic operations; theory computes true arithmetic | $G_2$ | corollary with cited theorem | - | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v004 R5.2 | Periodic orbits of every length | $\mathbb Z_{>0}$ | exact identity; survey is observation | K09, K10 | proof check | PENDING |
| v004 T6 | Definable relations in five logics | $G_k$ | exact proof with cited theorems | - | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v004 T7 | Common refinement forces freeness and interchangeable atoms | atomic commutative cancellative monoids, only unit 1 | exact proof (classical core) | K11 | proof check | PENDING |
| v004 P8 | Finitely generated monoids are never distributed | f.g. commutative cancellative monoids, only unit 1 | corollary of T2 | K11 | check of the derivation from the named result | PENDING |
| v004 T9 | Regime criterion for symbolic words | bi-infinite words | corollary of T2 | - | check of the derivation from the named result | PENDING |
| v004 C9.1 | One-sided and two-sided Fibonacci words | Fibonacci words | corollary | K12 | check of the derivation from the named result | PENDING |
| v004 P10 | Local finiteness, connectivity and rigidity are needed | general structures | counterexamples | - | proof check; direct verification of the example | PENDING |

## R05 — v005: Structural Identity and Information Geometry

20 statements.

| Register ID | Statement | Domain | Evidence as stated | Check | Review route | State |
|---|---|---|---|---|---|---|
| v005 L1 | A self-embedding with a fixed element is the identity | connected, locally finite, rigid | exact proof | - | proof check | PENDING |
| v005 T2 | Self-embeddings order the elements | as L1 | exact proof | - | proof check | PENDING |
| v005 T3 | Levels of an element: $\Pi_2$ always; $\Pi_1$ iff minimal; $\Sigma_2$ if a minimal element exists | as L1 | exact proof | K01 | proof check | PENDING |
| v005 T4 | d-$\Sigma_2$ Scott sentence and its optimality | as L1, with a minimal element | exact proof with cited theorem | - | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v005 T5 | Identity profile of rooted structures | rigid, locally finite, rooted | exact proof with cited theorem | - | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v005 P6 | Scaling is an induced embedding of the cover graph | $G_k$ | exact proof (inherited for $k=2$) | K02 | check of the derivation from the named result | PENDING |
| v005 T7 | $1$ is $\Pi_1$; every $x\ge2$ is $\Sigma_2$ and $\Pi_2$, nothing lower; Scott complexity d-$\Sigma_2$ | $G_k$, $k\ge2$ | exact proof | K03–K05 | proof check | PENDING |
| v005 C7.1 | Finite formulas attain the levels for $k=2$ and none for $k\ge3$ | $G_k$ | corollary | K06 | check of the derivation from the named result | PENDING |
| v005 T8 | Vertex-transitive scaling limit preserving $\Pi_2$ sentences | $G_k$ | exact proof with cited theorem | K07 | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v005 P9 | Scaling by 2 preserves and does not reflect reachability | $G_k$, $k\ge2$ | exact proof | K08 | proof check | PENDING |
| v005 P10 | Undirected graph: definability equals rigidity; profile if rigid | graph $G$ | exact proof; part (iii) conditional | K09 | proof check; check of the stated hypothesis | PENDING |
| v005 T11 | Observationally null scalings | $\mathcal G_k$ | exact proof | K10 | proof check | PENDING |
| v005 C11.1 | Elementary scalings into non-standard copies | $\mathcal G_k$ | exact proof with cited theorem | K11 | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v005 T12 | Definable maps stay close and are Lipschitz | distributed structures | exact proof with cited theorem | - | proof check; check of the cited external theorem and of its hypotheses | PENDING |
| v005 P13 | Conditional entropy vanishes in both regimes | rigid structures with a probability | exact proof | - | proof check | PENDING |
| v005 T14 | Paired iteration gives arithmetic on a definable orbit | any structure | exact proof | K13 | proof check | PENDING |
| v005 C14.1 | Exactly the arithmetical relations in three architectures | $\mathcal G_2$, $\langle2,3\rangle$, computable words | corollary | K12, K13, K16 | check of the derivation from the named result | PENDING |
| v005 T15 | A word with no first-order and every FO(DTC$^2$) definable position | two-sided Fibonacci word $w^\circ$ | exact proof | K17 | proof check | PENDING |
| v005 P15 | Monoids with rigid covers are rooted | f.g. commutative cancellative monoids | exact proof | K14 | proof check | PENDING |
| v005 P16 | Profiles of the Fibonacci words | Fibonacci words | exact proof | K15 | proof check | PENDING |

## R06 — v006: Intrinsic Self-Embeddings and Structural Scale

19 statements.

| Register ID | Statement | Domain | Evidence as stated | Check | Review route | State |
|---|---|---|---|---|---|---|
| v006 P1 | A self-embedding $f$ is the scaling by $f(1)$ iff its image lies in $f(1)\mathbb Z_{>0}$ | $\mathcal G_k$, $k\ge2$ | exact proof | - | proof check | PENDING |
| v006 T2 | $f(1)=(2q-1)^{k-1}$, $f(x)=q^kx$ is a self-embedding for $q\ge3$ | $\mathcal G_k$, $k\ge2$ | exact proof; counterexample to OP25 | K01 | proof check; direct verification of the example | PENDING |
| v006 T3 | $2^{\aleph_0}$ self-embeddings, one for each set of suitable squarefree states | $\mathcal G_k$, $k\ge3$ | exact proof | K02 | proof check | PENDING |
| v006 T4 | $x\sqsubseteq(2x-1)^{k-1}$ for squarefree $x\ge3$; the embedding order is not divisibility | $\mathcal G_k$, $k\ge3$ | exact proof; counterexample | K03 | proof check; direct verification of the example | PENDING |
| v006 C2.1 | The monoid of self-embeddings is left cancellative, not right cancellative, not commutative | $\mathcal G_k$, $k\ge2$ | corollary of T2 | K15 | check of the derivation from the named result | PENDING |
| v006 C3.1 | Continuum many self-embeddings with the same image of $1$, agreeing off the leaves | $\mathcal G_k$, $k\ge3$ | corollary of T3 | K16 | check of the derivation from the named result | PENDING |
| v006 L5 | The translation $x\mapsto2^kx$ is preserved at $x$ iff at $xr_a$, $a\ge2$ | upper-injective cover morphisms, $k\ge2$ | exact proof | K04 | proof check | PENDING |
| v006 L6 | Steps with labels $\ge2$ connect all states $\ge2$ | $\mathcal G_2$ | exact proof | K05 | proof check | PENDING |
| v006 T7 | The translation is preserved at every $x\ge2$ or at none | upper-injective cover morphisms, $k=2$ | exact proof | - | proof check | PENDING |
| v006 T8 | $r_lr_{p(p-2)}=r_mr_p$ forces $l=p$, $m=p(p-2)$ | odd $p\ge5$, $k=2$ | exact proof | K06, K07 | proof check | PENDING |
| v006 L9 | Labels 2 and 3 are preserved | as T7, translation preserved | exact proof | K08 | proof check | PENDING |
| v006 T10 | One preserved translation edge at $x\ge2$ forces $f(x)=cx$ on all $x\ge2$ | upper-injective cover morphisms, $k=2$ | exact proof | K09, K10 | proof check | PENDING |
| v006 C10.1 | One edge $x_0\to4x_0$ with image $y_0\to4y_0$ decides $f$ off the state 1 | as T10 | corollary | - | check of the derivation from the named result | PENDING |
| v006 T11 | Translation-preserving self-embeddings are exactly the maps $f_{c,d}$ | $\mathcal G_2$ | exact proof | K11, K12 | proof check | PENDING |
| v006 C11.1 | Smallest scale with a non-scaling map is $c=9$ | $\mathcal G_2$ | corollary | K11 | check of the derivation from the named result | PENDING |
| v006 C11.2 | The maps form a non-commutative monoid over $(\mathbb Z_{>0},\cdot)$ with finite fibres | $\mathcal G_2$ | corollary | K12 | check of the derivation from the named result | PENDING |
| v006 C11.3 | The order given by these maps is divisibility | $\mathcal G_2$ | corollary; conditional for $\sqsubseteq$ | - | proof check; check of the stated hypothesis | PENDING |
| v006 C11.4 | Second proof of rigidity | $\mathcal G_2$ | corollary | - | check of the derivation from the named result | PENDING |
| v006 F12 | Pairs $x,y$ for which no self-embedding moving the translation takes $x$ to $y$ | $\mathcal G_2$, $2\le x\le6$, $y\le30$ | finite certificate | K13 | re-execution; audit of the arithmetic used | PENDING |
