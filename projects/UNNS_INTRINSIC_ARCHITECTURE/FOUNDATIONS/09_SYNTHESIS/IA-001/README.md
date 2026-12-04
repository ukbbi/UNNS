# IA-001 — Intrinsic Structure versus Generative Access

UNNS Research Collective. Investigation charter and directory guide. Opened 2026-11-29.

## Research question
Which properties belong to a mathematical structure itself, which to the access mechanism used to realise it, which to the representation used to observe it, and which to the process selecting a trajectory?

## Working formalism
R (relational structure), A (access), P (representation or projection), S (selection). This is a proposed framework for classifying dependencies. It is not a definition of the Substrate.

## Scope
Primary source: Intrinsic-Selected Hierarchy v1.4, `projects/UNNS_Intrinsic_Selected_Hierarchy`, commit 7924109bb51c5d5b54c04fad12bbf84ebfc6fb4a (read-only access). Earlier releases are consulted for definitions and prior coverage. Frozen sources are not modified.

## Contents
| File | Content |
|---|---|
| TASK.md | Formal specification and completion status |
| REPORT.md | Findings, source examination, classification, open problems. Start here |
| PROOFS.md | Propositions IA1-P1 to IA1-P11, certificate IA1-C12, review proofs R1 to R3 |
| OBJECTS.csv | Object inventory (IA-001.1) |
| RESULTS.csv | Source statements and IA-001 results with locators and review status (IA-001.2) |
| DEPENDENCIES.csv | Dependence of properties on R, A, P, S (IA-001.3) |
| INVARIANTS.csv | Transformations tested and their outcomes (IA-001.5) |
| COUNTEREXAMPLES.csv | Counterexamples and scope restrictions |
| src/ | Verification core and runner (standard library only) |
| tests/ | check_source.py (S-01 to S-17), check_new.py (N-01 to N-14) |
| outputs/ | Recorded runs, source hashes, inherited verification recorded as NOT_RERUN |
| RUN_VERIFY.bat | Re-run all checks (about two minutes) |

## Review status
Source statements marked VERIFIED had their statement and proof inspected and the listed checks passed. IA-001 propositions are PENDING until reviewed by the Collective. Items depending on certificates that were not re-run are PENDING.
