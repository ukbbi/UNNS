# Results obtained during the writing of the monograph

UNNS Research Collective. These statements are not among the 121 statements of the releases and carry no release identifier. State: assigned by the UNNS Research Collective review of version 0.9 (`review/R10_COORDINATED_REVIEW.md`); VERIFIED refers to the validity of the proof only. Originality is treated separately below.

| Manuscript | Label | Statement | Origin | State |
|---|---|---|---|---|
| Theorem 6.5 | new:anchored | For every k ≥ 2, one vertex of known coordinate in a copy of the cover graph gives a terminating reconstruction of every coordinate | proposed in the UNNS Research Collective review of version 0.2; proof written for version 0.3 | VERIFIED |
| Theorem 6.6 | new:limit | The estimates a_R(w) are computable, nondecreasing, at most the coordinate, and eventually equal to it | proposed in the same review; proof written for version 0.3 | VERIFIED |
| Theorem 9.1 | new:dichotomy | For a connected, locally finite, rigid structure with computable standard copy: a terminating reconstruction with no reference state exists exactly in the definable regime; in the distributed regime no sound procedure ever outputs an element | obtained while preparing version 0.3 | VERIFIED |
| Corollary 9.3 | new:family | In the nesting family such a procedure exists for k = 2 and for no k ≥ 3; for k ≥ 3 no estimate a_R(w) can be certified | corollary of Theorem 9.1 and v004 C2.3 | VERIFIED |
| Proposition 13.3 | new:numbering | Over a computable structure with a definable orbit, every arithmetical relation on the domain is definable in FO(DTC^2) exactly when the numbering of the domain along the orbit is definable (elementary) | formulated for version 0.4 | VERIFIED |
| Theorem 15.3 | new:generic | For countably many formulas of FO(DTC^2) or L_{omega_1 omega}: for every shift-invariant measure almost every word, and in every minimal subshift a comeagre set of words, has every non-empty definable set unbounded in both directions | obtained while preparing version 0.4; both directions proposed in the UNNS Research Collective review of version 0.4 | VERIFIED |
| Corollary 15.4 | new:generic-fib | Almost every and comeagre many Fibonacci words have no position definable in FO(DTC^2) or computable infinitary logic, unlike the symmetric word of v005 T15 | corollary of Theorem 15.3 and v005 T15 | VERIFIED |
| Corollary 15.5 | new:dense | Fibonacci words with some position definable in FO(DTC^2), or by computable infinitary formulas, form a dense, meagre, null set | proposed in the UNNS Research Collective review of version 0.4; proof written for version 0.5 | VERIFIED |
| Corollary 16.2 | new:five | Under the hypotheses of the reconstruction dichotomy: discrete observation topology, unique finite neighbourhoods, definability of every state, vanishing of individual uncertainty at a finite radius and terminating unanchored reconstruction are equivalent | equivalence of four proposed in the review of versions 0.3 and 0.4; informational form added for version 0.5 | VERIFIED |
| Proposition 16.3 | new:completion | The completion of the observation space is the space of pointed structures all of whose balls occur; definable: the states are its isolated points; distributed: no isolated point; finitely many balls per radius: compact | obtained while writing version 0.5 | VERIFIED |
| Corollary 16.4 | new:wordcompletion | The completion of the observation space of a Fibonacci word is the whole class of such words, a Cantor set | corollary of Proposition 16.3 | VERIFIED |
| Corollary 19.12 | new:level-effect | All Fibonacci words have the same identity profile; they differ in whether the defining formulas can be computable | corollary of v005 P16, T3 and Corollary 15.4 | VERIFIED |
| Proposition 21.2 | new:placement | Finite patterns of the step graph with any label set are the same on the positive integers and rationals; connected ones the same as in the Cayley graph | IA-001 IA1-P1 (stated there for k = 2), written for every k | VERIFIED |
| Proposition 21.3 | new:stable | The distance between ma and mb is at least the word length of b/a, equals it for all sufficiently divisible m, and does not increase along divisibility | IA-001 IA1-P2, written for every k | VERIFIED |
| Corollary 21.4 | new:stable-inf | The infimum over m is the word length; scaling invariance of a distance holds exactly when it equals the word length | IA-001 IA1-P2, corollary | VERIFIED |
| Proposition 21.5 | new:escape | The states n!x have no convergent subsequence in the completion of observation, which is therefore not compact and contains no pointed copy of the scaling limit | obtained while writing version 0.6; comparison requested in the review of version 0.5 | VERIFIED |
| Proposition 24.1 | new:descending | In a rigid structure every non-identity self-embedding gives a strictly decreasing sequence of copies | elementary; obtained while writing version 0.6 | VERIFIED |

