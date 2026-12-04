# IAS-I — Open-problem catalogue

UNNS Research Collective. Every problem as listed in the problem file of its release, in release order. A problem number may recur in later releases with a sharpened statement; the latest listing of a number states its current form, and the status table of each release records what changed. Evidence for the entries is that of the release; none is reviewed yet.

## R01 — v001

| Problem | Statement | Why it matters | Known |
|---|---|---|---|
| O1 | Determine the automorphisms of the bare order $(\mathbb Z_{>0},\prec)$ of $G_2$. Does the order define divisibility? | Separates the generative and relational conceptions. If divisibility is definable, T7 yields arithmetic from one relation. | Trivial once divisibility is preserved (C7.2). |
| O2 | Is every automorphism of the all-branch graph $G$ divisibility-preserving? | Would settle U4.3-Cj2. | C7.2 reduces Cj2 to this. |
| O3 | Can the orientation be recovered from $G$ alone? (U4.5-S2c) | Intrinsic status of direction. | With multiplication: yes (C7.3). |
| O4 | Describe the set of critical exponents over the reachability class of $G_2$, including that of Cl. Is the latter finite? | How far an analytic invariant can move with the architecture fixed. | Minimum $\sigma_c$ attained only at $G_2$ (C4.1). |
| O5 | Which finite sets of composites satisfy the drift hypothesis? | Extends T4 beyond one adjoined ratio. | Every single composite does (Lemma 4.1). |
| O6 | Two-sided closure of $G_k$ for $k\ge3$. | Whether the collapse of T6 is general. | Not treated here. |
| O7 | Which integral-image grammars define the successor over multiplication? | A structural criterion for "recording arithmetic". | Yes for $G_k$, $k\ge2$; no for $G_1$, and no for the single ratio 2 (prime permutations fixing 2 preserve its relations). |
| O8 | Find two access mechanisms of independent origin that reconstruct the same non-trivial structure. | The relations of T7 share one law. | Open. |

## R02 — v002

| Problem | Statement | Why it matters | Known |
|---|---|---|---|
| OP1 | Is divisibility, or multiplication, first-order definable in $(\mathbb Z_{>0},\prec)$ for $G_k$? Does its first-order theory interpret arithmetic? Is it decidable? | Turns invariance into a first-order reconstruction. | Invariant and second-order definable (C9.1, C9.2). |
| OP2 | Prove or refute Conjecture C. | Gives a first-order definition of $x\mapsto4x$ (P13). | Holds when $x+1$ is prime (P12); no exception for $x\le3\,000\,000$. |
| OP3 | Is the graph $G$, direction forgotten, rigid? Equivalently, is its orientation invariant? (U4.3-Cj2, U4.5-S2c) | Intrinsic status of direction. | The two are equivalent (C9.4). |
| OP4 | An explicit radius $R(n)$ in C9.3. | Quantifies the cost of naming an integer from the structure. | With the ambient numbers of upper and lower covers recorded at every vertex, radius 5 fixes 1–10 (K13); no radius is certified for the induced ball alone. |
| OP5 | Find an access mechanism of independent origin and decide which of its states its order fixes. | Tests whether reconstruction belongs to more than one law (v001, O8; R08). | See below. |
| OP6 | For which integral-image grammars is the reachability order rigid? | A structural criterion for "recording arithmetic" (v001, O7). | $G_k$, $k\ge2$: rigid. $G_1$: $\operatorname{Sym}$(primes). |
| OP7 | Rigidity of the induced order on natural sub-domains (for example one ascending cone, or the integers composed of given primes). | How much of the architecture is needed for identity. | Not treated. |

## R03 — v003

| Problem | Statement | Why it matters | Known |
|---|---|---|---|
| OP1 | Is multiplication first-order definable in $(\mathbb Z_{>0},\prec)$ for $G_2$? | The decisive form of arithmetic reconstruction. | Equivalent to definability of addition, and to full interdefinability with arithmetic (P8). Not definable from covers (T7). |
| OP8 | Describe the sets $\{y:x\prec y\}$ by first-order properties. Which relations between $x$ and $y$ does unbounded reachability express? | By T7, a definition for OP1 has to use it. | Not treated. |
| OP9 | Is the successor definable from the covering relation of $G_2$? Is the addition definable from it for $k\ge3$? | Completes the picture of what covers express. | Maps found so far: $4x$, $(x+1)^2$, $2x+1$ (T2, T3). |
| OP10 | Is divisibility definable? Is there one formula for $v_p(x)=y$, and for odd $p$ and fixed $j$ one for $v_p(x)=j$? | Successor with divisibility would give OP1 (P8). | Divisibility by each $2^j$ (C4.1). |
| OP11 | Prove $C_k$ for $k\ge3$ and treat states with one or two labels. | Defines $2^kx$ for $k\ge3$. | Conditional definition (P9); no exception in the searched ranges. |
| OP12 | For $k\ge3$, is any state definable in the reachability order? | Separates the order from the covering relation. | Impossible from covers (T6). |
| OP13 | Decide the first-order theories of $(\mathbb Z_{>0},\prec)$ and of the cover graph. | Calibrates expressive strength. | The order: prime model (C9.6). The cover graph: no multiplication (T7). |
| OP14 | A bound for the size of $\varphi_n$; explicit formulas from $x\mapsto4x$, $(x+1)^2$, $2x+1$ alone for every $n$. | Quantifies the cost of describing an integer. | Computable, no bound (C9.5); explicit for 1, 2, 3, 4, 6. |
| OP15 | Choose the relation of a common-refinement system and decide which of its states it determines and describes. | The remaining proposed control. | Not treated; v001 T5 describes common refinement of histories in $G_k$. |

