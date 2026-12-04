# Intrinsic Architecture of the UNNS Substrate

UNNS Research Collective.

## Orientation

The research runs from established structures back toward the Substrate:

established structures → comparison → invariant extraction → intrinsic architecture → nature of the Substrate.

Guiding question: **what belongs to the door, and what belongs to the architecture beyond it?**

The objects of investigation are kept apart from the instruments of access. The nesting law is the first instrument; it is not identified with the Substrate. The Substrate itself is not defined here.

## Contents

| Path | Content |
|---|---|
| `SOURCES.md` | pinned repository commit and cited files |
| `CHECKSUMS.sha256` | SHA-256 of every file except the regenerated `outputs/` folders |
| `CITATION.cff` | citation record |
| `IAS-I_v001/` | Structural Identity and Access Independence (revision record: `REVISIONS.md`) |
| `IAS-I_v002/` | Intrinsic Reconstruction of Arithmetic (revision record: `REVISIONS.md`) |
| `IAS-I_v003/` | Relational Definability and Arithmetic Reconstruction |
| `IAS-I_v004/` | Global Structural Accessibility (revision record: `REVISIONS.md`) |
| `IAS-I_v005/` | Structural Identity and Information Geometry (revision record: `REVISIONS.md`) |
| `IAS-I_v006/` | Intrinsic Self-Embeddings and Structural Scale (revision record: `REVISIONS.md`) |
| `IAS-I_SYNTHESIS/` | preparation of the synthesis of IAS-I (`PLAN.md`) |
| `IAS-I_REVIEW/` | Collective Proof Review of v001–v006: registers, dependency graph, ledgers, review sheets (`README.md`) |

Each investigation is one self-contained folder. New folders are added only when an investigation starts.

## Conventions

- Evidence types: exact proof; conditional theorem; finite certificate; computation; empirical; counterexample; hypothesis.
- Review states: PENDING, VERIFIED, CORRECTION_REQUIRED, REJECTED, SUPERSEDED. New results start as PENDING. The coordinated review of v001–v006 uses the states defined in `IAS-I_REVIEW/README.md`; all remain PENDING until it is carried out.
- A finite check is never recorded as a theorem.
- Frozen collections are cited, never modified. The repository is read only.
- Authorship and verification: UNNS Research Collective.

## Verification

Each release folder `IAS-I_v00X/` is self-contained. Its finite checks run with Python 3.9 or later and the standard library only:

    cd IAS-I_v006
    python3 run_all.py

On Windows, `RUN_VERIFY.bat` in the release folder does the same. A run rewrites `outputs/CHECKS.txt` and `outputs/CHECKS.json`. The PDF of a release is rebuilt from its Markdown files by `src/build_pdf.py` (needs pandoc and XeLaTeX); it is optional.

The integrity of the files is checked from the top folder:

    sha256sum -c CHECKSUMS.sha256

A finite check tests a statement or one of its ingredients; it does not replace a proof.

## Repository settings

`.gitignore` re-includes `*.csv` so that the CSV registers are tracked even where a rule at a higher level of the repository ignores that extension. `.gitattributes` keeps the CSV files and batch files byte for byte.

## Display on GitHub

Statements, proofs and reports are Markdown with mathematics between `$` and `$$`. Mathematics is written for the GitHub renderer: no `#` inside a formula (the count of a set is written `\operatorname{card}`), and no vertical bar inside a formula in a table cell (written `\lvert`, `\rvert` or `\mid`).
