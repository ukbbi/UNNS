# Proof-dependency review (Stage 3)

`PROOF_DEPENDENCY_GRAPH.csv` is the reviewed graph. `PROOF_DEPENDENCIES.csv` stays as the record of the automatic textual extraction; the graph keeps the textual citation in its own columns (`textual_citation`, `citation_occurrences`, `citation_kind`). A citation is never read as a dependency by itself.

## Method

For every theorem of the reviewed set the register section (statement, proof, reading, evidence) was read and each cited theorem was given one class and a one-line scope. The reviewed set is every theorem whose primary chapter is 5, 6, 7, 8, 11, 14, 15 or 16 (36 theorems), together with T75 to T79, T85 and T86, which are inputs of Chapters 14 to 16 (47 theorems in all, including T26, T29, T30 and T35 whose edges were decided for the cycle resolution). Edges of the other theorems keep the status `unreviewed-textual`; they are textual citations only and must not be used as proof dependencies.

Classes: `logical_prerequisite` (the proof or the statement uses the cited result), `inherited_result` (a result of an earlier programme, NOT_RERUN here), `classical_input` (a named classical theorem, cited and not proved here), `computational_certificate` (a finite or exact computation recorded in the register; not re-run in this review), `contextual_reference` (comparison, motivation, forward reference, supersession note, or an instance; not used in the proof). Where a statement uses a result only in one remark or part, the scope column says so.

Limits of the review: the register text is the only source. A prerequisite that a proof uses without naming it cannot be seen by a citation scan; for the reviewed theorems the proofs were read for this (the examples found are in the list below), but no independent referee has re-derived the proofs. Frozen releases were not changed.

## Counts

| Class | Reviewed | Unreviewed |
|---|---|---|
| logical_prerequisite | 49 | 0 |
| inherited_result | 4 | 0 |
| classical_input | 7 | 0 |
| computational_certificate | 7 | 0 |
| contextual_reference | 39 | 0 |
| unclassified | 0 | 38 |

Edges: 144 in total (122 textual, 22 added from the proofs). Textual extract after Stage 3: 122 edges (2 removed, see U1).

## Circular chains

Logical graph (logical_prerequisite and inherited_result edges between theorems): **no cycle** (strongly connected components computed over all 89 theorems).

Textual graph (all citations, as extracted): cycles exist: T26 - T29; T30 - T35; T39 - T42; T44 - T45; T67 - T68 - T69 - T70 - T71; T77 - T78; T81 - T83 - T84 - T86. Each is a cycle only because of an edge classed `contextual_reference` in the reviewed graph:
  - T26 -> T29: contextual_reference (Step 4 computes the 2-adic valuations of the two fragile pairs directly and remarks that this is the case k_max=3 of T29; the computation does not use T29)
  - T29 -> T26: contextual_reference (consequence remark: the pair classification is the mechanism illustrated by the threshold law; not used in the proof of T29)
  - T30 -> T35: contextual_reference (remark that the bounds are far from sharp (5<=T_3<=23 by T35); the statement and Proof A of T30 do not use T35)
  - T35 -> T30: logical_prerequisite (finiteness of T_l, the maximum of k_max over fragile words of length l, uses the uniform threshold K_l of T30)
  - T39 -> T42: contextual_reference (forward note: the finiteness fact is used in T42; the logical edge is T42 to T39)
  - T42 -> T39: logical_prerequisite (enumeration of the fibre and its components uses T39 and its finiteness bound)
  - T44 -> T45: contextual_reference (remark on the hypothesis; T45 uses T44, not the reverse)
  - T45 -> T44: logical_prerequisite (case k>=4 uses T44 to restrict the fibre to the product fibre)
  - T67 -> T68: contextual_reference (instance verified in the evidence; forward reference; T67 does not use T68)
  - T67 -> T69: contextual_reference (instance in the evidence; forward reference)
  - T67 -> T70: contextual_reference (instance in the evidence; forward reference)
  - T67 -> T71: contextual_reference (instance in the evidence; forward reference)
  - T68 -> T67: logical_prerequisite (T67(3): F^x/J_Z is torsion, so the universal object is F^x/J_Z^k)
  - T69 -> T67: logical_prerequisite (T67 applies once weak connectivity is shown; F^x/J_R trivial)
  - T69 -> T70: contextual_reference (remark: connectivity of non-local domains and of complete DVRs; forward reference)
  - T70 -> T67: logical_prerequisite (remark (b): the proof of T67 applies once two-step accessibility holds)
  - T70 -> T69: logical_prerequisite (remark (b), second proof of T69 uses the unit argument of T69(2); scope: that remark only)
  - T71 -> T69: logical_prerequisite (T69 gives the universal group K^x/(K^x)^k)
  - T77 -> T78: contextual_reference (remark: T78 shows the property is of the schedule, not of the architecture; forward reference)
  - T78 -> T77: logical_prerequisite (T77(1) realizes the dyadic schedules as admissible histories)
  - T81 -> T84: contextual_reference (remark that the criterion is not necessary (T84); forward reference)
  - T83 -> T81: logical_prerequisite (the dichotomy applies T81 in the transcendental branch)
  - T84 -> T81: contextual_reference (remark: T81 is silent for a_j=j)
  - T84 -> T83: contextual_reference (Reading: together with T83)
  - T84 -> T86: logical_prerequisite (general b: the schedule is realized by T86)
  - T86 -> T84: contextual_reference (example only: N_j=b^j has limit L_b, transcendental by T84; not in the proof)

