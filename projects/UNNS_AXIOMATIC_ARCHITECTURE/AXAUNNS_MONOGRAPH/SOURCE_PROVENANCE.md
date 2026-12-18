# Source provenance

Exact references to the frozen sources on which the monograph rests. Nothing in this file is a mathematical statement.

## 1. Authorship and attribution

All material is the work of the UNNS Research Collective. Independent reviews of individual releases are cited as "the independent reviews" in the release records; they are not authors of any registered result.

## 2. Frozen research baseline

| Item | Reference |
|---|---|
| Research programme | UNNS_AXIOMATIC_ARCHITECTURE, release series AXA-I |
| Releases | v001, v002, v003, v004, v005, v006, v007, v008, v009, v010, v011, v012 (frozen) |
| Registered results | AXA-T01 to AXA-T89 (contiguous; each identifier once) |
| Open problems | AXA-O01 to AXA-O50 (final states in OPEN_PROBLEMS.md) |
| Corrections | CORRECTION_REGISTER.md (78 entries) |
| Release folders | `UNNS_AXIOMATIC_ARCHITECTURE/investigations/AXA_I_v001` … `AXA_I_v012`, each with REGISTER.md, MANIFEST.json, RELEASE_NOTES.md, SOURCE_PROVENANCE.md, `results/`, `scripts/` |
| Hash record | `FROZEN_SOURCE_HASHES.csv` (SHA-256 of every file listed in the twelve MANIFEST.json files) |

### Repository states

The repository is `ukbbi/UNNS`, branch `main`.

| Commit | Role |
|---|---|
| `5754abcc871c4e9eb2fd7886d4d674df7d4de323` | Reference baseline for this monograph. Adds the 73 result datasets (CSV) of AXA-I v001 to v012 to the earlier state; no existing file modified or deleted |
| `8d168e03` | Earlier repository state; historical text reference only (it lacks the 73 result datasets) |
| `3a56310c76259ad6238a6b7dc52d05c22c772d57` | Commit pinned in the source records of the early releases; inherited earlier foundations stay pinned to it (the frozen reference collection is not altered) |

The text of every release is identical in the commits 8d168e03 and 5754abcc; the only difference is the added result datasets. When the monograph cites a result dataset, the reference is to the file in commit 5754abcc.

## 3. Verification status of frozen content

| Content | Status in this workspace |
|---|---|
| Release verifiers (each release has its own generator and independent verifier) | Results of the releases are preserved; the verifiers are NOT_RERUN here except the hash check of `scripts/verify_workspace.py` |
| Results marked INHERITED in the registers | NOT_RERUN; credit stays with the source named in the register |
| Novelty of any result | Not assessed |
| Hash integrity of the frozen releases | Checked by `scripts/build_tables.py` and `scripts/verify_workspace.py` against the MANIFEST.json files |

### Hash changes made after release (formatting only)

The REGISTER.md files of v003, v005, v008 and v010 were repaired for GitHub rendering of formulas (CORRECTION_REGISTER.md, Section C) and their MANIFEST.json hashes updated. No other file of any release was changed. The hashes in `FROZEN_SOURCE_HASHES.csv` are those of the repaired files.

## 4. Inherited and external sources named in the registers

