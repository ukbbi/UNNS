# Stage 4 correction pass: Chapters 1 and 2 (version 0.3.1)

**UNNS Research Collective.** Supporting record. It is not part of the public manuscript and may use the research identifiers that the manuscript does not.

## 1. Occasion and scope

Version 0.3.0 was accepted as the working baseline. The editorial memo and the independent review of version 0.3.0 asked for a focused correction pass on Chapters 1 and 2 before Chapters 3 and 4 are written. The pass has two parts: (A) grounding the text explicitly and continuously in the UNNS Substrate, and (B) mathematical corrections. No frozen file is changed, no new theorem identifier is assigned, and no independent line-by-line proof review of Chapters 1 and 2 is claimed.

## 2. Grounding in the Substrate (A)

| Requirement | Where it is met |
|---|---|
| introduce the Substrate explicitly | `parts/introduction.tex`, section "The UNNS Substrate" |
| scientific introduction | the five sections: The UNNS Substrate; Nesting and recurrence; The problem of mathematical axioms; Representation and structural necessity; Scope of the investigation |
| distinguish the Substrate from a realization; positive-integer nesting is the initial environment | Introduction, first section; Chapter 1 opening |
| rewrite the opening of Chapter 1 | opening of `chapters/ch01.tex` (the suggested opening, adapted: Substrate as subject; principal question; the five levels; "We begin with the positive-integer realization of the UNNS Substrate, governed by the generalized nesting law"; structures as representations and analytical constructions) |
| restore the foundational motivation of Chapter 2 | opening of `chapters/ch02.tex` (succession as a consequence of the generative organization, not a postulate; the graph as the representation that retains the pattern of continuations) |
| explain the role of abstract representations | Introduction ("Representation and structural necessity"); Remark on the graph as a representation in Chapter 1; what each level forgets |
| chapter-level continuity | each chapter opens by naming the property of the Substrate investigated and closes with a section "What the mathematics shows about the Substrate" (Section 1.9, Section 2.11) |
| part framings | Introduction, "Scope of the investigation" (not part titles) |
| no attribution of a realization property to the Substrate without hypotheses | Introduction and chapter openings; Section 2.11 states "in this realization" |

The introduction is a public-manuscript file under `parts/`; the vocabulary checker scans it (`parts/` is a public directory).

## 3. Mathematical corrections (B)

| # | Correction | Text |
|---|---|---|
| 1 | shared-neighbour uniqueness for tau(x) >= 3 is deduced from the inherited coincidence theorem; the earlier "inherited uniqueness" statement and the assumption in the reconstruction theorem and the chain are removed; the finite check (x <= 1500) is an illustration only | Theorems 2.27 (inherited coincidence) and 2.28 (uniqueness, with proof); Theorems 2.30 and 2.37, Corollary 2.38 and Theorem 2.42 no longer assume anything; Theorems 2.31 to 2.34 are the all-degree selection |
| 2 | selection of the compatible continuation holds for every k >= 2: atomicity (inherited), edges are covers (proved from atomicity), the translation theorem (inherited), the corollary for edge-following and edge-preserving maps; the earlier statement that k >= 3 is open is removed; first-order definability for k >= 3 remains open; "structural determination is not first-order definability" is a principal conclusion | Section 2.7; Section 2.10 (subsection); Section 2.11 |
| 3 | "logically independent" replaced by "express distinct mathematical questions"; the remark that a defining formula supplies a selecting condition under the unrestricted definition, and that stricter necessity must fix the permitted conditions | Section 2.1 |
| 4 | degree-rhythm recovery: increments give k, C, a mod (k-1); the absolute degree gives a; the odd part is not recovered; table | Corollary 1.32 and the table after it |
| 5 | non-injectivity witnesses for every k >= 2: (1,2),(2,1) and (1,1,2),(1,2,1); the quadratic examples are illustrations | Proposition 1.20 (non-injective), Example, Proposition levels(3) |
| 6 | terminology: "multiplier" only for rho_k(w); "label multiset" for the unordered data; the ordered word, the label multiset and the multiplier are three notions | Definition of the label multiset and multiplier; "content" no longer used |
| 7 | induction on a generated successor carrier is not first-order Peano arithmetic and says nothing about addition or multiplication | Remark 2.41 in Section 2.9 |
| 8 | locality provenance: the general statement is credited to the inherited result and to Gaifman; the specialization is not presented as independent novelty | Section 2.5, after the theorem |
| 9 | finite ratios: "increases afterwards" restricted to the computed range | Remark after Proposition 2.9 |
| 10 | bibliography: references by title and section name; the source pins may also be cited publicly under the clarified editorial policy | `bibliography.tex`; Section 4 below |
| 11 | crosswalk and concordance: new links are source links, not an independent proof review | `THEOREM_CROSSWALK.csv` unchanged in meaning; `stage4/MANUSCRIPT_CONCORDANCE.csv` |