## R04 — v004

| Problem | Statement | Why it matters | Known |
|---|---|---|---|
| OP1 | Is multiplication first-order definable in $(\mathbb Z_{>0},\prec)$ for $G_2$? | The decisive first-order form of arithmetic reconstruction. | Definable in FO(DTC$^2$) over covers (T5); not first-order definable from covers (v003 T7). |
| OP16 | Is the set $\{4^n\}$, the map $x\mapsto4^x$, or the successor first-order definable in the order? | The ingredients of T5, one at a time. | All definable in FO(DTC$^2$). The successor with divisibility would give OP1 (v003 P8). |
| OP17 | Does transitive closure on single states, applied to definable relations, already give arithmetic? | Locates the exact logical resource. | Closure on pairs suffices (T5); closure on single states defines the set of powers of 4. |
| OP18 | Is there an analogue of T5 for $k\ge3$? Is any state definable with closure operators? | Tests whether iteration restores what is distributed. | No state is first-order definable from covers; the locality argument does not apply to closure operators. |
| OP12 | For $k\ge3$, is any state definable in the reachability order? | Decides the regime of the order. | T2 needs local finiteness, which $\prec$ lacks. |
| OP19 | Determine $\rho(n)$. Is it computable? What is its growth? | Measures how widely the identity of an integer is spread for $k=2$. | $\rho(1)=1$; computable upper bound and a table (P2.4). |
| OP20 | Describe the orbits of the dyadic map $D$: are there other cycles, and are there unbounded orbits? | A dynamical system read off from the covering relation. | Cycles of every length (R5.2); no unbounded orbit proved. |
| OP21 | What does monadic second-order logic define over $\mathcal G_2$? | Quantification over sets without pairs. | Not treated. |
| OP22 | Choose a relational structure attached to a statistical family (information geometry) and decide its regime. | The remaining proposed door. | Not treated; the relations have to be specified first. |
| OP23 | Common refinement without atomicity, with units, or for non-commutative histories. | Extends T7. | Not treated. |
| OP24 | What is the least level of computable infinitary logic that identifies every state? | Complexity of identity for $k\ge3$. | At most $\Pi_3$ (T6). |
| OP6 | A criterion for rigidity of a grammar. | Rigidity is a hypothesis of T1 and T2. | Sufficient conditions for symmetry (v003 B3, B4; T7). |
| OP8 | Describe the sets $\{y:x\prec y\}$ by first-order properties. | Needed for OP1. | Not treated. |
| OP9 | Is the successor definable from the covering relation of $\mathcal G_2$? Addition for $k\ge3$? | First-order expressiveness of covers. | Definable in FO(DTC$^2$) for $k=2$. A first-order definition of the successor would require a bound on the distance from $x$ to $x+1$ in the cover graph, up to finitely many $x$ (v003 T7(i)). |
| OP11 | Prove $C_k$ for $k\ge3$. | Defines $2^kx$ at most states. | Finite search (v003). |
| OP13 | Decide the first-order theories of $\mathcal R_2$ and $\mathcal G_2$. | Calibrates first-order strength. | The FO(DTC$^2$) theory computes true arithmetic (C5.1). |
| OP14 | Bound the size of the formula defining $n$. | Cost of describing an integer. | Computable (v003 C9.5). |

## R05 — v005