## Added in version 0.7

Part VII and the new sections of Chapters 17 and 21 mostly develop results of earlier investigations, cited where they are stated; their record-by-record origin is in `FOUNDATIONS_COVERAGE.csv`. The following are arguments written for the monograph where the source gave a finite check, a summary or a separate computation.

| Manuscript | Label | What is new in the writing | Origin of the statement | State |
|---|---|---|---|---|
| Theorem 27.2 | new:cubic | determinant formula proved for every number of pages | graph entropy investigation; ISH; the inherited record verifies m ≤ 6 | VERIFIED |
| Proposition 27.4 | new:gap | simplicity of ±λ, modulus of the other eigenvalues and asymptotics proved | graph entropy investigation; ISH; partly checked at source | VERIFIED |
| Proposition 21.8 | new:doubling7 | the value 7 for labels {1} ∪ primes deduced from the finite search for {1,2,3} | IA-001 IA1-P4 | VERIFIED |
| Theorem 29.2 | new:rankone | short proof through primality of atoms | common refinement investigation | VERIFIED |

## Dependencies

- new:anchored uses rigidity (v002 T9), connectivity (v002 T1) and König's lemma.
- new:limit uses the separation theorem (v004 T1).
- new:dichotomy uses v004 T2 (condition (e) and, through C2.1(2), the recurrence of neighbourhoods) and the compactness argument of new:anchored. Part (i) is not uniform: it stores one identifying ball of the structure.
- v002 C9.3 is now proved through new:anchored.
- new:numbering uses v005 T14.
- new:generic uses only shift invariance and the Baire category theorem; new:generic-fib uses minimality and unique ergodicity of the Fibonacci subshift.
- new:dense uses new:generic and v005 T15. new:five uses v004 T2, C2.1 and new:dichotomy. new:completion uses v004 T1 and C2.2 and, for (iii), Brouwer's characterization of the Cantor set.
- new:placement and new:stable use only that a step is legal exactly when its result is an integer. new:escape uses v005 T8 and the definition of the completion. new:descending uses rigidity alone.

Version 0.8. Statements taken from the research branches are recorded in `BRANCH_INTEGRATION.csv`. Their form or proof was rewritten in these cases:

| Manuscript | Label | What was written for the monograph | Origin | State |
|---|---|---|---|---|
| Theorem 26.5 | ir:common | common values of any finite label set, without a base value | Mathematical Foundations vol. I, pair and collective theorems | VERIFIED |
| Theorem 28.7 | ir:threesteps | self-contained descent proof for multiples of 4, and the reading x(n+3) = x(n) nested with label 1 | regime G = 1 of Mathematical Foundations vol. II and Generative Geometry III | VERIFIED |
| Proposition 26.8 | ir:escape | one-coordinate form of the escape bound | Complex Echoes, Theorem B | VERIFIED |

## To compare with the literature

Computable categoricity of locally finite structures; identification in the limit; local (query) algorithms on graphs; definability of points in generic structures of symbolic dynamical systems.

The metric of agreement on neighbourhoods of rooted graphs and its completion are standard in the theory of local convergence; new:completion is likely to be a known fact in this form, apart from the use of the two regimes.

The transfer of finite patterns from a group to the points where a multiplicative action is defined, and the descending images of a non-surjective self-embedding, are elementary facts; no priority is claimed for them in these registers before the literature has been checked.

## Originality, assessed separately from validity

Preliminary assessment from general knowledge of the neighbouring fields. No systematic literature search has been made, and no priority is claimed for any statement.

| Statements | Assessment |
|---|---|
| new:completion | likely known in this form: neighbourhood metric and completion of local convergence |
| new:descending, new:placement, new:stable, new:stable-inf, new:rankone | elementary arguments; treated as not original |
| new:anchored, new:limit, new:dichotomy, new:family, new:five | the general parts are close to computable categoricity of locally finite structures and identification in the limit; the consequences for the nesting family depend on its particular theorems; comparison open |
| new:generic, new:generic-fib, new:dense, new:wordcompletion | standard measure and category methods of symbolic dynamics; comparison open |
| new:numbering, new:level-effect | short consequences of standard computability facts and of release theorems; comparison open |
| new:escape, ir:common, ir:escape | elementary once the surrounding definitions are fixed |
| new:cubic, new:gap, new:doubling7, ir:threesteps | specific to the nesting law; no match known, not searched |
