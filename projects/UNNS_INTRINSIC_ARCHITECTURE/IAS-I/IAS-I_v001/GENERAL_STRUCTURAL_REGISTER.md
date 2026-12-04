# General Structural Register

UNNS Research Collective. Opened with IAS-I v001. One entry per structure, with the ten register fields and three control fields. T and C numbers refer to `PROOFS.md`.

Claim classes: I access-specific; II intrinsic within a stated domain; III cross-domain invariant; IV candidate foundational. No entry is assigned III or IV.

## ISR-001 — Ratio set and one-step relation

| Field | Content |
|---|---|
| Mathematical object | Relation A_P on the positive integers |
| Access mechanism | single admissible step |
| Additional construction | labels of the maps |
| Established property | A_P and A_P' coincide iff P = P' |
| Invariance | labels may be renamed |
| Dependence | the generating ratios |
| Correspondence | the all-branch graph is the undirected form for G_2 |
| Obstruction | different presentations of one order give different A_P |
| Foundational significance | finest level of identity |
| Source and status | Induced Structures, Thm 42.6(ii) (recorded) |
| Claim class | II |
| Evidence type | recorded theorem |
| Review state | source status |

## ISR-002 — Reachability order and canonical interval

| Field | Content |
|---|---|
| Mathematical object | strict dilation-invariant order on the positive integers |
| Access mechanism | non-empty histories |
| Additional construction | none beyond composition |
| Established property | the grammars generating one order are exactly those between Prim and Cl |
| Invariance | all grammars in the interval |
| Dependence | none within the class |
| Correspondence | transitive reduction; restricted-domain criterion for composites |
| Obstruction | a composite not legal from its denominator adds new pairs (x24) |
| Foundational significance | separates generators from generated architecture |
| Source and status | IAS-I T1, C1.1, C1.2 |
| Claim class | II |
| Evidence type | exact proof; finite check K03-K06 |
| Review state | PENDING |

## ISR-003 — Ancestry cores

| Field | Content |
|---|---|
| Mathematical object | map rho and the divisibility order of cores |
| Access mechanism | ancestry sets W(y) |
| Additional construction | lcm of least endpoints |
| Established property | rho depends only on the reachability order |
| Invariance | re-presentation; transported by prime permutations |
| Dependence | determines inclusion of ancestry sets but not their sizes |
| Correspondence | history-induced reduct of Induced Structures |
| Obstruction | equal cores do not imply equal order ({2,3} and {2,3,3/2}) |
| Foundational significance | a strictly coarser identity than reachability |
| Source and status | Induced Structures Thm 40.3, 40.8 (recorded); IAS-I T2 |
| Claim class | II |
| Evidence type | exact proof; finite check K07, K18 |
| Review state | PENDING |

## ISR-004 — Value monoid and atoms

| Field | Content |
|---|---|
| Mathematical object | multiplicative monoid M(P) and its atoms |
| Access mechanism | products of ratios |
| Additional construction | legality forgotten |
| Established property | for G_k (k >= 2) the atoms are exactly the ratios r_N, which are also the primitive ratios |
| Invariance | M depends only on the order |
| Dependence | the form of the law: fails for k = 1 |
| Correspondence | least grammar of the order; unique history N^(k-1) -> (N+1)^k |
| Obstruction | equal M does not imply equal order or cores |
| Foundational significance | on integer states, the nesting grammar is recoverable from its own order |
| Source and status | IAS-I T3, C3.1, C3.2 |
| Claim class | II |
| Evidence type | exact proof; finite check K01, K02, K17 |
| Review state | PENDING |

## ISR-005 — Labelled history system

| Field | Content |
|---|---|
| Mathematical object | words, sources, mergers, swap graphs, complexes |
| Access mechanism | labelled histories |
| Additional construction | cell structure or information functional |
| Established property | carried isomorphically by prime permutations to a history system, which need not be an integral-image grammar |
| Invariance | arithmetic transport |
| Dependence | the presentation: counts change under re-presentation (72: 4 to 5) |
| Correspondence | GIG pieces |
| Obstruction | not a function of the reachability order |
| Foundational significance | geometry of histories belongs to the presentation |
| Source and status | GIG-I (recorded); IAS-I T2, T8 |
| Claim class | I |
| Evidence type | exact proof; finite check K07, K15 |
| Review state | PENDING |