| Problem | Statement | Why it matters | Known |
|---|---|---|---|
| OP25 | Is every self-embedding of $\mathcal G_k$ a scaling? In particular, is $x\sqsubseteq y$ the same as $x\mid y$? | Determines the whole embedding order. | $x\mid y$ implies $x\sqsubseteq y$ (P6); $1$ is a root (T7). |
| OP26 | In the definable regime, is every $\sqsubseteq$-minimal element defined by a finitary universal formula? | Whether finiteness preserves optimal levels. | Yes for $1$ in $\mathcal G_2$ and in the one-sided word; in general an existential and a universal part suffice (T3(vi)). |
| OP27 | What are the self-embeddings and identity levels of the reachability order $\mathcal R_k$? | Dependence of complexity on the presentation. | Scaling by 2 is not a self-embedding (P9); T3 needs local finiteness. |
| OP28 | Do closure operators define any state of $\mathcal G_k$, $k\ge3$, or any position of a two-sided Fibonacci-factor word without centre of symmetry? | Whether iteration restores distributed identity in general. | Yes for one such word (T15). |
| OP29 | Are the limit graphs $\Gamma_k$ non-isomorphic for different $k$? | Whether the limit remembers the grammar. | Each is vertex-transitive, with generators $r_N$ of $\mathbb Q_{>0}$ (T8). |
| OP30 | For natural probabilities on the integers, at what rate does $H(X\mid\pi_RX)$ tend to zero, and does the rate separate the regimes? | A quantitative observation geometry. | The limit is zero in both regimes (P13). |
| OP22 | Choose a relational structure attached to a statistical family and relate it to a Fisher-type metric. | Joins this investigation to information geometry. | Observation metric and information profile treated (T11–P13); no statistical family yet. |
| OP1 | Is multiplication first-order definable in $(\mathbb Z_{>0},\prec)$ for $G_2$? | The decisive first-order form of arithmetic reconstruction. | Definable in FO(DTC$^2$) over covers ([v004, T5]). |
| OP6 | A criterion for rigidity of a grammar. | Rigidity is a hypothesis of T2–T5. | Sufficient conditions for symmetry ([v003]; [v004, T7]). |
| OP8 | Describe the sets $\{y:x\prec y\}$ by first-order properties. | Needed for OP1. | Not treated. |
| OP9 | Is the successor definable from the covering relation of $\mathcal G_2$ in first-order logic? Addition for $k\ge3$? | First-order expressiveness of covers. | Definable in FO(DTC$^2$) for $k=2$. |
| OP11 | Prove $C_k$ for $k\ge3$. | Defines $2^kx$ at most states. | Finite search ([v003]). |
| OP12 | For $k\ge3$, is any state definable in the reachability order? | Decides the regime of the order. | Not treated. |
| OP13 | Decide the first-order theories of $\mathcal R_2$ and $\mathcal G_2$. | Calibrates first-order strength. | The FO(DTC$^2$) theory computes true arithmetic. |
| OP14 | Bound the size of the formula defining $n$. | Cost of describing an integer. | Computable ([v003, C9.5]). |
| OP16 | Is $\{4^n\}$, the map $x\mapsto4^x$ or the successor first-order definable in the order? | Ingredients of the reconstruction. | All definable in FO(DTC$^2$). |
| OP17 | Does transitive closure on single states, applied to definable relations, give arithmetic? | Locates the logical resource. | Closure on pairs suffices (T14). |
| OP19 | Determine the radius $\rho(n)$ at which $n$ is unique. | Spread of identity for $k=2$. | Computable upper bound ([v004, P2.4]). |
| OP20 | Describe the orbits of the dyadic map. | A dynamical system read off from covers. | Cycles of every length ([v004, R5.2]). |
| OP21 | What does monadic second-order logic define over $\mathcal G_2$? | Sets without pairs. | Not treated. |
| OP23 | Common refinement without atomicity, with units, or for non-commutative histories. | Extends [v004, T7]. | Not treated. |

## R06 — v006

