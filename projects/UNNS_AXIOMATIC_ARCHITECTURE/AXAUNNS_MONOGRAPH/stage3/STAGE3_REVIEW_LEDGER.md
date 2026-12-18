# Stage 3 review ledger

**UNNS Research Collective.** Workspace AXAUNNS_MONOGRAPH, version 0.2.1 (0.2 plus the follow-up of Section 11). Scope: mathematical and editorial review before the writing of Part I. No prose chapter is written or authorized by this stage. The structure stays at 5 parts, 17 chapters, 7 appendices. T01 to T89 are preserved, T49 stays withdrawn, and no frozen file is changed.

Reference baseline: repository commit `5754abcc871c4e9eb2fd7886d4d674df7d4de323` (adds the 73 result CSVs). Earlier inherited foundations stay pinned to `3a56310c76259ad6238a6b7dc52d05c22c772d57`. Computational verification of the frozen releases is NOT_RERUN. Novelty is not assessed.

**Reading rule for this ledger.** All decisions below are editorial-review decisions of this workspace. No independent referee has read any of the material; where the ledger says "reviewed", it means checked line by line against the registers and, where stated, by exact computation.

## 1. Deliverables

| Packet item | Deliverable | Location |
|---|---|---|
| 1 Supplements A and B | two separate review records with explicit decisions | `SUPPLEMENT_A_REVIEW.md`, `SUPPLEMENT_B_REVIEW.md` |
| 2 Proof-dependency graph | reviewed graph, review report | `../PROOF_DEPENDENCY_GRAPH.csv`, `DEPENDENCY_REVIEW.md` |
| 3 Assignments, appendices, notation sources | review report, notation check, corrected crosswalk and notation file | `ASSIGNMENT_REVIEW.md`, `NOTATION_SOURCE_CHECK.csv`, `../THEOREM_CROSSWALK.csv`, `../NOTATION.md` |
| 4 Audit of the 78 corrections | audit table, amended register | `CORRECTION_AUDIT.csv`, `CORRECTION_AUDIT.md`, `../CORRECTION_REGISTER.md` |
| 5 Chapter 16 note | standalone note with exact certificates | `CHAPTER16_NOTE.md`, `.tex`, `.pdf`, `evidence/chapter16_certificates.json` |
| 6 Manifest hygiene | caches, spare archives and unrelated folders outside the manifest | `../scripts/make_manifest.py` (unchanged skip rules); see Section 9 |

## 2. Decisions on the supplements

| Supplement | Decision | Scope of the decision |
|---|---|---|
| A (universal image group under weak connectivity) | **accepted** | The argument works modulo $`J`$ and lifts through the inverse $`a^{k-1}b^{k}`$. The torsion hypothesis of T67(3) becomes unnecessary and the first question of AXA-O41 is answered; the remainder of AXA-O41 stays open. |
| B (marking non-identifiability) | **accepted with scope** | Valid in the unrestricted marking model of T86. The finite and empty marking cases use the eventually-constant-normalization convention; $`L_\emptyset=1`$ lies outside the range $`x>1`$ of T78; $`H_k`$ depends on $`k`$. It resolves only the non-identifiability branch of AXA-O49, in that model; the restricted model is recoverable; AXA-O48 is untouched; transcendence of the limits rests on T81 and was not re-derived. |

Both supplements stay unnumbered. The registers (crosswalk, correction register, open-problem extract) are **not** updated for them; the update takes place only after the Collective accepts the two reviews (the effect on the registers is listed in Section 6 of each review). Exact checks: `scripts/review_supplement_b.py` (checks C1 to C7, all pass) and `scripts/review_supplement_a.py` (instance check of the inverse formula, pass). The Supplement A script exercises no new case: no weakly connected architecture with non-torsion $`F^{\times}/J`$ is treated in the registers (`new_case_exercised: false`).

## 3. Correction audit (78 entries plus the code correction)

77 numbered table rows (v002: 8, v004: 7, v005: 3, v006: 6, v007: 4, v008: 7, v009: 6, v010: 12, v011: 11, v012: 13) plus the separately reported code correction `C-v006-07` give the 78 identifiers; the audit script fails if a row has no entry or an entry has no row. Result: **74 confirmed, 4 amended, 0 rejected.** No identifier was renumbered. Amended entries of `CORRECTION_REGISTER.md`:

