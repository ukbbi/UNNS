# IAS-I — Collective Proof Review

UNNS Research Collective. 4 December 2026. Review materials for the six releases IAS-I v001–v006. The materials record where each statement stands; they prove nothing new. **Every state in this folder is PENDING.**

## Purpose

The six releases were written and revised one at a time. The review takes them in dependency order, checks each statement and each dependency, and fixes one register of results for the later synthesis. Each release stays a folder of its own, with its own statement index, proofs, checks and revision record; the review does not alter them.

## Order of review

| Review | Release | Question | Depends on |
|---|---|---|---|
| R01 | v001 | algebraic foundations of the nesting grammar | — |
| R02 | v002 | relational rigidity | R01 |
| R03 | v003 | formal accessibility | R01, R02 |
| R04 | v004 | global reconstruction | R01–R03 |
| R05 | v005 | logical complexity of identity, observation | R01–R04 |
| R06 | v006 | intrinsic self-embedding | R01, R02, R05 |
| R07 | cross-release synthesis | numbering, notation, final registers | R01–R06 |

The dependencies are those in `DEPENDENCY_GRAPH.md`, read from the proofs. A release is reviewed after the releases it cites; a correction found in an earlier release is carried into the later reviews that rest on it.

## States of a statement

| State | Meaning |
|---|---|
| PROVED | the proof is complete as written, from the stated hypotheses and results already in PROVED state or classical |
| PROVED WITH SCOPE | the proof is complete for a stated domain narrower than the one written, or under a hypothesis the statement names |
| CONDITIONAL | the proof rests on a result not yet reviewed, or on an open hypothesis that the statement names |
| CORRECTION REQUIRED | a gap or error was found; the correction is entered in `CORRECTION_LEDGER.md` |
| CERTIFIED FINITE | a finite statement settled by an exact computation that was re-executed and audited; it is not a theorem for infinite domains |
| CLASSICAL CONSEQUENCE | a direct consequence of a published theorem, with the citation and the hypotheses verified |
| OPEN | the statement is a question or a conjecture |

Rules.

- A state is assigned by the review of its release, not by the release itself. The releases carry the state PENDING.
- A finite check never raises a statement to PROVED. A search over a finite range (for instance v006 K14) is recorded as a computation.
- **Novelty is recorded separately** from proof validity (`NOVELTY_RECORD.md`). A statement may be proved and known, or new and unproved.
- A result of one release used in another is reviewed once, in its own release; the later release inherits the state.
- Review notes are written in the release sheets (`RELEASE_SHEETS/`). The sheets list statements, evidence, checks and cited statements, with an empty note column.

## Contents

| File | Content |
|---|---|
| `THEOREM_REGISTER.md`, `.csv` | all 121 statements of the six statement indices, one identifier each (`v00X ID`) |
| `DEPENDENCY_GRAPH.md`, `.dot`; `DEPENDENCY_EDGES.csv` | citations between releases and references within releases |
| `CORRECTION_LEDGER.md`, `.csv` | revisions made so far and matters carried forward |
| `VERIFICATION_REGISTER.md`, `.csv` | the check records of the six releases |
| `OPEN_PROBLEM_CATALOGUE.md`, `.csv` | the problem lists of the six releases, with status changes |
| `CORRESPONDENCE_REGISTER.md`, `.csv` | graded relations to other investigations of the programme |
| `NOVELTY_RECORD.md`, `.csv` | novelty of each statement, to be completed |
| `NESTING_PRINCIPLES.md` | the forms of nesting met in the six releases, as a conceptual synthesis |
| `RELEASE_SHEETS/` | one review sheet per review R01–R07 |
| `src/build_review.py` | regenerates the registers from the six release folders |

## Regeneration

`python3 src/build_review.py` reads only the files of the six releases and rewrites the registers; it assigns no state. Run it again after any revision of a release.

## Scope of the review

The wider monograph of the Intrinsic Architecture stays dormant until R07 is complete. The six releases remain individually traceable by their folder names and by the identifiers `v00X ID`.
