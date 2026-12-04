# IAS-I — Graded cross-structural correspondence register

UNNS Research Collective. Grades are those defined in `IAS-I_v005/CONNECTIONS.md`; a grade states how far a mathematical relation has been established, and a shared structural property alone does not establish one intrinsic architecture. Review state of every grade: **PENDING**.

## Grades

| Grade | Meaning |
|---|---|
| EXACT | a statement of one investigation is, or implies, a statement of the other |
| EXACT CONDITIONAL | as EXACT, under a stated open hypothesis |
| PARTIAL | a result applies to a stated part of the other investigation's objects |
| SHARED FORMAL QUANTITY | the same formula applied to different objects; no theorem passes between them |
| DEFINITIONAL | the other investigation supplies definitions only |
| NOT ESTABLISHED | no explicit map has been constructed |
| INTERPRETIVE | a similarity of language or idea, with no mathematical content claimed |

## Register

### UNNS-SCALE

| Release | Strength | Content |
|---|---|---|
| v005 | EXACT | [SC, Theorem 2] is P6 for $k=2$ and supplies the root of the cover graph. [SC, Corollary 2.2] and its certified strict cases are parallel to P9: scaling is an embedding of adjacency, not an isometry or a reflection of reachability. [SC2, Corollary A3] implies the $k=2$ case of the last assertion of T11. For general $k$ the number of neighbours of $x=\prod p^{a_p}$ is $\prod(\lfloor a_p/(k-1)\rfloor+1)+\prod(\lfloor a_p/k\rfloor+1)-1$, which for $k=2$ is the degree identity [SC, Lemma 0]. |

### Intrinsic–Selected Hierarchy and U4

| Release | Strength | Content |
|---|---|---|
| v005 | EXACT CONDITIONAL | P10: for the undirected graph, every integer is definable iff the automorphism group is trivial (Question G1 of the Hierarchy; conjecture U4.3-Cj2). If it is trivial, the identity profile of T7 holds without edge directions. Without any hypothesis no state is $\Sigma_1$ and no $x\ge2$ is $\Pi_1$. |
| v006 | NOT ESTABLISHED | the maps of T2 are not onto and give no information on the automorphisms of $G$. |

### Generative Information Geometry

| Release | Strength | Content |
|---|---|---|
| v005 | SHARED FORMAL QUANTITY | P13 and the exact results GIG_INFO_v001, GI-3, both use the conditional entropy of a target along a hierarchy of observations. The objects differ (elements of a relational structure; finite ensembles of sources). No GIG theorem is used or implied. |

### Common Refinement

| Release | Strength | Content |
|---|---|---|
| v005 | PARTIAL | P15 and [v004, T7] cover commutative cancellative monoids whose only unit is 1. |

### Mathematical Foundations

| Release | Strength | Content |
|---|---|---|
| v005 | DEFINITIONAL | the source of the nesting grammar. |

### Generative Geometry

| Release | Strength | Content |
|---|---|---|
| v005 | NOT ESTABLISHED | no map between its geometric objects and the observation geometry of T11–T12 has been constructed. |

### Induced Structures

| Release | Strength | Content |
|---|---|---|
| v005 | NOT ESTABLISHED | its claim boundaries require explicit maps; none is constructed here. |

### Analytic Structures

| Release | Strength | Content |
|---|---|---|
| v005 | NOT ESTABLISHED | the completion of the observation metric (T12(ii)) is not compared with its analytic objects. |

### Structural Regime Theory

| Release | Strength | Content |
|---|---|---|
| v005 | INTERPRETIVE | "regime" in IAS-I means definable or distributed identity. No relation with the regimes of that investigation is claimed. |

### UNNS-SCALE, scale copies

| Release | Strength | Content |
|---|---|---|
| v006 | EXACT | [SC, Theorem 2] states that $m_c$ is an induced embedding of the arithmetic graph $G$. The maps $f_{c,d}$ with $d\ge5$ (T11) preserve and reflect directed adjacency, so they are induced embeddings of $G$ as well. They agree with $m_c$ at every vertex except $1$, and they do not preserve the label of the edge at $1$. Hence $G$ has induced self-embeddings that are not scalings, for instance $1\mapsto5$, $x\mapsto9x$. |

### UNNS-SCALE, undirected graph

| Release | Strength | Content |
|---|---|---|
| v006 | PARTIAL | the classification T11 and the rigidity statements of T10 use edge directions. They do not classify the self-embeddings of the undirected graph $G$. |
