# IAS-I v002 — Intrinsic Reconstruction of Arithmetic

UNNS Research Collective. 29 November 2026.

## Question

Take the reachability order of the nesting law and remove everything else: labels, magnitudes, multiplication, divisibility. What remains is an abstract ordered set $\mathcal R=(V,\prec)$. **Can the arithmetic architecture be reconstructed from these relations alone?** (v001, problem O1.)

## Principal result

**For every $k\ge2$ the bare reachability order of $G_k$ has no automorphism other than the identity** (T9).

Consequently an abstract copy of this order carries exactly one identification with the positive integers, and it also determines $k$ (T5). Each element has one integer. Divisibility, multiplication, successor, the labels of the steps, the grammar and every quantity computed from them are fixed by the order (C9.1).

No arithmetic coordinate is supplied. The proof uses the covering relation, the numbers of covers, and the fact (v001, atom theorem) that the covers are the single steps.

## Further results

1. **Connectivity for every $k$** (T1). Forgetting direction, the single steps of $G_k$ connect all integers for all $k\ge2$. This settles v001 problem O6.
2. **A translation hidden in the order** (T4). The map $x\mapsto2^kx$ is the only map that moves every state to one of its upper covers and preserves covering. It is therefore a feature of the ordered set, found without naming any integer.
3. **The order determines the law** (T5). The orders of $G_1,G_2,G_3,\dots$ are pairwise non-isomorphic.
4. **Finite neighbourhoods** (C9.3). Any two states are told apart by neighbourhoods of some finite radius. For $k=2$ the integer of each vertex is computable from the adjacency lists of an unlabelled copy of the step graph.
5. **Definability** (C9.2). Every relation on the states is definable in $L_{\omega_1\omega}$ over the order; addition and multiplication are definable in second-order logic.
6. **Two registered questions become one** (C9.4). For the graph $G$ of the nesting law, triviality of $\operatorname{Aut}(G)$ (U4.3-Cj2) and invariant recovery of the orientation (U4.5-S2c) are equivalent.
7. **The control** (P10). For $k=1$ the order is proper divisibility, and its automorphisms are all permutations of the primes. Numerical identity is lost exactly where the composite labels become redundant.
8. **First-order information** (P11–P13). Several arithmetic classes are first-order definable. When $x+1$ is prime, $4x$ is singled out among the covers of $x$ by one local condition. If the same holds for all $x$ (Conjecture C; no exception up to $3\,000\,000$), the map $x\mapsto4x$ is first-order definable.

## How the argument runs

| Step | What the order reveals | Reference |
|---|---|---|
| A | the number of upper covers of a state is the number of admissible labels | §0 |
| B | squares with the label 1 admit no arithmetic coincidences | L2 |
| C | hence one map $x\mapsto2^kx$ is compatible with covering, and automorphisms commute with it | L3, T4 |
| D | counting covers along its orbits recovers the exponent of 2 | C4.2 |
| E | commuting squares with very large labels force automorphisms to respect those labels | L7, using T1 |
| F | large labels create factors of any chosen prime, and counting covers reads its exponent | L8, T9 |

Step F proceeds prime by prime: the primes already recovered build the label $q-1$, whose ratio introduces $q$.

## Rigidity and first-order definition

Rigidity says that no two states can be exchanged. It does not say that one first-order formula picks out multiplication. The two are kept apart:

| Statement | Status |
|---|---|
| every state and relation is invariant | proved (T9) |
| definable in $L_{\omega_1\omega}$; $+,\cdot$ in second-order logic | proved (C9.2) |
| listed classes first-order definable | proved (P11) |
| $x\mapsto4x$ first-order definable ($k=2$) | follows from Conjecture C (P13) |
| divisibility or multiplication first-order definable | open (OP1) |

## The research directions of v002

| ID | Obligation | Outcome |
|---|---|---|
| R01 | recognise arithmetic classes through covering relations | partial: P11, P12; all classes invariant |
| R02 | reconstruct numerical identity from neighbourhoods | established: C9.3 (computable for $k=2$) |
| R03 | automorphism group of the bare order | determined: trivial for $k\ge2$ (T9) |
| R04 | intrinsic recovery of divisibility | invariance and second-order definition (C9.1, C9.2); first-order open |
| R05 | intrinsic recovery of multiplication and successor | same as R04 |
| R06 | rigidity against first-order definability | separated; the open part is stated (OP1, OP2) |
| R07 | comparison across $G_k$, including $k=1$ | complete: T5, T9, P10 |
| R08 | independently originated access mechanisms | open (OP5); no statement beyond the $G_k$ is made |

## Significance

Under v001, arithmetic was recovered from a relation **together with multiplication** on the states. Here the multiplication is not given. The relational level of organisation alone fixes the arithmetic placement:

$$\text{bare order of }G_k\ (k\ge2)\ \Longrightarrow\ \text{integers, labels, grammar, multiplication}$$

in the sense of unique reconstruction. For these laws the distinction between "an architecture" and "its arithmetic coordinates" closes: the coordinates are a property of the architecture. At $k=1$ it stays open as widely as possible, since the order then forgets which prime is which.

The mechanism is visible. For $k\ge2$ every step records the pair $(N,N+1)$ and none is a composite of others. Squares of commuting steps tie each large label to every state, and the factor $N+1$ introduces new primes from old ones. The additive successor, never mentioned in the order, is what carries identity from one prime to the next.

All results concern the family $G_k$. Whether access mechanisms of independent origin reveal an architecture with the same property is the next question of substance (R08).

## Relation to established theory

Rigidity, covering relations, $L_{\omega_1\omega}$-definability (Scott) and second-order categoricity are standard notions; the divisibility order and its automorphisms are classical. The statements specific to this investigation are T1 (for $k\ge3$), L2, L3, T4–T9 and C9.3–C9.4. No priority review has been made.

## Verification

Fifteen finite checks (`run_all.py`) test the degree formulas, explicit connectivity paths, both coincidence lemmas, the constructions of L7–L8 on large integers, P12, a finite range of Conjecture C, and a finite certificate of rigidity under refinement using ambient degrees: in the radius-5 neighbourhood of 1 (1,448 states) 1,306 states are individually distinguished, among them 64 of the integers up to 100 including 1–10. They are fixed by every automorphism of that neighbourhood which preserves the numbers of upper and lower covers its vertices have in the whole order. Boundary vertices carry degree information from outside the induced neighbourhood, so the certificate is not a statement about the induced neighbourhood alone. A compiled search for Conjecture C to $3\,000\,000$ is recorded separately. The theorems rest on the written proofs. All results are **PENDING** review.