Numbers in this table are those of the compiled version 0.3.1; the concordance is the authoritative list and is refreshed from the auxiliary file by `scripts/refresh_concordance_numbers.py`.

## 4. Inherited sources and pins (supporting record only)

The public text cites the companion monograph "Intrinsic Architecture of the UNNS Substrate" (UNNS Research Collective) by title and by section name. The pins are recorded here for traceability. The former public-text restriction on hashes and ordinary provenance words has been withdrawn; exact pinned references may be used in the bibliography and notes.

| Statement in the text | Source section (title) | Source file at the pinned commit |
|---|---|---|
| nesting multipliers are atoms | The nesting ratios are the atoms | `projects/UNNS_INTRINSIC_ARCHITECTURE/IAS-I/IAS-I_v001/PROOFS.md` (blob size 24246 bytes) |
| the translation is determined by the order | The translation is determined by the order | `.../IAS-I_v002/PROOFS.md` (21667) |
| coincidence theorem | The coincidence theorem; Arithmetic maps in the bare order | `.../IAS-I_v003/PROOFS.md` (23846) |
| no first-order formula over covers orders an infinite set; no individual state is definable for k >= 3 | What no first-order formula over covers can order; Reach and limit of the covering relation | `.../IAS-I_v004/PROOFS.md` (27833) and `.../IAS-I_v003/PROOFS.md` |

Pinned commit: `3a56310c76259ad6238a6b7dc52d05c22c772d57` of the read-only clone of ukbbi/UNNS (clone HEAD `5754abcc871c4e9eb2fd7886d4d674df7d4de323`). Review state of the source results: PENDING in their own files; NOT_RERUN here.

Reading of the statements, as used: the coincidence theorem (v003 T1) is exactly the statement quoted in the text; the atomicity theorem (v001 T3) and its corollary on one history; the translation theorem (v002 T4, with L2 and L3) with hypothesis "covers, preserving covers", which is the hypothesis (EC), (EP) once edges are identified with covers.

## 5. Terminology decisions

- The least admissible source of a history is written delta_k(w) and called the least source; the letter D is reserved for the outgoing degree (the registers of releases v006 onward write D(w) for the least source, and the manuscript does not).
- "Content" is no longer used; the multiplier is rho_k(w); the unordered data is the label multiset.

## 6. Evidence added

`scripts/chapters_1_2_checks.py`, Section 12 (all passed, 0 failures):

| Check | Range |
|---|---|
| non-injectivity witnesses | k = 2,...,12 |
| rhythm recovery (k, C, a mod (k-1), a) | k = 2,...,7; a < 25; ten odd parts; 1500 trajectories |
| d = x never admissible in the coincidence application | 18497 cases, x <= 3000 |
| atomicity (two-factor products) | k = 2,...,6 |
| two-step separation r_1 r_f != r_a r_e | k = 2,...,6; a < 120, e < 360, f < 4000 |
| top-label obstruction, finite range (illustration of an asymptotic lemma) | k = 3: 1400 cases; k = 4: 88; k = 5: 9 |

Exact checks of the cited inherited statements do not re-prove them, and the inherited results remain NOT_RERUN. The finite top-label check is an illustration; the cited theorem rests on the asymptotic argument of the source.

## 7. Not claimed

- No independent proof review of Chapters 1 and 2.
- No assessment of novelty.
- First-order definability of the label-one continuation for k >= 3: open, stated beside the theorem.

## 8. Next unit

Chapters 3 and 4 as one unit, after acceptance of this pass: Chapter 3, "The Elementary Laws of Generative Operations"; Chapter 4, "Persistence and Structural Decomposition", following the proof order of the Chapter 4 review (`stage3/CH04_PROOF_REVIEW.md`). No new research release is required.
