# Intrinsic Architecture of the UNNS Substrate — monograph

UNNS Research Collective. Version 1.0 (First Edition), December 2026. Version 0.9 is the consolidated mathematical baseline; version 0.10 added the editorial and scientific exposition; version 0.11 removed defensive and anticipatory language; version 0.12 gave Chapter 30 its conclusion on accessibility and the continuing investigation; version 0.13 added the architectural consequences to Section 30.6; version 1.0 (First Edition) completes the localized corrections and moves the directions of Section 30.8 to the research records.

This folder is the manuscript workspace. It is separate from the reference collection, which is cited at one fixed commit and not modified.

| Path | Content |
|---|---|
| `manuscript/iasunns.pdf` | Abstract, Introduction and Parts I–VII |
| `manuscript/figs/` | sources of the figures added in 0.10 |
| `editorial/narrative/` | the narrative added in 0.10, one file per part |
| `registers/FIGURES.csv` | all figures and tables: kind, source, numbers in 0.9 and 0.10; Figure 30.3 added in 0.13 |
| `review/R10_COORDINATED_REVIEW.md` | mathematical review and consolidation (0.9) |
| `review/R11_EDITORIAL_EXPOSITION.md` | editorial revision (0.10) |
| `review/R12_DEFENSIVE_LANGUAGE.md`, `R12_CHANGES.md` | version 0.11: record and ledger of every change |
| `manuscript/*.tex`, `references.bib` | LaTeX source and bibliography data |
| `editorial/SOURCE_AND_REFERENCE_POLICY.md` | set aside; not in force |
| `editorial/ARCHITECTURE.md` | seven parts: questions, contents, allocation of statements, open decisions |
| `editorial/NOTATION.md` | unified notation |
| `registers/MANUSCRIPT_CROSSWALK.csv` | all 121 statements: part, manuscript number, source file, commit, hash, dependencies, change, review state |
| `registers/FOUNDATIONS_COVERAGE.md`, `.csv` | where the material of the foundational collection stands |
| `registers/OPEN_QUESTIONS.md` | former catalogue of Chapter 30 and where each question stands |
| `review/R13_CONCLUSION.md`, `R13_CHANGES.md` | version 0.12: record and ledger of changes |
| `review/R14_ARCHITECTURAL_SYNTHESIS.md`, `R14_CHANGES.md` | version 0.13: record and ledger of changes |
| `review/R15_FIRST_EDITION.md`, `R15_CHANGES.md` | version 1.0: record and ledger of changes |
| `research_directions/GENERAL_CHARACTERIZATION.md` | the former Section 30.8, with its references |
| `research_directions/COMPLEMENTARY_ACCESSIBILITY.md` | a research direction outside the monograph |
| `registers/NEW_RESULTS.md` | statements obtained during the writing, with origin and state |
| `REVISIONS.md` | changes of versions 0.4 to 1.0, with SHA-256 before and after |
| `review/R01_PART_I_NOTES.md` | reading notes on the proofs used in Part I; proposed states for decision |
| `review/R03_PART_III_NOTES.md` | reading notes on Part III; response to the review of version 0.2 |
| `review/R04_PART_IV_NOTES.md` | reading notes on Part IV; response to the review of version 0.3 |
| `review/R05_PART_V_NOTES.md` | reading notes on Part V; response to the review of version 0.4 |
| `review/R06_PART_VI_NOTES.md` | reading notes on Part VI; response to the review of version 0.5 |
| `review/R07_AUDIT_PARTS_I_IV.md` | Parts I–IV compared again with their sources |
| `review/R08_PART_VII_NOTES.md` | notes on Part VII and the integrations; response to the review of version 0.6 |
| `review/R09_BRANCH_INTEGRATION_NOTES.md` | integration of the four research branches; response to the review of version 0.7 |
| `registers/BRANCH_INTEGRATION.csv` | branch results: source, hypotheses, standing, treatment, location |
| `registers/ATLAS_ACCESS_MAP.csv` | atlas objects and access mechanisms mapped to the monograph |
| `src/` | scripts for the crosswalk, the bibliography and the finite checks |

Rebuild (from this folder):

    python3 src/build_bib.py
    cd manuscript && latexmk -pdf iasunns.tex && cd ..
    python3 src/build_crosswalk.py <IAS-I folder at the pinned commit> .
    python3 src/build_foundations.py <FOUNDATIONS folder at the pinned commit> .
    python3 src/check_part1.py
    python3 src/check_part2.py    # needs networkx
    python3 src/check_part3.py    # needs sympy and networkx
    python3 src/check_part4.py
    python3 src/check_part5.py    # needs sympy and networkx; uses src/obs.py
    python3 src/check_part6.py    # needs sympy and networkx; about a minute
    python3 src/check_part7.py    # needs sympy, networkx and numpy; also checks the new sections of Chapters 17 and 21
    python3 src/check_part8.py
    python3 src/build_branches.py . <FOUNDATIONS folder at the pinned commit>
    python3 src/check_examples.py
    python3 src/verify_100.py <manuscript folder of version 0.13>

The manuscript of 1.0 is that of 0.13 with the replacements of `src/revise_100.py`; 0.13 is 0.12 with `src/revise_013.py`; 0.12 is 0.11 with `src/revise_012.py`; 0.11 is 0.10 with those of `src/revise_011.py`. The scripts `figures.py`, `apply_edition.py` and `verify_baseline.py` and the folder `editorial/narrative/` produced version 0.10; run them in the 0.10 workspace, since `apply_edition.py` would overwrite the 0.11 text.

Integrity: `sha256sum -c CHECKSUMS.sha256`.
