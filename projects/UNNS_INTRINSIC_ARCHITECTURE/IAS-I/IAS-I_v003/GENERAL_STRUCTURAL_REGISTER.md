# General Structural Register

UNNS Research Collective. Entries added by IAS-I v003; ISR-001 to ISR-010 are in `../IAS-I_v001/`, ISR-011 to ISR-017 in `../IAS-I_v002/`. One entry per structure, with the ten register fields and three control fields. T, L, P and C numbers refer to `PROOFS.md`.

Claim classes: I access-specific; II intrinsic within a stated domain; III cross-domain invariant; IV candidate foundational. No entry is assigned III or IV.

## ISR-018 — Coincidence-free extreme step

| Field | Content |
|---|---|
| Mathematical object | pairs of two-step histories of G_2 from one state |
| Access mechanism | common upper cover of two covers |
| Additional construction | none |
| Established property | the step x -> (x+1)^2 shares no common successor with an intermediate step |
| Invariance | - |
| Dependence | the law G_2 |
| Correspondence | settles the hypothesis recorded in v002 |
| Obstruction | for k >= 3 only finite searches |
| Foundational significance | an arithmetic fact that turns a local pattern into an identifier |
| Source and status | IAS-I v003 T1 |
| Claim class | II |
| Evidence type | exact proof; finite checks K01-K03 |
| Review state | PENDING |

## ISR-019 — Arithmetic maps in the bare order

| Field | Content |
|---|---|
| Mathematical object | maps x -> 4x, x -> (x+1)^2, x -> 2x+1 |
| Access mechanism | first-order formulas in the covering relation |
| Additional construction | none |
| Established property | each map is definable without parameters |
| Invariance | all order automorphisms |
| Dependence | ISR-018 and covering counts |
| Correspondence | the translation of ISR-012, now first-order for k = 2 |
| Obstruction | successor, addition, multiplication not obtained |
| Foundational significance | operations, not only identities, expressed by the relations |
| Source and status | IAS-I v003 T2, T3 |
| Claim class | II |
| Evidence type | exact proof; finite checks K05-K07 |
| Review state | PENDING |

## ISR-020 — Dyadic residues

| Field | Content |
|---|---|
| Mathematical object | residue classes modulo powers of 2 |
| Access mechanism | formulas built from ISR-019 |
| Additional construction | induction on the exponent |
| Established property | each class is definable; squares are definable |
| Invariance | all order automorphisms |
| Dependence | the maps of ISR-019 |
| Correspondence | partial recovery of 2-adic information |
| Obstruction | no uniform formula; odd primes not treated |
| Foundational significance | first valuation information expressed by formulas |
| Source and status | IAS-I v003 C2.1, T4, C4.1 |
| Claim class | II |
| Evidence type | exact proof; finite checks K08, K09 |
| Review state | PENDING |

## ISR-021 — Pointwise definability

| Field | Content |
|---|---|
| Mathematical object | individual integers as elements of the order |
| Access mechanism | formula describing a finite neighbourhood |
| Additional construction | radius |
| Established property | every integer is definable; the order is the prime model of its theory |
| Invariance | elementary equivalence |
| Dependence | rigidity, connectivity, local finiteness, definability of 1 |
| Correspondence | the principle G0 holds for any such graph |
| Obstruction | no bound on formula size |
| Foundational significance | identity becomes expressible element by element |
| Source and status | IAS-I v003 G0, C9.5, C9.6; v002 T1, T9 |
| Claim class | II |
| Evidence type | exact proof |
| Review state | PENDING |

## ISR-022 — Loss of local description for k >= 3

| Field | Content |
|---|---|
| Mathematical object | cover graph of G_k |
| Access mechanism | finite neighbourhoods |
| Additional construction | translation by an unused prime |
| Established property | every non-empty definable set is infinite |
| Invariance | local isomorphism |
| Dependence | legality needs a (k-1)-th power |
| Correspondence | contrasts with k = 2 |
| Obstruction | the full order is not covered |
| Foundational significance | rigidity does not imply local describability |
| Source and status | IAS-I v003 T6 |
| Claim class | II |
| Evidence type | exact proof with cited theorem; finite check K11 |
| Review state | PENDING |

## ISR-023 — Locality limit of the covering relation

| Field | Content |
|---|---|
| Mathematical object | first-order definable injective functions |
| Access mechanism | formulas in the covering relation |
| Additional construction | none |
| Established property | bounded displacement; multiplication not definable (addition neither for k = 2) |
| Invariance | - |
| Dependence | local finiteness; v001 T7 |
| Correspondence | applies to every locally finite system as to displacement |
| Obstruction | unbounded reachability is not covered |
| Foundational significance | confines the open problem to the role of unbounded history |
| Source and status | IAS-I v003 T7, P8 |
| Claim class | II |
| Evidence type | exact proof with cited theorems |
| Review state | PENDING |

## ISR-024 — Sources of lost identity

| Field | Content |
|---|---|
| Mathematical object | grammars with finitely many rules; the rule of G_2 over other domains |
| Access mechanism | automorphisms of the step graph |
| Additional construction | none |
| Established property | unused primes, units and ring automorphisms give symmetries |
| Invariance | the constructed maps |
| Dependence | choice of rules and domain |
| Correspondence | complements the divisibility order |
| Obstruction | sufficient conditions only; no criterion for rigidity |
| Foundational significance | identifies what a rigid grammar has to avoid |
| Source and status | IAS-I v003 B3, B4 |
| Claim class | II |
| Evidence type | exact proof; finite checks K13, K14 |
| Review state | PENDING |
