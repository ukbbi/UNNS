# IAS-I v001 — Structural Identity and Access Independence

UNNS Research Collective. 29 November 2026. Review state of the new results: **PENDING**.

## The question

*What belongs to the door, and what belongs to the architecture beyond it?*

IAS-I answers it for one exactly treatable setting, the integral-image grammars of *Induced Structures* (labelled maps $x\to rx$, $r\in\mathbb Q$, $r>1$, legal when $rx$ is an integer), with the nesting law $G_2=\{(N+1)^2/N\}$ as the representative case. Here an access mechanism can be varied while something else is held fixed, and the question becomes: which structures are functions of what is held fixed?

## Results

**1. The control experiment, settled in general.** Adjoining a composite operation $x\mapsto Rx$ leaves reachability unchanged exactly when some word with product $R$ is legal from the denominator of $R$ (C1.1; restricted domains in C1.2). In the nesting law $\times16$ and $\times\tfrac{64}{3}$ pass; $\times24=r_2r_3$ fails on all integers, because it adds $1\to24$, and passes on $D\mathbb Z_{>0}$ exactly when $2\mid D$ or $3\mid D$.

**2. What a reachability order determines.** It determines exactly an interval of grammars, from a least one, $\operatorname{Prim}$, to a greatest one, $\operatorname{Cl}$ (T1). Two grammars generate the same order iff each lies in the other's interval. This completes the observation of *Induced Structures* that reachability does not determine ratios.

**3. Four levels of identity.** Same one-step relation, same reachability, same ancestry cores, same value monoid. The first implies the second, the second implies the last two, no implication reverses, and the last two are independent (T2). The register records for each structure the changes under which it is invariant.

**4. No nesting operation is redundant.** For $k\ge2$ no ratio of $G_k$ is a product of others (T3). Consequently the only history from $N^{k-1}$ to $(N+1)^k$ is the single step $N$, and $G_k$ is the least grammar generating its own order: on the integer states, the order determines this least grammar.

**5. Same architecture, different analytic invariant.** Adjoining to $G_2$ any composite (a product of at least two ratios, hence not already a generator) strictly raises the critical exponent (T4, which uses the analytic results recorded in ANS-I and ANS-II). Hence among all grammars with the reachability order of $G_2$, the nesting grammar is the unique one with the least exponent, $\sigma_c=1.546381\ldots$; $\times\tfrac{64}{3}$ gives about $1.549338$ and $\times16$ about $1.550994$ while reachability, cores and value monoid stay fixed.

**6. Factorisation.** Two histories with the same source and endpoint have a common refinement iff they use the same labels; the value monoid lacks refinement for every $k\ge2$, with $r_2^{k(k-1)}r_3^{k^2}=r_1^{k^2+2k-1}$ (T5).

**7. Arithmetic is recorded in the relations.** With multiplication on the states, each of reachability, the value relation, the one-step relation and the *undirected* one-step relation defines the successor or enough of it to define addition (T7). So $(\mathbb Z_{>0};\cdot,X)$ carries all of arithmetic: it is undecidable, although multiplication alone is decidable, and it has no non-trivial automorphism.

**8. Where this is lost.** The two-sided connectivity of the same moves relates all integers and carries no information (T6). For $k=1$ the least grammar is the primes, and the successor disappears (T9).

**9. Arithmetic transport.** A permutation of the primes carries the whole labelled history system of a grammar to another history system, which is an integral-image grammar only if the transported ratios satisfy the grammar conditions; Dirichlet-series exponents are not preserved (T8). For $\{2,3\}$ the exponent therefore belongs to the placement of the states in magnitude. For $G_k$ the placement is fixed by the abstract structure, while quantities that also depend on the grammar require the presentation to be specified (C8.1).

## Answers to the four opening questions

| Question | Answer in this setting |
|---|---|
| When do different access mechanisms reveal the same structure? | For reachability: exactly when the second grammar lies in $[\operatorname{Prim},\operatorname{Cl}]$ of the first (T1). Three other notions of sameness are strictly ordered or independent (T2). |
| What distinguishes intrinsic from access-dependent properties? | A test: a property is intrinsic at a level if it is constant on the classes of that level. Cores and value monoid pass at the reachability level; history counts, merger dichotomy and critical exponent do not (T2, T4). |
| Which relationships survive replacement of the arithmetic grammar? | T1, T2 and T8 hold for every integral-image grammar. T3 and T7 use the form of $G_k$ with $k\ge2$ and fail at $k=1$. |
| Can aspects of the architecture be reconstructed from several representations? | Yes. The successor, hence addition, is recovered from four different relations of $G_k$ over multiplication (T7); on integer states, the least grammar is recovered from reachability alone (T1, T3). The four relations come from the same law, so this is reconstruction from different descriptions, not from independent sources. |

## Significance for the three working hypotheses

The generative conception (a grammar) and the relational conception (an order or adjacency on states) are *interdefinable* in this sector once multiplication is available: on integer states neither carries information the other lacks about the least grammar and its arithmetic (C7.4). A test that separates them must therefore withdraw multiplication. This gives a sharp next question: **what does the reachability order of $G_2$ determine on a bare set?** If the order alone recovers divisibility, then T7 gives all of arithmetic from a single relation. If it has non-trivial automorphisms, multiplication is a genuinely additional construction (open problem O1).

The results also separate two kinds of "door". Re-presentation (changing the generators, keeping the order) leaves cores and values fixed and moves the analytic invariant. Arithmetic transport (renaming primes) leaves the entire combinatorial history system fixed and moves the analytic invariant too. A critical exponent is therefore a joint property of a grammar and of the magnitudes of the states: the abstract multiplicative-relational structure of $G_k$ fixes the magnitudes and singles out the least grammar, and the exponent is that of whichever grammar is specified.

## Relation to established mathematics

The least generating relation of T1 is the transitive-reduction construction (Aho–Garey–Ullman 1972) for an infinite, dilation-invariant order. Integral-image grammars are vector addition systems on prime-exponent vectors (Karp–Miller 1969), closely related to FRACTRAN (Conway). T5(i) is the classical fact that atoms of a refinement matrix behave as primes. T7 uses J. Robinson's 1949 definability of addition from multiplication and successor; the decidability of multiplication alone is due to Skolem and Mostowski. The series evaluation in T8 is Bohr's correspondence between Dirichlet and power series. Priority of T3, T4 and T7 for these grammars has not been reviewed.

## Scope

The statements concern integral-image grammars, and $G_k$ where stated. T4 depends on ANS-I and ANS-II as recorded there. Nothing here identifies the Substrate with this sector.
