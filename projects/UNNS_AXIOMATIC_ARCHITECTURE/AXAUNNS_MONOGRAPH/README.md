# AXAUNNS_MONOGRAPH

Workspace for the monograph **The Axiomatic Architecture of the UNNS Substrate: Nesting, Structural Necessity, Recurrence and Generative Completeness** (UNNS Research Collective). Version 1.0 (final release). The abstract, the introduction, Chapters 1 to 17, Appendices A to F and 132 numbered illustrations (with a List of Figures) are written. The open-problem register that formerly formed an appendix is kept as a supporting record, `stage4/OPEN_PROBLEM_REGISTER_BY_THEME.md`, and the monograph closes with Section 17.9 (further development of the UNNS Substrate) and Section 17.10. Chapter 16 carries the amendments of the review of version 0.11.0 (sharpness of the bound 2r, a scaled-square family of joint dimension two, the elementary lower bound); Chapter 17 is the closing synthesis; the axiomatic coherence audit is recorded in `stage4/AXIOMATIC_COHERENCE_AUDIT.md` and `scripts/axiomatic_coherence_audit.py`. The version carries the localized production corrections of the review of version 0.14.0. The verification and the editorial checks recorded here establish integrity, reproducibility and the stated finite checks; they are not an independent comprehensive proof review, a referee report or an assessment of novelty. The Stage 3 review (supplements, dependency graph, assignment, correction audit, Chapter 16 note), the Chapter 4 proof review and the public-vocabulary rule are recorded in `stage3/`.

The mathematical foundation is the frozen release series AXA-I v001 to v012 (AXA-T01 to AXA-T89) in the sibling folder `UNNS_AXIOMATIC_ARCHITECTURE/investigations`. Nothing in this workspace changes a frozen file.

## Published copies

