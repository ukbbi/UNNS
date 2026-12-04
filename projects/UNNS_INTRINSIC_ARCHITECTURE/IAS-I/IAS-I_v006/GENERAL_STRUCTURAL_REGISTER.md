# General Structural Register

UNNS Research Collective. Entries added by IAS-I v006; ISR-001 to ISR-040 are in `../IAS-I_v001/` to `../IAS-I_v005/`. One entry per structure, with the ten register fields and three control fields. T, L, P and C numbers refer to `PROOFS.md`.

Claim classes: I access-specific; II intrinsic within a stated domain; III cross-domain invariant; IV candidate foundational. No entry is assigned III or IV.

## ISR-041 — Reduction of the scaling question

| Field | Content |
|---|---|
| Mathematical object | cover graphs of G_k |
| Access mechanism | self-embeddings |
| Additional construction | the scale copy of f(1) |
| Established property | a self-embedding is the scaling by f(1) iff its image lies in f(1)Z |
| Invariance | all k >= 2 |
| Dependence | ISR-033, ISR-034 |
| Correspondence | proposed in the UNNS Research Collective review of IAS-I v005 |
| Obstruction | needs rigidity |
| Foundational significance | reduces the question to whether the scale copy can be left |
| Source and status | IAS-I v006 P1 |
| Claim class | II |
| Evidence type | exact proof |
| Review state | PENDING |

## ISR-042 — A root outside the scale copy

| Field | Content |
|---|---|
| Mathematical object | cover graphs of G_k |
| Access mechanism | induced self-embeddings |
| Additional construction | multiplication by q^k off the root |
| Established property | 1 -> (2q-1)^(k-1), x -> q^k x is a self-embedding and not a scaling |
| Invariance | all k >= 2, q >= 3 |
| Dependence | ISR-041 |
| Correspondence | induced self-embedding of the arithmetic graph of UNNS-SCALE for k = 2 |
| Obstruction | - |
| Foundational significance | self-similarity of the architecture is not exhausted by scale |
| Source and status | IAS-I v006 T2 |
| Claim class | II |
| Evidence type | exact proof; counterexample; finite check K01 |
| Review state | PENDING |

## ISR-043 — Free leaves

| Field | Content |
|---|---|
| Mathematical object | cover graphs of G_k, k >= 3 |
| Access mechanism | induced self-embeddings |
| Additional construction | independent relocation of squarefree leaves |
| Established property | continuum many self-embeddings; x is taken to (2x-1)^(k-1) for squarefree x >= 3 |
| Invariance | all k >= 3 |
| Dependence | ISR-042 |
| Correspondence | - |
| Obstruction | states divisible by a (k-1)-th power not classified |
| Foundational significance | the embedding order is strictly larger than divisibility |
| Source and status | IAS-I v006 T3, T4 |
| Claim class | II |
| Evidence type | exact proof; counterexample; finite checks K02, K03 |
| Review state | PENDING |

## ISR-044 — Propagation of a translation step

| Field | Content |
|---|---|
| Mathematical object | upper-injective cover morphisms of G_2 |
| Access mechanism | the step x -> 4x |
| Additional construction | quotient semigroup of the other steps |
| Established property | the translation is preserved at every x >= 2 or at none |
| Invariance | k = 2; propagation for all k >= 2 |
| Dependence | v002 L2 |
| Correspondence | - |
| Obstruction | connectivity without the translation not proved for k >= 3 |
| Foundational significance | a single edge carries global information |
| Source and status | IAS-I v006 L5, L6, T7 |
| Claim class | II |
| Evidence type | exact proof; finite checks K04, K05 |
| Review state | PENDING |

## ISR-045 — A coincidence theorem for step ratios

| Field | Content |
|---|---|
| Mathematical object | the ratios r_n for k = 2 |
| Access mechanism | products of two ratios |
| Additional construction | labels p and p(p-2) |
| Established property | r_l r_{p(p-2)} = r_m r_p has only l = p, m = p(p-2) for odd p >= 5 |
| Invariance | k = 2 |
| Dependence | - |
| Correspondence | - |
| Obstruction | no analogue proved for k >= 3 |
| Foundational significance | forces the image of the label p |
| Source and status | IAS-I v006 T8 |
| Claim class | II |
| Evidence type | exact proof; finite checks K06, K07 |
| Review state | PENDING |

## ISR-046 — Core rigidity and classification

| Field | Content |
|---|---|
| Mathematical object | cover morphisms and self-embeddings of G_2 |
| Access mechanism | one preserved translation edge |
| Additional construction | none |
| Established property | f(x) = cx for x >= 2; translation-preserving self-embeddings are the maps f_{c,d}; monoid over (Z_{>0}, x) |
| Invariance | k = 2 |
| Dependence | ISR-044, ISR-045 |
| Correspondence | extends the scale-copy description of UNNS-SCALE |
| Obstruction | maps preserving no translation step not excluded |
| Foundational significance | scale is determined locally; only the root has a choice |
| Source and status | IAS-I v006 L9, T10, T11 |
| Claim class | II |
| Evidence type | exact proof; finite checks K08-K12 |
| Review state | PENDING |

## ISR-047 — Algebra of nesting

| Field | Content |
|---|---|
| Mathematical object | monoid of self-embeddings of G_k |
| Access mechanism | composition |
| Additional construction | scalings and the maps of T2, T3 |
| Established property | left cancellative, not right cancellative, not commutative; for k >= 3 the image of 1 and of all non-leaf states leave 2^aleph0 self-embeddings |
| Invariance | all k >= 2; k >= 3 for the fibre statement |
| Dependence | ISR-042, ISR-043 |
| Correspondence | arithmetic multiplication is commutative and cancellative |
| Obstruction | - |
| Foundational significance | two nested copies can agree after restriction to a deeper copy |
| Source and status | IAS-I v006 C2.1, C3.1 |
| Claim class | II |
| Evidence type | corollary; finite checks K15, K16 |
| Review state | PENDING |

## ISR-048 — Finite exclusions for the remaining case

| Field | Content |
|---|---|
| Mathematical object | the cover graph of G_2 |
| Access mechanism | balls of radius at most 4 |
| Additional construction | exhaustive search |
| Established property | 105 of 107 pairs x not dividing y on 2 <= x <= 6, y <= 30 admit no self-embedding x -> y |
| Invariance | stated range |
| Dependence | ISR-046 |
| Correspondence | - |
| Obstruction | pairs (2, 27) and (5, 8) undecided |
| Foundational significance | evidence on the embedding order for k = 2 |
| Source and status | IAS-I v006 F12 |
| Claim class | II |
| Evidence type | finite certificate; check K13 |
| Review state | PENDING |
