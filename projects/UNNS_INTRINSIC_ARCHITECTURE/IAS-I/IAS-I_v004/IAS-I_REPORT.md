# IAS-I v004 — Global Structural Accessibility

UNNS Research Collective. 29 November 2026.

## Question

[v003] separated three notions for the nesting laws: that an object **is determined** by an architecture, that it **can be described** by a formula, and that the **operations** among objects can be described. v004 asks how mathematical information is distributed through the relations: **what is accessible locally, what only globally, and what depends on the language used?** The investigation has three tracks: global arithmetic accessibility (A), structural identity and logical accessibility (B), and independent doors (C).

## Principal results

**1. All of arithmetic is accessible through paired iteration** (T5, track A). In the cover graph of $G_2$, first-order logic extended by deterministic transitive closure on pairs defines exactly the arithmetical relations. In particular it defines addition, multiplication, the successor, divisibility and every valuation, and the map $x\mapsto4^x$. First-order logic over the same graph defines neither multiplication nor addition (v003). Nothing but the covering relation is used.

**2. Identity is either everywhere local or nowhere** (T2, track B). In every connected, locally finite, rigid relational structure exactly one of two things happens. Either every element is definable, and each has a finite neighbourhood found nowhere else. Or no element is definable, every finite neighbourhood recurs infinitely often, and the theory has no isolated type at all. No mixture is possible.

**3. Identity is complete in both regimes** (T1). In both cases any two elements differ at some finite radius, so each element is fixed by countably many formulas. This confirms the theorem proposed in the review of v003 and removes the need for connectivity.

**4. The nesting family realises both regimes** (C2.3). $\mathcal G_2$ is in the first: **every integer has a finite neighbourhood that occurs nowhere else**, with explicit radius bounds for small integers (P2.4). Every $\mathcal G_k$, $k\ge3$, is in the second: its theory has no prime model, continuum many countable models, and a countable model in which no element has the type of any integer. In the metric of finite observation, the integers then form a copy of the space of rational numbers (C2.2).

**5. Covers cannot order anything infinite** (T3, C3.1). No first-order formula over covers, even with parameters, orders an infinite set of states. So reachability and the numerical order are not definable from covers, and $\mathrm{Def}_{\mathrm{FO}}(\mathcal G_k)\subsetneq\mathrm{Def}_{\mathrm{FO}}(\mathcal R_k)$, although both structures have the same symmetries.

**6. Independent doors** (track C). The two regimes occur outside arithmetic: a one-sided Fibonacci word is in the first, a two-sided word with the same finite factors in the second (T9, C9.1). Common refinement in atomic commutative cancellative monoids without non-trivial units forces the factorisation to be free and the atoms to be interchangeable (T7). A rigid finitely generated commutative cancellative monoid without non-trivial units, which has a distinguished origin, has every element definable (P8). Counterexamples show which hypotheses the general theorems need (P10).

## One architecture, several languages

For the states of $G_2$ (T6):

| Language on the same states | Definable relations | Individual integers | Multiplication |
|---|---|---|---|
| first-order, covers | a proper part of the next row | all | **no** |
| first-order, reachability order | between covers and arithmetic | all | open |
| FO(DTC$^2$) over covers | **exactly the arithmetical relations** | all | **yes** |
| computable infinitary | exactly the hyperarithmetical relations | all | yes |
| $L_{\omega_1\omega}$ | every relation | all | yes |

The architecture and its symmetries are the same in every row. What changes is the resource available for assembling relations. In $L_{\omega_1\omega}$ covers and reachability define one another, as the review observed; in that logic every relation whatever is definable, so the interdefinability carries no information about the architecture. The informative steps lie below it: **between finite local description and paired iteration the whole of arithmetic appears**, and paired iteration adds nothing beyond arithmetic.

This gives an exact form to the dependence of accessibility on structure $\mathfrak M$ and language $\mathcal L$: with $\mathfrak M$ fixed, $\mathrm{Def}_{\mathcal L}(\mathfrak M)$ passes through at least four distinct values.

## Local and global identity

| Identification mechanism | $\mathcal G_2$ | $\mathcal G_k$, $k\ge3$ |
|---|---|---|
| determined by the relations | yes | yes |
| each pair separated at a finite radius | yes | yes |
| one radius separates an element from all others | **yes** | **no** |
| a finite formula defines it | yes | no |
| countably many formulas define it | yes | yes |
| its type is isolated | yes | no |
| every model of the theory contains it exactly once | yes | no |
| the theory has $2^{\aleph_0}$ types | yes | yes |