| Entry | Amendment |
|---|---|
| C-v004-05 | names the inherited source IAS-I v001 T3 |
| C-v006-02 | records the bicyclic-monoid qualification and IAS-I v006 C2.1 |
| C-v010-03 | the group formula is correct for all $`k`$; only the countermodel is restricted to odd $`k`$ |
| C-v011-05 | its reasoning is withdrawn in part by C-v012-01 |

Section D, item 3 of the register lists C-v010-01, C-v011-03 and C-v012-09 as not adopted, with a note on C-v011-05. For each entry the audit gives the verbatim correction, the location of the original claim, the corrected statement used in the manuscript and its source location (`CORRECTION_AUDIT.csv`). Locators for files that were not available for reading (source-provenance files and scripts) are given by name only.

## 4. Dependency graph

43 theorems reviewed (every theorem with primary chapter 5, 6, 7, 8, 11, 14, 15 or 16, plus T75 to T79, T85 and T86), and in the 0.2.1 follow-up the edges of T26, T29, T30 and T35 (the two Chapter 4 cycles; edge-level review only). The graph has 144 edges: 49 logical prerequisites, 4 inherited results, 7 classical inputs, 7 computational certificates, 39 contextual references, and 38 edges of unreviewed theorems left `unclassified`. Textual citations are kept in their own columns and never create a logical edge.

- **Logical cycles: none.** Textual cycles exist (T26/T29, T30/T35, T39/T42, T44/T45, T67 to T71, T77/T78, T81/T83/T84/T86). Each is closed only by a contextual edge. T26/T29 and T30/T35 were decided in the 0.2.1 follow-up (Section 11); the complete proof review of Chapter 4 is still required before it is written.
- **Unresolved prerequisites and flags:** U1 to U11 in `DEPENDENCY_REVIEW.md`. The ones that change the manuscript:
  - U1: two false textual edges removed (`T57 -> T04` and `T62 -> T01` cite other programmes); `PROOF_DEPENDENCIES.csv` now has 122 edges.
  - U2: T48 cites the withdrawn T49; the manuscript reads T53(b).
  - U3: T46 uses the inherited IAS-I v002 T1; added to the external inputs of T46, T53, T68 and T69.
  - U5: in Chapter 6, T43 precedes T41.
  - U10: the certificates of T40, T43, T45, T46, T67 and T84 were not re-run; T43(3) for $`k>20`$ has no proof and no certificate.
- Two logical prerequisites run against the numbering (T41 to T43, T84 to T86).

## 5. Chapter assignments, appendices, notation

- Assignments: T01 to T89 each occur once; parts are consistent; no logical prerequisite lies in a later chapter after the reassignment. **T52 and T53 move from Chapter 5 to Chapter 7** (they use T51 and T46). T23 is class `corrected;inherited_part`. Primary counts per chapter 1 to 15: 6, 12, 6, 11, 3, 8, 6, 4, 4, 6, 7, 3, 5, 4, 4.
- Appendix titles A to G are confirmed; the appendix files now say "Title confirmed in Stage 3; the text is not yet written" with the content line.
- Notation sources: 30 entries checked, 25 agree and 5 differ; the five were corrected in `NOTATION.md` (degree $`k\ge2`$ from v001; $`r_N`$ formula v001, symbol v003, $`r_N^{(k)}`$ v004; $`\perp`$ v003 and $`\perp_k`$ v004; $`\prod(N+1)`$ v006 and $`B`$ from v007; $`M`$ v003 and $`M_k`$ v005; $`U_k`$ named in v007 with theorems in v008; $`G_k^{G}`$ v009). Identifiers `AXA-Cnn` are counterexamples.
- **T01 to T29.** The registers of v001 to v004 have no status table. The crosswalk records this as "no original status table in the register" (`status_basis`), which is not a proof-review decision. The column `independent_proof_review` reads "not recorded" for all 89 results. No source status is assigned retroactively.

## 6. Chapter 16 note

Unconditional (U1 to U5), conditional (C1 to C4, each introduced by "Assuming Schanuel's conjecture") and open (P1 to P5) statements are separated. The unconditional core is the log-rank identity $`\dim_{\mathbb Q}\operatorname{span}\{\log Q_i\}=\operatorname{rank}V`$ with exact certificates; the transcendence-degree identity is conditional. Section 16.5 is "(conditional)"; Section 16.8 is "Conditional results and their separation". No new investigation release; no manuscript theorem number assigned. Certificates: 208 families (8 named and 200 random), all five parts of each certificate pass. The product relation question for $`\prod(1+2^{-j})`$ and $`\prod(1+3^{-j})`$ is recorded as undecided.