## Unresolved prerequisites and flags

- **U1.** Two false textual edges in the Stage 2 extract: `T57 -> T04` ("ICA-I T04") and `T62 -> T01` ("IAS-I T1") are citations of other programmes. They are removed from `PROOF_DEPENDENCIES.csv` (124 to 122 edges) and the extraction pattern in `scripts/build_tables.py` is corrected; the corrected pattern was checked against all 89 register sections (122 edges, no other difference). The two inherited sources are recorded as external nodes in the notation and crosswalk (T57: ICA-I T04; T62: IAS-I v002 T1).
- **U2.** T48 cites the withdrawn T49 in the table row for independent maps. The row should read T53(b) in the manuscript; the register is frozen.
- **U3.** T46 uses IAS-I v002 T1 in step (d) (inherited, NOT_RERUN). The Stage 2 crosswalk did not list it in `external_inputs`; added. The same input is used by T53, T68 and T69 and, through T46, by every result that uses T46 (T47, T48, T54, T80, ...). The manuscript must show IAS-I v002 T1 as an inherited prerequisite of Chapter 7 and of Chapter 11.
- **U4.** Textual cycles exist (listed above). Among the reviewed theorems every one is closed only by a contextual edge (T39/T42, T44/T45, T67 to T71, T77/T78, and T81/T83/T84/T86, where T84 uses T86 logically and T86 cites T84 in an example). The two cycles of Chapter 4, T26/T29 and T30/T35, were resolved at the level of edges in the Stage 3 follow-up: T26 computes directly what T29 states in general (T26 to T29 is contextual), T29 cites T26 in a consequence remark; T30 cites T35 in a remark on sharpness (contextual), while T35 uses T30 and T26 logically. The logical order is T29, T26, T30, T35. The proofs of T26, T29 and T35 and Proof A of T30 were read for this; Proof B of T30 and the remaining proofs of Chapter 4 are not reviewed, and the complete proof review of Chapter 4 is still required.
- **U5.** T41 uses the census witnesses of T43 (same release, T43 stated after T41): the logical order in Chapter 6 puts T43 before T41.
- **U6.** T52 (Chapter 5 in the Stage 2 proposal) uses T51, and T53 uses T46 (both Chapter 7): see `ASSIGNMENT_REVIEW.md`; both are moved to Chapter 7.
- **U7.** T67: the remark deducing J_{Z[i]}=F^x uses the inherited T58 (and through it IAS-I v002 T1). It is not used in T67(1)-(4). The manuscript states T67 without this remark and gives the remark separately with its dependency.
- **U8.** Classical inputs are cited and not proved in the register: Hensel (T70), local-field unit structure (T71), Liouville (T77, T80), Hermite (T79), Ridout (T81), Mahler-Manin (T84). Schanuel's conjecture appears in no register theorem; it enters only in the Chapter 16 note, as a hypothesis.
- **U9.** T81 uses Ridout's theorem for the implication; the sharpness remark uses T78(3). Chapter 14 must cite T78 for the remark only.
- **U10.** Computational certificates (T40, T43, T45, T46, T67, T84) are recorded as edges; none was re-run for this review (frozen releases were not re-executed). T43(3), the statement for k>20, is not proved and has no certificate.
- **U11.** Of the 19 forward references of the textual extract, 14 come from reviewed or edge-reviewed theorems and were each decided: two are logical prerequisites against numbering (T41 to T43 within v006, T84 to T86 across v011 and v012) and twelve are contextual. The other five (from T08, T11, T20 and two from T74) belong to unreviewed theorems and stay unclassified.

## Edges against chapter order

Edges of class logical_prerequisite or inherited_result whose target has a later primary chapter than its source (Stage 2 assignment): 0. They are resolved in `ASSIGNMENT_REVIEW.md`.
