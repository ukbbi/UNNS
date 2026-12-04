# IAS-I v001 — Representative crosswalk across five branches

UNNS Research Collective. Paths are relative to `projects/` in the pinned repository (see `../SOURCES.md`). "Recorded" means stated in the source branch with the status given there; T and C refer to `PROOFS.md` of this release.

## 1. Branch by branch

| | Intrinsic–Selected | Common Refinement | Generative Information Geometry | Induced Structures | Analytic Structures |
|---|---|---|---|---|---|
| Mathematical object | maps $T_N$, labelled relation, all-branch graph $G$ | commutative monoids and their factorisations | histories $(m_0;N_1,\dots)$, pieces, swap graph, complexes | integral-image grammars, $A_G$, $R_G^*$, ancestry cores | series $\sum t^{\lvert w\rvert}E(w)^{-s}$, counting functions |
| Access mechanism | one-step relation; selectors | factorisations and their refinement | labelled histories at fixed source and endpoint | representation $\varphi$ of an external system | Dirichlet evaluation |
| Additional construction | priority rule for a selector; graph orientation forgotten | refinement matrix | information functional, cell structure | external relation and observation rule | analytic variable, drift measure |
| Established property (recorded) | $G$ connected; selected dynamics differ by selector | route closure equals factor traceability | permutohedral structure; four complete histories of 72 | cores form the history-induced reduct; reachability does not determine ratios | abscissa of the nesting series; extension exponents under positive drift |
| Added by IAS-I | $G$ plus multiplication defines arithmetic; no non-identity automorphism preserving divisibility (T7) | $M(G_k)$: refinement = content; no refinement property (T5) | pieces = refinement classes; counts depend on presentation (C5.1, T2) | exact interval of grammars per order; core and value invariance (T1, T2) | exponent strictly raised by adjoining a composite; unique minimum at $G_2$ (T4) |
| Principal source | `UNNS_Intrinsic_Selected_Hierarchy` | `UNNS_COMMON_REFINEMENT` | `UNNS_Generative_Information_Geometry` | `UNNS_INDUCED_STRUCTURES` | `UNNS_ANALYTIC_STRUCTURES` |

## 2. Links between branches

| Link | Statement | Kind |
|---|---|---|
| L1 Induced → GIG | different-content mergers are pairs of histories lying in different pieces | recorded objects, direct identification |
| L2 GIG ↔ Common Refinement | same piece iff the two factorisations have a common refinement in $M(G_k)$ | exact equivalence (T5, C5.1) |
| L3 Induced ↔ Common Refinement | multiplicative dependence of $G_k$ and failure of refinement | T5(ii) |
| L4 Induced → Analytic | the series weighs words by the least endpoints $E(w)$ that define ancestry | recorded; same object $E$ |
| L5 Induced ↔ Analytic | same set of values of $E$, different multiplicities: cores invariant, exponent not | T2, T4 |
| L6 Intrinsic–Selected ↔ Induced | the undirected relation and the order each determine arithmetic over multiplication | T7 |
| L7 Intrinsic–Selected | connectivity (two-sided closure) forgets what local adjacency records | T6 against T7 |

The analytic branch's own cross-structural map (threshold map $E$ as common object) concerns links L4–L5; IAS-I adds the behaviour of those objects under change of presentation.

## 3. Survival table

"yes" means invariant under the change named in the column.

| Structure | re-presentation with the same order | permutation of primes (as history systems) | $k\ge2\to k=1$ (change of law) |
|---|---|---|---|
| reachability order | yes (by definition) | transported isomorphically | form changes: becomes proper divisibility |
| least grammar $\operatorname{Prim}$ | yes | transported | becomes the primes |
| value monoid | yes | transported | becomes all of $\mathbb Z_{>0}$ |
| ancestry cores | yes | transported | changes |
| one-step relation | no | transported | changes |
| history counts, complexes | no | transported (isomorphic) | changes |
| common refinement = same content | statement about $\operatorname{Prim}=G_k$ letters | transported | holds only for prime letters |
| critical exponent | no (T4) | no (T8) | changes |
| successor definable over $\cdot$ | yes ($X=\prec,V$) | transported successor $\pi S\pi^{-1}$ | no (T9) |

"Transported" means preserved as abstract structure while the integers naming it change.