## ISR-006 — Common refinement

| Field | Content |
|---|---|
| Mathematical object | factorisations in M(G_k) |
| Access mechanism | pairs of factorisations of one value |
| Additional construction | refinement matrix with entries in M |
| Established property | refinement exists iff equal content |
| Invariance | any two histories with common source and endpoint |
| Dependence | atom theorem |
| Correspondence | GIG pieces; different-content mergers |
| Obstruction | r2^(k(k-1)) r3^(k^2) = r1^(k^2+2k-1) |
| Foundational significance | equality of values does not give equality of factor structure |
| Source and status | IAS-I T5, C5.1; Common Refinement (definitions) |
| Claim class | II |
| Evidence type | exact proof; finite check K10, K11 |
| Review state | PENDING |

## ISR-007 — Critical exponent

| Field | Content |
|---|---|
| Mathematical object | abscissa of the series over words of E^(-s) |
| Access mechanism | Dirichlet evaluation |
| Additional construction | analytic variable and magnitude of states |
| Established property | every composite (not already a generator) adjoined to G_2 strictly raises it; G_2 is the unique minimum in its reachability class |
| Invariance | none under re-presentation |
| Dependence | presentation and magnitudes |
| Correspondence | analytic extension theory |
| Obstruction | differs between {2,3} and {2,5} |
| Foundational significance | an analytic invariant that is not an invariant of the order |
| Source and status | IAS-I Lemma 4.1, T4, C4.1; ANS-I v001, ANS-II v001 |
| Claim class | I |
| Evidence type | conditional theorem (cited analytic results); floating-point check K08 |
| Review state | PENDING |

## ISR-008 — Arithmetic reconstructed from relations

| Field | Content |
|---|---|
| Mathematical object | structures (Z>0; multiplication, X) |
| Access mechanism | first-order definability |
| Additional construction | multiplication on states |
| Established property | X = reachability, value relation, one-step or undirected one-step relation of G_k defines addition |
| Invariance | four choices of X |
| Dependence | multiplication on the states; k >= 2; grammar-dependent quantities also need the presentation |
| Correspondence | Robinson 1949; Skolem arithmetic |
| Obstruction | k = 1: only multiplication is obtained; open without multiplication |
| Foundational significance | generative and relational descriptions are interdefinable here |
| Source and status | IAS-I T7, C7.1-C7.4, T9 |
| Claim class | II |
| Evidence type | exact proof using a cited identity; finite check K12-K14, K16 |
| Review state | PENDING |

## ISR-009 — Reversible closure

| Field | Content |
|---|---|
| Mathematical object | equivalence relation generated by the moves |
| Access mechanism | two-sided connectivity |
| Additional construction | inverse moves |
| Established property | for G_2 it relates all integers |
| Invariance | - |
| Dependence | - |
| Correspondence | connectivity of the all-branch graph |
| Obstruction | carries no information about the law |
| Foundational significance | symmetrising and closing can erase the architecture |
| Source and status | Intrinsic-Selected Hierarchy (recorded); IAS-I T6 |
| Claim class | II |
| Evidence type | exact proof; finite check K09 |
| Review state | PENDING |

## ISR-010 — Intrinsic and selected evolution

| Field | Content |
|---|---|
| Mathematical object | selected orbits inside the admissible relation |
| Access mechanism | selector |
| Additional construction | priority rule |
| Established property | distinct selectors give distinct dynamics on one relation |
| Invariance | - |
| Dependence | the selector |
| Correspondence | prime-priority and four-prime selectors |
| Obstruction | selected dynamics is not determined by the relation |
| Foundational significance | separates architecture from a chosen mode of access |
| Source and status | Intrinsic-Selected Hierarchy v1.4; IA-001 |
| Claim class | I |
| Evidence type | recorded theorems |
| Review state | source status |
