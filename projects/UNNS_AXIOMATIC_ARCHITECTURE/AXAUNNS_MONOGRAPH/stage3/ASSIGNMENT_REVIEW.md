# Review of chapter assignments, appendix titles and notation sources (Stage 3)

Scope: the 89 chapter assignments of `THEOREM_CROSSWALK.csv`, the seven appendix titles, and the Source column of `NOTATION.md`, each checked against the frozen registers. Mechanical checks are in `scripts/build_assignment_review.py` (run result: OK) and `scripts/check_notation_sources.py` (output `NOTATION_SOURCE_CHECK.csv`). Frozen text was not changed.

## 1. Chapter assignments

Method. Each theorem has exactly one primary chapter and, where useful, secondary chapters. The Stage 2 assignment was a proposal. In Stage 3 it was checked for (a) completeness and parts, (b) agreement of content with the chapter title as given in the specification, and (c) order: a result must not stand in an earlier chapter than a result its proof uses. Check (c) uses the reviewed dependency graph, not citations.

Results.

| Check | Result |
|---|---|
| Identifier set | T01 to T89, each once; T49 is retained as withdrawn |
| Parts | chapters 1 to 4 in Part I, 5 to 8 in Part II, 9 to 11 in Part III, 12 to 14 in Part IV, 15 to 17 in Part V; every row agrees |
| Primary counts | Ch 1: 6, 2: 12, 3: 6, 4: 11, 5: 3, 6: 8, 7: 6, 8: 4, 9: 4, 10: 6, 11: 7, 12: 3, 13: 5, 14: 4, 15: 4; Chapters 16 and 17 have no primary result |
| Logical prerequisites in a later chapter | two found in the Stage 2 proposal (T52, T53), none after the change |
| Logical prerequisites against numbering inside a chapter | T41 uses T43 (Chapter 6); T84 uses T86 (Chapter 13, earlier chapter). Presentation order is fixed accordingly |
| Textual citations of unreviewed theorems pointing to a later chapter | none |

Changes.

1. **T52 (failure of left cancellation; no zero) moves from Chapter 5 to Chapter 7.** Its proof uses T51(c), which lies in Chapter 7. Chapter 5 keeps a secondary pointer.
2. **T53 (left cancellation suffices; corrected two-sorted theorem) moves from Chapter 5 to Chapter 7.** Part (a) is T46 under a weaker hypothesis and reuses its proof; T46 lies in Chapter 7. Secondary chapters: 5, 8 (T48 and T49 refer to it) and 17.

Chapter 5 then holds T36 to T38 and points to T46, T52 and T53 in Chapter 7. The change does not affect any statement; it affects the order of presentation only.

Confirmed without change (borderline cases examined): T49 stays in Chapter 8 (it is the withdrawn statement whose replacement T53(b) is in Chapter 7; Chapter 8 cites the replacement). T56 stays with T44 and T45 in Chapter 6: its register text states T44 as a special case and does not use it. T80 stays in Chapter 15 although it has the earliest release of that chapter, because it prepares T88 and T89 (it uses T46 of Chapter 7 and T77 of Chapter 13, both earlier). T85 and T86 stay in Chapter 13 (T86 uses T85; T84 in Chapter 14 uses T86). T75 and T76 stay in Chapter 12 and are read again in Chapter 16 as secondary material.

Counterexamples AXA-C01 to AXA-C05 (v001, v002) are not theorems and are not in the crosswalk. They belong to Chapter 2 (continuation properties P, I, X, F and degree-based selection).

Original status of T01 to T29. The registers of v001 to v004 have no status table. The crosswalk therefore keeps three separate things: `register_status` (what the register tabulates; empty for 28 of T01 to T29, and T12 carries the single entry "✓", provenance "guaranteed"), `status_basis` (the reason a status is absent: "no original status table in the register (v001 to v004); no status assigned"), and `independent_proof_review` ("not recorded" for all 89 theorems). No status has been assigned retroactively and no independent proof-review decision exists for any registered theorem: Stage 3 reviewed the supplements, the correction register and the dependency structure, and did not re-derive the proofs of the registered theorems. A review decision for T01 to T29 remains a decision of the Collective.

## 2. Appendix titles

| Appendix | Title | Review |
|---|---|---|
| A | Notation and Conventions | confirmed; sources are `NOTATION.md` and the conventions paragraphs |
| B | Classical Results Used | confirmed; content is the list of classical inputs of the dependency graph (Liouville, Hermite, Ridout, Mahler-Manin, Hensel, local-field unit structure) and the classical inputs found in unreviewed theorems (Hensel in T61 and T62, Dirichlet in T65); Nesterenko appears in an example only |
| C | Universal Constructions | confirmed |
| D | Valuation Theory and Local Fields | confirmed (T57 to T73) |
| E | Computational Verification Protocol and Result Data | confirmed; the 73 result datasets are in repository commit 5754abcc; certificates are edges of the dependency graph |
| F | Corrections, Withdrawals and Provenance | confirmed; holds the audited correction register |
| G | Open Problems | confirmed; 50 identifiers in `OPEN_PROBLEMS_EXTRACT.csv` |

No appendix was added. Supplements A and B are not appendices and carry no number until the Collective records acceptance.

## 3. Notation sources

The Source column of `NOTATION.md` was checked against the registers: for each symbol the first register line containing it was located (`NOTATION_SOURCE_CHECK.csv`). The script checks 30 entries (some symbols are split into finer entries than the table of `NOTATION.md`): 25 agree with the release first named, 5 differ (the finer entries for $`\perp_k`$, $`A`$ with $`Q`$, $`B`$, $`U_k`$ and $`G_k^{\mathrm G}`$). The attributions of the table were refined as follows.

| Symbol | Earlier attribution | Finding |
|---|---|---|
| degree $`k\ge2`$ | v005 | the nesting graph for $`k\ge2`$ is defined in v001; v005 (C-v005-01) is the clarification about $`k=1`$ |
| $`r_N`$ | v001 | the formula is in v001 without a name; the symbol $`r_N`$ appears in v003 for $`k=2`$ and $`r_N^{(k)}`$ in v004 |
| $`\perp_k`$ | v001, v005 | step in arrow notation in v001; $`\perp`$ in v003 for $`k=2`$; $`\perp_k`$ in v004 |
| $`A(w)`$, $`Q(w)`$, $`\rho_k=AQ^k`$ | v003 | v005; $`\prod(N+1)`$ first in v006 (T43), written $`B`$ from v007 |
| $`\mathsf M_k`$ | v005 | $`\mathsf M`$ in v003 for $`k=2`$; $`\mathsf M_k`$ in v005 |
| $`U_k`$ | v008 | named in v007 (AXA-O32, as a presentation); the theorems are v008 |
| $`G_k^{\mathrm G}`$ | v008 | v009 (T60); v008 T59 writes the Gaussian quotient as $`K^\times/(K^\times)^k`$ |
| identifiers AXA-Cnn | "data note" | counterexamples (C01 in v001, C02 to C05 in v002) |

The text search has limits: it finds the first line with a pattern, so a symbol used earlier under another spelling is found only if the pattern allows it. The attributions above were read in the register lines.