The third row is the heart of the table. **Definability is uniform separation**: for each $y$ some radius separates $x$ from $y$ in both columns, and $x$ is definable exactly when one radius serves for all $y$. The theorem T2 says that this uniformity spreads: if one element has it, all do.

## Track A

| Item | Outcome | Reference |
|---|---|---|
| uniform iteration of recovered maps | gives all arithmetic when pairs are iterated together | T5 |
| global valuation information | every valuation definable in FO(DTC$^2$) | C5.1 |
| divisibility, successor, multiplication | definable in FO(DTC$^2$); open in the first-order order | C5.1; OP1, OP16 |
| arithmetic interpretability | the structure interprets arithmetic and returns it on its own states, in FO(DTC$^2$) | T5, C5.1 |
| reachability alone | not obtained from covers; its first-order strength open | T3; OP1, OP17 |

**How T5 works.** The definable maps $4x$ and $2x+1$ and the square $(x+1)^2$ combine into one definable map $D$ that reads a state two binary digits at a time. Its sequence of symbols determines the state (L4). Iterating $4x$ alone yields the powers of 4, which carry a copy of arithmetic. A state $x$ and a number $n$ of that copy are equal exactly when their two orbits under $D$, run side by side, always show the same symbol. The one step beyond first-order logic is this side-by-side iteration.

## Logical limitations, kept apart

| Limitation | Status here |
|---|---|
| first-order non-definability | proved for multiplication (v003) and for reachability from covers (C3.1) |
| undecidability | the FO(DTC$^2$) theory of $\mathcal G_2$ computes true arithmetic (C5.1); the first-order theories of $\mathcal G_2$ and $\mathcal R_2$ are not settled |
| no complete axiomatisation | for the FO(DTC$^2$) theory: no computably axiomatised system derives exactly its true sentences (C5.1) |
| the first-order theory of the order | open; it would inherit these properties if it defined multiplication |

The arithmetic here is not introduced by axioms. It is reconstructed from the covering relation of the nesting law, and the limitations follow from that reconstruction in the stated logic.

## What the results say together

The previous versions found that the relations determine every integer. v004 shows where that information sits. For $G_2$ the identity of each integer is held in a finite region; for $k\ge3$ it is spread over the whole architecture and no finite region holds it. The operations of arithmetic are a further matter: for $G_2$ they are obtained here when two histories are followed in step, and covers alone do not give multiplication in first-order logic.

For the wider hypothesis that the Substrate has an intrinsic organisation which no single mechanism of access exhausts, these are exact instances inside specified architectures. The hypothesis itself remains a hypothesis.

## Relation to established theory

König's lemma, Gaifman's and Hanf's locality theorems, the omitting types theorem, the theory of atomic and prime models, Sierpiński's characterisation of the rationals, the non-definability of transitive closure, transitive-closure logics, computable infinitary logic, factoriality from primality of atoms, and Sturmian words are classical. T1, T2, T3, T7, T9 and the parts of T6 other than the equality with arithmetic are consequences of such results, set out here for the architectures under study. The equivalence of refinement, primality of atoms and freeness in T7 is the one recorded for affine monoids in the Common Refinement investigation [CR]; T7 adds its consequence for symmetry. The statements specific to this investigation are T5 with L4, C2.3, P2.4 and R5.2. No priority review has been made.

## Dependencies

The proofs of T1, T2, T3, T7, P8, T9 and P10 use no earlier version; T2 extends v003 G0, which showed that one definable vertex makes every vertex definable. C2.3 uses connectivity and rigidity from v002 and, for $k\ge3$, v003 T6. T5, C5.1 and the equality with arithmetic in T6 use the definitions of $4x$, $(x+1)^2$ and $2x+1$ from v003 T2 and T3, which rest on the coincidence theorem v003 T1. The cover theorem of v001 is used wherever $G_k$ appears. These inputs are themselves PENDING.

## Verification

Twelve finite checks (`run_all.py`) test neighbourhood separation, the translation of balls for $k\ge3$, the radius table, the definition of $D$ through covering formulas, the separation of codes, the index arithmetic and orbit comparison of T5, the periodic orbits, and the examples of track C. The general theorems rest on the written proofs. All results are **PENDING** review.