| Problem | Statement | Why it matters | Known |
|---|---|---|---|
| OP31 | Is there a self-embedding of $\mathcal G_2$ with $f(4x)\ne4f(x)$ for all $x\ge2$? Equivalently, is some self-embedding not of the form $f_{c,d}$? | Completes the classification for $k=2$. | Such a map preserves the translation at no $x\ge2$ (T7). Excluded for most values on $2\le x\le6$, $y\le30$ (F12). |
| OP33 | Is $x\sqsubseteq y$ the same as $x\mid y$ in $\mathcal G_2$? | Determines the embedding order for $k=2$. | $x\mid y$ implies $x\sqsubseteq y$; the converse holds for all $f_{c,d}$ (C11.3), so it follows from a negative answer to OP31. For the 107 pairs with $x\nmid y$, $2\le x\le6$, $y\le30$: $x\not\sqsubseteq y$ in 105; $(2,27)$ and $(5,8)$ undecided (F12). |
| OP32 | For $k\ge3$, describe the self-embeddings on the states divisible by a $(k-1)$-th power $d^{k-1}>1$. Is $f(x)/x$ constant there? | Separates the freedom of the leaves from that of the rest. | L5 holds. No analogue of L6 or T8 is proved. For $k=3$ the equation of T8 has no other solution for odd $p\le601$, $l<6p+60$ (computation, K14). |
| OP34 | Describe $\sqsubseteq$ on $\mathcal G_k$, $k\ge3$. | The embedding order governs which states have universal definitions [v005, T3]. | $x\mid y$ implies $x\sqsubseteq y$; also $x\sqsubseteq(2x-1)^{k-1}$ for squarefree $x\ge3$ (T4). |
| OP27 | What are the self-embeddings and identity levels of the reachability order $\mathcal R_k$? | Dependence on the presentation. | Scaling by 2 is not a self-embedding [v005, P9]. The maps of T2 preserve reachability: from $f(1)$ one step leads to $q^k2^k$. Whether they reflect it is not shown. |
| OP26 | In the definable regime, is every $\sqsubseteq$-minimal element defined by a finitary universal formula? | Whether finiteness preserves optimal levels. | As after v005. |
| OP28 | Do closure operators define any state of $\mathcal G_k$, $k\ge3$, or any position of a two-sided Fibonacci-factor word without centre of symmetry? | Iteration and distributed identity. | As after v005. |
| OP29 | Are the limit graphs of [v005, T8] non-isomorphic for different $k$? | Whether the limit remembers the grammar. | As after v005. |
| OP30 | Rate at which the conditional entropy given a ball tends to zero. | Quantitative observation geometry. | Limit zero [v005, P13]. |
| OP22 | A relational structure attached to a statistical family with a metric of Fisher type. | Information geometry. | As after v005. |
| OP1 | Is multiplication first-order definable in $(\mathbb Z_{>0},\prec)$ for $G_2$? | First-order arithmetic reconstruction. | As after v005. |
| others | OP6, OP8, OP9, OP11–OP14, OP16, OP17, OP19–OP21 and OP23, as listed in `../IAS-I_v005/OPEN_PROBLEMS.md`. |  | Not treated in v006. |

## Status changes recorded by the releases

| Release | Problem | Status |
|---|---|---|
| R03 v003 | v002 OP1 (definability of divisibility, multiplication; interpretability; decidability) | sharpened: OP1, OP8–OP10, OP13 |
| R03 v003 | v002 OP2 (Conjecture C) | proved (T1) |
| R03 v003 | v002 OP3 (rigidity of the undirected graph) | open, unchanged |
| R03 v003 | v002 OP4 (explicit radius) | open, unchanged; see also OP14 |
| R03 v003 | v002 OP5, OP6 (other access mechanisms; structural criterion for rigidity) | partly addressed by the controls B1–B4 and the principle G0; both open |
| R03 v003 | v002 OP7 (induced orders on sub-domains) | open, unchanged |
| R04 v004 | v003 OP1, OP9, OP10 | open in first-order logic; answered positively in FO(DTC$^2$) for $k=2$ |
| R04 v004 | v003 OP13 | answered for the FO(DTC$^2$) theory; first-order theories open |
| R04 v004 | v003 OP15 (common refinement) | treated for atomic and finitely generated monoids (T7, P8); see OP23 |
| R04 v004 | v003 OP8, OP11, OP12, OP14 | open, unchanged |
| R04 v004 | v002 OP4 (explicit radius) | partly addressed: computable bound and a table (P2.4); see OP19 |
| R04 v004 | v002 OP3, OP7 | open, unchanged |
| R05 v005 | v004 OP24 (least level identifying every state) | **answered** for all $k\ge2$: $\Pi_1$ for $1$, $\Sigma_2$ and $\Pi_2$ for every other state, nothing lower (T7) |
| R05 v005 | v004 OP18 (analogue of the reconstruction for $k\ge3$) | open; general principle isolated (T14); a distributed structure where it identifies everything (T15); see OP28 |
| R05 v005 | v004 OP22 (information geometry) | partly addressed (T11–P13) |
| R05 v005 | v004 OP17 | open; T14 uses closure on pairs |
| R05 v005 | v004 OP1, OP6, OP8, OP9, OP11–OP14, OP16, OP19–OP21, OP23 | open, unchanged |
| R06 v006 | v005 OP25 (is every self-embedding a scaling? is $x\sqsubseteq y$ the same as $x\mid y$?) | first question **answered negatively** for every $k\ge2$ (T2); second answered negatively for $k\ge3$ (T4); open for $k=2$ (OP33) |
| R06 v006 | v005 OP27 | open; one remark added |
| R06 v006 | v005 OP1, OP6, OP8, OP9, OP11–OP14, OP16, OP17, OP19–OP23, OP26, OP28–OP30 | open, unchanged |
| R06 v006 | v004 OP18 | open; see OP28 |
