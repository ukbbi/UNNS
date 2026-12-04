# IAS-I v005 — Structural Identity and Information Geometry

UNNS Research Collective. 29 November 2026.

## Question

[v004] showed that the identity of an element in a rigid, locally finite architecture is held either in one finite neighbourhood or only in the totality of the relations. v005 asks four further questions. **How complex is the identity of an element? What does finite observation preserve? Which resources reconstruct identity? Which of these properties persist across independently specified architectures?** The theme is observation, reconstruction and representation independence.

## Principal results

**1. The identity of every state of every nesting law is classified exactly** (T7). For every $k\ge2$ the state $1$ of the cover graph $\mathcal G_k$ embeds into every state, and consequently:

| State | Universal ($\Pi_1$) | Existential ($\Sigma_1$) | $\Sigma_2$ | $\Pi_2$ |
|---|---|---|---|---|
| $1$ | **yes** | no | yes | yes |
| every $x\ge2$ | no | no | **yes** | **yes** |

The formulas are computable infinitary ones. The Scott complexity of $\mathcal G_k$, the simplest kind of sentence that characterises it among countable structures, is exactly d-$\Sigma_2$. This resolves the question left open as [v004, OP24]: the bound $\Pi_3$ improves to computable $\Pi_2$, as the review proposed, and $\Pi_2$ cannot be lowered. None of this depends on $k$.

**2. The two regimes differ in whether finite formulas attain these levels** (C7.1). For $k=2$ every level is attained by a first-order formula; "at most one upper cover" defines $1$. For $k\ge3$ the infinitary levels are the same and no first-order formula defines any state.

**3. A general order on rigid architectures** (T2–T5). In every connected, locally finite, rigid structure, self-embeddings order the elements. Its minimal elements are exactly those defined by universal infinitary formulas; one minimal element makes every element $\Sigma_2$; and a root, an element embeddable everywhere, fixes the whole profile of result 1.

**4. Rescaling the architecture** (T8, P9). Multiplication by $c$ embeds $\mathcal G_k$ into itself. The union of the resulting enlargements is a vertex-transitive graph $\Gamma_k$ on the positive rationals: it satisfies every $\Pi_2$ sentence true of $\mathcal G_k$, and all its elements are alike. Multiplication by 2 preserves reachability but does not reflect it: it is a self-embedding of the covering presentation and not of the order.

**5. Observation geometry** (T11–P13). In the metric of finite observation, $m_ix$ approaches $x$ for every $x$ exactly when the factors $m_i$ eventually carry no $(k-1)$-th power and avoid each fixed prime. For $k\ge3$ there are such non-trivial sequences; for $k=2$ there are none. In every distributed architecture (connected, locally finite, rigid), each parameter-free definable map is Lipschitz and extends to the completion. For a probability of finite entropy giving every element positive mass, finite observation removes all average uncertainty in both regimes.

**6. Reconstruction** (T14, C14.1). One definable element and one definable step with a non-repeating orbit are enough for transitive closure on pairs to produce addition and multiplication on that orbit. The step need not be injective. In an arithmetic, an algebraic and a symbolic architecture this recovers exactly the arithmetical relations.

**7. Iteration restores distributed identity** (T15). There is a two-sided Fibonacci word in which first-order logic identifies **no** position, while the same logic with transitive closure on pairs identifies **every** position, using its single centre of symmetry.

## Profiles across architectures

| Architecture | Self-embeddings | Regime | Levels of the elements | Finite formulas | FO(DTC$^2$) |
|---|---|---|---|---|---|
| one-sided Fibonacci word | identity only | definable | all $\Pi_1$, none $\Sigma_1$ | universal | arithmetic (C14.1) |
| two-sided Fibonacci words | identity only | distributed | all $\Pi_1$, none $\Sigma_1$ | none | arithmetic for $w^\circ$ (T15); otherwise open |
| $\mathcal G_2$ | rooted at $1$ | definable | $1$: $\Pi_1$; others $\Sigma_2$, $\Pi_2$ | yes | arithmetic ([v004, T5]) |
| $\mathcal G_k$, $k\ge3$ | rooted at $1$ | distributed | as $\mathcal G_2$ | none | open |
| monoid $\langle2,3\rangle$ | rooted at $0$ | definable | as $\mathcal G_2$ | yes | arithmetic (C14.1) |

Every structure in the table has Scott complexity d-$\Sigma_2$. The table separates **two independent features**. The self-embeddings govern which elements are identified by universal infinitary formulas (T3(iii)). The regime decides whether finite formulas identify elements at all. All four combinations of "rooted or not" and "definable or distributed" occur.

## Observation geometry