| Item | Address |
|---|---|
| Typeset monograph (PDF) | [The_Axiomatic_Architecture_of_the_UNNS_Substrate.pdf](https://unns.tech/media/unns/UNNS_AXIOMATIC_ARCHITECTURE/The_Axiomatic_Architecture_of_the_UNNS_Substrate.pdf); the same file is `MONOGRAPH.pdf` in this folder |
| Interactive dashboard | `../UNNS_AXIOMATIC_ARCHITECTURE_dashboard.html` in the project folder (self-contained; open it in a browser) |
| Frozen research releases | [`projects/UNNS_AXIOMATIC_ARCHITECTURE`](https://github.com/ukbbi/UNNS/tree/5754abcc871c4e9eb2fd7886d4d674df7d4de323/projects/UNNS_AXIOMATIC_ARCHITECTURE), pinned to commit `5754abcc871c4e9eb2fd7886d4d674df7d4de323` |

The evidence scripts of Appendix E ([page 221](https://unns.tech/media/unns/UNNS_AXIOMATIC_ARCHITECTURE/The_Axiomatic_Architecture_of_the_UNNS_Substrate.pdf#page=237)) are in `scripts/`; the dashboard links each of them.

## Contents

| Path | Content |
|---|---|
| `THEOREM_CROSSWALK.csv` | All 89 registered results: release, title, status flags, registry class (registered, corrected, inherited_part, withdrawn), correction references, proposed part and chapter, external inputs, source line and source hash |
| `PROOF_DEPENDENCIES.csv` | Textual citations between registered results (automatic extraction; a citation is not a dependency) |
| `PROOF_DEPENDENCY_GRAPH.csv` | Reviewed proof-dependency graph with edge classes and a separate textual-citation column (Stage 3) |
| `stage3/` | Stage 3 review: `STAGE3_REVIEW_LEDGER.md` (start here), `EDITORIAL_FOLLOWUP.md` (public-vocabulary rule, cycle resolution, Chapter 16 refinements), supplement reviews A and B, `DEPENDENCY_REVIEW.md`, `ASSIGNMENT_REVIEW.md`, `CORRECTION_AUDIT.md` and `.csv`, `NOTATION_SOURCE_CHECK.csv`, `CHAPTER16_NOTE` (`.md`, `.tex`, `.pdf`), `evidence/` |
| `CORRECTION_REGISTER.md` | 78 corrections and clarifications of v002 to v012 with identifiers `C-vNNN-NN`; the withdrawal of AXA-T49 |
| `SOURCE_PROVENANCE.md` | Exact references to the frozen sources and repository states |
| `NOTATION.md` | Notation policy |
| `EDITORIAL_NOTES.md` | Conventions, handling of conditional material, supplements, chapter plan, development sequence |
| `OPEN_PROBLEMS.md`, `OPEN_PROBLEMS_EXTRACT.csv` | State of AXA-O01 to AXA-O50 |
| `FROZEN_SOURCE_HASHES.csv` | SHA-256 of every file listed in the twelve release manifests |
| `MONOGRAPH.tex`, `macros.tex`, `parts/`, `chapters/`, `appendices/` | The public manuscript: compilable LaTeX manuscript with 5 parts, 17 chapters and 6 appendices, all written. Contains no research identifiers (EDITORIAL_NOTES.md, Section 11) |
| `generated/` | Machine-built result registries: supporting records, not input by the LaTeX build |
| `scripts/` | `build_tables.py`, `build_dependency_graph.py`, `build_assignment_review.py`, `build_correction_audit.py`, `check_notation_sources.py`, `check_manuscript.py`, `review_supplement_a.py`, `review_supplement_b.py`, `chapter16_certificates.py`, `make_skeleton.py`, `make_manifest.py`, `verify_workspace.py` |
| `figures/` | The 132 illustrations: `pdf/` vector files, `src/` generating scripts (`make_figures.py` regenerates all; each figure classified as exact, numerical or conceptual), `figspec.json`, `placement.json`, `FIGURE_MANIFEST.csv` (place, defining result, script and SHA-256 per illustration) |
| `RUN_MONOGRAPH.bat` | Check the manuscript sources, write the manifest, verify and typeset (Windows, Python 3); it writes no manuscript file and does not run the research table generators, which are separate (`RUN_RESEARCH_TABLES.bat`) |
| `MANIFEST.json` | SHA-256 of the workspace files |
| `MONOGRAPH.pdf` | Typeset monograph, version 1.0: abstract, introduction, Chapters 1 to 17 and Appendices A to F, with 132 illustrations |
| `stage4/` | Stage 4 records (`STAGE4_RECORD.md`, `STAGE4_CORRECTION_PASS.md`, `STAGE4_CH03_CH04_RECORD.md`, `STAGE4_CH05_CH06_RECORD.md`, `STAGE4_CH07_CH08_RECORD.md`, `STAGE4_CH09_CH10_RECORD.md`, `STAGE4_CH11_RECORD.md`, `STAGE4_CH12_CH13_RECORD.md`, `STAGE4_CH14_CH15_RECORD.md`, `STAGE4_CH16_RECORD.md`), concordance of manuscript numbers (`MANUSCRIPT_CONCORDANCE.csv`) and the finite-check evidence for the written chapters (`stage4/evidence/`, with the scripts `chapters_*_checks.py` and `chapter_11_checks.py` in `scripts/`) |
| `bibliography.tex` | References of the written chapters (public manuscript) |

## Reproduction

Illustrations (needs Python 3 with matplotlib, numpy, sympy, mpmath, Pillow and, for the figure manifest script, pypdf; reference build: matplotlib 3.11.2, numpy 2.5.3, sympy 1.14.0, mpmath 1.3.0, Pillow 13.0.0, pypdf 6.17.0, pdfTeX 3.141592653-2.6-1.40.25 from TeX Live 2023 with Computer Modern fonts). The steps are separate:

```
python figures/src/make_figures.py   # 1. regenerates figures/figspec.json, figures/pdf and figures/layout_report.json
python scripts/insert_figures.py                # 2. inserts the figures into the TeX sources (idempotent)
latexmk -pdf MONOGRAPH.tex                      # 3. typesets (repeat until the references are stable)
python scripts/build_figure_manifest.py         # 4. figures/FIGURE_MANIFEST.csv and stage4/FIGURE_AUDIT.md (figure, page, hash, size, kind)
python scripts/make_manifest.py                 # 5. MANIFEST.json of the workspace
python scripts/verify_workspace.py              # 6. verification
```

Each figure is an exact arithmetic illustration (its script asserts the exact values), a numerical visualization (the caption states working precision and tail control wherever an infinite product or constant is actually approximated; exact rational data drawn in a plotting package and symbolic diagrams need no such statement) or a theorem-based conceptual diagram. Ordinary labels are at least 8.4 pt in the asset (about 8.2 pt printed). Regenerated assets are not guaranteed to be byte-identical in another environment; the recorded hashes belong to the reference build. The verifier establishes integrity and the stated relationships among files; it is not a line-by-line check of proof validity.

Normal build of the manuscript (verifies and typesets the existing sources; writes no manuscript file):

```
python scripts/check_manuscript.py
python scripts/chapters_1_2_checks.py   # and the other evidence scripts: chapters_3_4_checks.py ... chapters_16_checks.py
python scripts/make_manifest.py
python scripts/verify_workspace.py
latexmk -pdf MONOGRAPH.tex
python scripts/refresh_concordance_numbers.py   # after a compile, when text was added
```

`RUN_MONOGRAPH.bat` runs this sequence. The research tables are a separate editorial utility, run only when the registers or the review data change (`RUN_RESEARCH_TABLES.bat`):

```
python scripts/build_tables.py
python scripts/build_dependency_graph.py
python scripts/build_assignment_review.py
python scripts/build_correction_audit.py
python scripts/check_notation_sources.py
python scripts/review_supplement_a.py
python scripts/review_supplement_b.py
python scripts/chapter16_certificates.py
python scripts/apply_stage4_records.py
```

The order matters for the first three scripts (the dependency graph adds a column to the crosswalk written by `build_tables.py`). `build_tables.py --no-hashes --allow-partial` rebuilds the tables when the frozen manifests are not present; the full run is the reference. `build_correction_audit.py` and `build_dependency_graph.py` read the frozen releases (option `--frozen PATH`). `scripts/make_skeleton.py` initialises the skeleton only and refuses to run once any of its files has been edited. The verifier needs only Python 3 and the standard library; `chapter16_certificates.py` needs `sympy` and `mpmath`.

## What is extracted and what is editorial

Identifiers, titles, releases, status flags, citations, line numbers and hashes are read from the frozen registers. The registry class, the assignment of results to chapters and the external-input column are editorial decisions (scripts/build_tables.py, dictionaries at the top), reviewed in Stage 3; they change no registered statement. Computational verification of the frozen releases is NOT_RERUN here.

## Repository notes

This folder is placed as `projects/AXAUNNS_MONOGRAPH`, beside `projects/UNNS_AXIOMATIC_ARCHITECTURE`, so that `python scripts/verify_workspace.py` finds the frozen collection at `../UNNS_AXIOMATIC_ARCHITECTURE/investigations` without options. Only the files of this folder are intended for the repository. No ignore file is used. Formulas in Markdown files follow the GitHub conventions described in EDITORIAL_NOTES.md, Section 7; the verifier checks them.