| Source | Where used |
|---|---|
| ANS-I v014, theorem ANS-T47 | AXA-T36, part 1 (composition law, equivalent form) |
| IAS-I v001 (T5 and the remark after it) | Control identity for AXA-T40 (C-v006-03) |
| IAS-I v002, theorem T1 (inherited, NOT_RERUN) | Seed $`[2]=0`$ in AXA-T53, T57, T58, T69 |
| IAS-I v003, theorem T2 | Intrinsic definition of the continuation $`s(x)=4x`$ (C-v002-01) |
| IAS-I v006, item C2.1 | Related result cited at AXA-T37, T38 |
| BIA-I v002 (BIA-14), BIA-I v003 (BIA-22) | AXA-T62 for $`k=2`$ (known); distinction of $`\mathbb Z_2[i]`$ and $`\mathbb Z_2[\sqrt2]`$ (C-v010-07) |
| Classical results (Liouville, Hermite, Ridout, Mahler, Nesterenko; Hensel's lemma; structure of units of local fields; unique factorization in $`F[T]`$) | Cited by author and journal as in the release SOURCE_PROVENANCE.md files; not re-proved; see Appendix B |
| Mahler–Manin theorem | Barré-Sirieix, Diaz, Gramain, Philibert, Invent. Math. 124 (1996), 1–9 (as cited in v012) |

The per-theorem external inputs are listed in the `external_inputs` column of `THEOREM_CROSSWALK.csv`.

## 5. Where each deliverable comes from

| File | Origin |
|---|---|
| `THEOREM_CROSSWALK.csv` | Extracted from the REGISTER.md files (identifiers, titles, releases, status, provenance, flags, line numbers, hash of the source file); editorial columns (class, chapters, external inputs) from the dictionaries in `scripts/build_tables.py` |
| `PROOF_DEPENDENCIES.csv` | Extracted: textual citations of earlier or later AXA theorems inside each register section; not a proof graph |
| `OPEN_PROBLEMS_EXTRACT.csv` | Extracted: last register line in which each open-problem identifier appears |
| `FROZEN_SOURCE_HASHES.csv` | Computed from the files listed in the MANIFEST.json files |
| `generated/chNN_registry.tex` | Generated from the crosswalk; included by the chapter files |
| `PROOF_DEPENDENCY_GRAPH.csv` | Stage 3: reviewed edges (decision dictionary in `scripts/build_dependency_graph.py`) with the textual citation kept in a separate column; external edges classified as classical, inherited, certificate or contextual |
| `stage3/CORRECTION_AUDIT.csv`, `.md` | Stage 3: the 78 entries audited against the frozen CORRECTIONS.md and the earlier registers (`scripts/build_correction_audit.py`) |
| `stage3/NOTATION_SOURCE_CHECK.csv` | Stage 3: notation-source attributions checked against the registers (`scripts/check_notation_sources.py`) |
| `stage3/evidence/*.json` | Stage 3: outputs of the review scripts (exact checks) |

## 6. Materials not received

The master specification file was not part of the material imported into this workspace. The proofs of the two mathematical supplements (EDITORIAL_NOTES.md, Section 5) were received with the Stage 3 packet and are reviewed in `stage3/SUPPLEMENT_A_REVIEW.md` and `stage3/SUPPLEMENT_B_REVIEW.md`; they are not part of the frozen sources, and nothing in the crosswalk depends on them.

## Differences of treatment in the manuscript (Stage 4)

| Result | Register | Manuscript |
|---|---|---|
| T11 (global degree comparison is not first-order definable) | stated relative to the inherited locality theorem, whose hypotheses were not matched to the application | proved from the classical Gaifman locality theorem and the composition theorem for first-order types over disjoint unions; parameters allowed; the statement asserted is the same non-definability |
| T15, T16 | proved relative to the inherited uniqueness of the neighbour for states with at least three divisors | version 0.3.1: the uniqueness of the neighbour is deduced in the text from the inherited coincidence theorem (source: Intrinsic Architecture, section The coincidence theorem), so T15 and T16 are deductions from a cited inherited result and no longer rest on an unresolved assumption; the finite check is an illustration only |
| selection of the compatible continuation for every k >= 2 (no register identifier) | not a registered result | stated in the text as a corollary of two inherited theorems (atomicity; the translation determined by the order), with the sources listed in `stage4/STAGE4_CORRECTION_PASS.md`, Section 4; inherited, NOT_RERUN |

| composition law of partial transformations (Chapter 5) | T36 states it in the register's right-to-left convention | inherited in an equivalent form (bicyclic form, direct sum over the primes) from Analytic Structures of the UNNS Substrate, first investigation, fourteenth release, section "Composition of words" (blob 71c334a14f53eed3cc07d105dc3f341a5c69a982); stated in execution order and proved equivalent by valuations in the text |
| T43 part 3 (fibre of the separated pair) | superseded by T45 (C-v007-01) | the text proves the whole fibre of the pair for every degree by the parametrization and an enumeration |
| weak connectivity of the nesting graph (Chapter 8) | proved in the second release of the intrinsic-architecture investigation (`projects/UNNS_INTRINSIC_ARCHITECTURE/IAS-I/IAS-I_v002/PROOFS.md`, section "Connectivity", Theorem 1, blob ebda7263288b848c724fc7ef0cd21214dbab0e11, commit 3a56310c76259ad6238a6b7dc52d05c22c772d57) | inherited; the proof is reproduced in the text and marked as inherited; the bibliography entry carries the section and blob |
| two-sorted representations (Chapter 8; T49 and T53) | the formulation of T49 in the frozen seventh release is withdrawn and replaced by T53(b) of the eighth release (C-v008-01, C-v008-03) | the text contains the corrected statement only, proved afresh, with the common-source repair |
| three-component fibre (Chapter 6, Example 6.17) | sixth-release census file `results/separated_fibres.csv`, commit 5754abcc871c4e9eb2fd7886d4d674df7d4de323, blob e7675bbe0c3420c6f392f5fe1dad7f9e8349919e | reproduced by an independent exhaustive search with exact arithmetic |
| common source over an integral domain (Chapters 9 and 10) | T58 and T63 use the common-source wording refined in the ninth release (C-v009-02) | the text uses the product source of the demands of both histories, valid in every integral domain, and checks admissibility explicitly |
| abstract isomorphism type of the Gaussian group (Chapter 9) | the reading of T59 in the frozen eighth release (all these groups abstractly sums of Z/k) is withdrawn in the ninth release (C-v009-01) and replaced by T60 | the text contains T60 only: isomorphic to the integer group iff 8 does not divide k, proved by absorption and by the divisibility property |
| raw-state recurrence in the Gaussian architecture (Chapter 9) | recorded in the register as not verified | stated with an elementary proof (label -2 and label 1), checked by exact computation |
| quadratic collapse vertex and directed diameter 2 (Chapter 10) | binary-architecture investigation: `projects/UNNS_BINARY_ARCHITECTURE/investigations/BIA_I_v001/REGISTER.md` (blob 9a30c27ec1436d4e07b1605701cef9160122b92d) and `BIA_I_v002/REGISTER.md` (blob d10e906b8d8786358110466046c795775a0cf1ba), commit 3a56310c76259ad6238a6b7dc52d05c22c772d57 | inherited, degree 2 only; the elementary two-step passage through the zero state and the collapse theorem for every k are proved in the text |

| general representation theorem and translation-ratio subgroup (Chapter 11) | T67 (tenth release); the register leaves the group property under weak connectivity open (O41) | answered in the manuscript (version 0.9.0, Theorem 11.6) without torsion hypothesis; no new identifier; the frozen register is unchanged |
| signed integers, local domains, complete discrete valuation rings, local fields (Chapter 11) | T68 to T72 | written afresh; the structure theorem of the multiplicative group of a local field is classical and cited; the quadratic case of two-step accessibility is contained in the binary-architecture investigation |
| collapse of the completed relation over any commutative ring (Chapters 10 and 11) | T66 (left cancellation, dyadic) and T73 (general) | Chapter 10 proves the collapse for every monoid-valued representation; Chapter 11 states the ring form |