Put $\delta(x,y)=2^{-R}$, where $R$ is the first radius at which the neighbourhoods of $x$ and $y$ differ [v004, C2.2]. T11 describes which rescalings become invisible.

| | $k=2$ | $k\ge3$ |
|---|---|---|
| sequences with $\delta(m_ix,x)\to0$ for all $x$ | eventually $m_i=1$ | $(k-1)$-free factors avoiding each fixed prime eventually |
| scalings $x\mapsto mx$ that are elementary into a non-standard copy | $m=1$ | $m$ $(k-1)$-free with no standard prime divisor |

For $k\ge3$ and a non-standard prime $m$ of an elementary extension, $x\mapsto mx$ is a second copy of $\mathcal G_k$ inside the extended graph that satisfies the same first-order statements at corresponding points (C11.1). This gives the distributed regime a concrete arithmetic form: **in an elementary extension every state has a non-standard twin, namely a non-standard prime multiple of itself.** The twin is not a second state of $\mathcal G_k$: distinct states of the rigid graph have distinct complete first-order types [v004, T1].

In the distributed regime a first-order formula with finitely many solutions $y$ for each $x$ keeps $y$ within a fixed distance of $x$ or of the parameters (T12). In particular a parameter-free definable map moves every element by at most a fixed distance. This strengthens [v003, T7(i)].

P13 states the information form. If $X$ is a random element with finite entropy, then $H(X\mid\text{neighbourhood of radius }R)\to0$ in both regimes. The difference lies elsewhere: in the definable regime the uncertainty about each individual element vanishes at a finite radius, in the distributed regime it never does. The information-geometric content of this version is this observation geometry and information profile. Attaching a statistical family with a metric of Fisher type is open (OP22).

## Reconstruction

The review of [v004] proposed isolating the mechanism behind arithmetic reconstruction. T14 does so:

$$\text{definable origin}+\text{definable step with distinct iterates}+\text{closure on pairs}\;\Rightarrow\;(\mathbb N;+,\times).$$

The proof walks two orbits forwards. Interpreting arithmetic on an orbit is separate from transporting it to all elements, which needs a definable numbering. That numbering exists in the three architectures of C14.1. In the monoid $\langle2,3\rangle$ the gain is visible exactly: every first-order definable relation there is already definable from addition, and closure on pairs adds multiplication.

## What the results say together

For the architectures studied, identity has a uniform infinitary complexity, at most one quantifier alternation, in both regimes. What separates the regimes is the finite means of access: neither the infinitary levels nor the average information distinguishes them. And distributed identity is relative to those means: in the word of T15 a stronger resource identifies every element of an unchanged structure. This is consistent with [v004, T6]: the architecture and its symmetries stay fixed while the accessible relations vary with the language.

The relations of these results to other parts of the programme are recorded, with the strength of each link, in `CONNECTIONS.md`. The wider hypothesis of an intrinsic architecture that no single mechanism of access exhausts remains a hypothesis.

## Relation to established theory

König's lemma, the preservation theorems, unions of chains, Gaifman's locality theorem, Scott sentences, Montalbán's characterisation of Scott complexity and transitive-closure logics are classical. For finitely generated structures, Alvir, Knight and McCoy show that a d-$\Sigma_2$ Scott sentence exists exactly when the orbit of a generating tuple is $\Pi_1$-definable; T4 and T5 are an analogue for locally finite relational structures, with a minimal element in the place of the generators. Palindromic words with the factors of the Fibonacci word are classical in symbolic dynamics. The scaling property of P6 for $k=2$ is [SC, Theorem 2], and the forward implication of P10(i) is noted in the statement of the conjecture U4.3-Cj2 [U4]. The statements specific to this investigation are T3(iii) and (v) as an organising criterion, T7, C7.1, T8, P9, T11, C11.1 and T15. No priority review has been made.

## Dependencies

L1, T2–T5 and T14 are independent of the nesting laws; T3, T12 and P13 use [v004, T1, T2, C2.1] where cited. P6, T7, T8, T11 and C11.1 use the cover theorem [v001, T3]; T7 also uses connectivity and rigidity [v002, T1, T9]. C7.1 uses [v003, C9.5, T6]. C14.1(a) uses [v004, T5]. T15(ii) uses [v004, C9.1]. P10 uses [SC, Theorem 2], [v002, T1] and [v003, G0]. These inputs are themselves PENDING within IAS-I.

## Verification

Seventeen finite checks (`run_all.py`) compare the formulas of T3 with direct isomorphism tests, test the scaling and rooting properties, the radius at which small states are separated, the explicit formulas, the non-reflection of the order, the null scalings, the walks of T14, the monoid and word examples and the palindromes of T15. The general theorems rest on the written proofs. All results are **PENDING** review.