## 7. Verification actually performed

| Check | Result |
|---|---|
| Exact checks of Supplement B (prefix identities, telescoping, interval order, inequality for $`j\le14`$, growth coordinate for $`m\le40`$, random subsets) | pass |
| Instance check of the inverse formula of Supplement A, $`R=\mathbb Z`$, $`k=2,\dots,8`$, 3,500 integers | pass |
| Correction audit: 78 entries, table rows equal audit identifiers | pass |
| Dependency graph: reviewed theorems have no undecided textual edge; logical graph acyclic over all 89 theorems | pass |
| Assignment checks (once each, parts, chapter order) | pass |
| Notation source check, 30 entries | 25 agree, 5 corrected |
| Chapter 16 certificates, 208 families | pass |
| Workspace verifier (`scripts/verify_workspace.py`) | see the report accompanying the delivery |
| Typeset skeleton and Chapter 16 note | compiled without errors |

## 8. Checks skipped, and limits

- No independent referee has read any supplement, the dependency review, or the Chapter 16 note.
- The frozen releases, their verifiers and their certificates were not re-run; inherited results are NOT_RERUN.
- Supplement A: the new case is not exercisable on the registered examples. Supplement B: transcendence of the limits rests on T81 and was not re-derived.
- Proofs of the theorems left unreviewed in the dependency graph (the 38 `unclassified` edges) were not read in this stage.
- Schanuel-dependent statements cannot be tested and were not tested.
- Transcendence of the products in the Chapter 16 note was taken from T77, T81, T84; Ridout and Mahler–Manin are cited, not proved.
- The frozen reference collection and the global ignore policy were not touched.

## 9. Files outside the manuscript manifest

The manifest skips interpreter caches, build output, auxiliary LaTeX files and archives. Spare archives, interpreter caches and unrelated local folders in the project folder are not part of the workspace and are not to be committed to the repository.

## 10. Next steps (for the Collective)

1. Decide on the two supplement reviews (accept, accept with scope, request corrections).
2. If accepted: add the two crosswalk rows with fresh identifiers, update the open-problem extract (AXA-O41, AXA-O49) and the register entries listed in Section 6 of each review.
3. Review the Chapter 16 note; decide whether the open question P1 stays in Chapter 16 as a research direction.
4. Complete the proof review of Chapter 4 before it is written (the cycles themselves are resolved, Section 11).

## 11. Follow-up, version 0.2.1

Recorded in `EDITORIAL_FOLLOWUP.md`:

- **Public vocabulary.** The public sources contain no research identifiers; the generated registry tables are no longer input by the LaTeX build; `scripts/check_manuscript.py` enforces the rule (source scan, optional scan of compiled text, self-test with two deliberate violations). The rule is Section 11 of `EDITORIAL_NOTES.md`.
- **Protected skeleton.** `scripts/make_skeleton.py` refuses to run when a target file has lost its skeleton marker; the normal build (`RUN_MONOGRAPH.bat`) checks and typesets only; the table generators run from `RUN_RESEARCH_TABLES.bat`.
- **Chapter 4 cycles.** T26/T29 and T30/T35 are contextual-only cycles: the logical order is T29, T26, T30, T35. Five edges added to the dependency graph (verified against the register text).
- **Chapter 16 refinements.** Upper bound argument stated without auxiliary roots; the example with limits $`2`$ and $`L'`$ has $`1\le\tau\le3`$ unconditionally and $`2\le\tau\le3`$ assuming Schanuel's conjecture; the representational equivalence of the real form is unconditional, the inequality is conditional. The note itself is unchanged.
- **Verifier.** 30 checks (adds the manuscript-vocabulary checks, the skeleton-protection check and the twelve release manifests in the frozen-hash check).
- **Skeleton typeset:** 61 pages, no overfull or underfull boxes (two chapter titles received short running heads); the compiled text contains no research identifiers.

## 12. Later records

The Chapter 4 proof review is recorded in `CH04_PROOF_REVIEW.md`. Stage 4 (Chapters 1 and 2) is recorded in `../stage4/STAGE4_RECORD.md`. Neither changes a decision of this ledger.

