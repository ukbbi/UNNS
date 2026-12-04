# IA-001 — Formal task specification

UNNS Research Collective.

## Tasks
| Task | Requirement | Record |
|---|---|---|
| IA-001.1 Object inventory | Definition, domain, dependencies, admissibility, relations of every defined object | OBJECTS.csv |
| IA-001.2 Result extraction | All theorems, propositions, lemmas and counterexamples with original statement, hypotheses, proof status, dependencies, significance, identifiers and locators | RESULTS.csv |
| IA-001.3 Dependency classification | Dependence on R, A, P, S | DEPENDENCIES.csv |
| IA-001.4 Verification | Reproduce source verification; examine independently entropy, connectivity, intrinsic distances, history multiplicity, selection-dependent dynamics | tests/, outputs/, REPORT.md section 4 |
| IA-001.5 Structural invariance (principal) | Behaviour under S1 to S2, P1 to P2 and, where justified, A1 to A2, each with its transformations specified; new results | INVARIANTS.csv, PROOFS.md |
| IA-001.6 Classification | Classes I access-specific, II intrinsic to established domains, III cross-domain invariants, IV candidate foundational | REPORT.md section 6 |

Findings populate the General Structural Atlas (`02_ATLAS`), the Unified Theorem Register (`03_THEOREMS`) and the Access Mechanism Catalogue (`04_ACCESS`).

## Completion criteria
| # | Criterion | Status |
|---|---|---|
| 1 | All defined objects extracted | Met for SRC-03 |
| 2 | Principal results registered and source-traceable | Met |
| 3 | Dependencies identified | Met for the listed properties; observable signatures rest on an earlier record that was not re-examined |
| 4 | Existing verification independently examined | Met, except the ADJ4 certificate and the global successor and square bounds (NOT_RERUN) |
| 5 | Invariance propositions investigated | Met for selector, projection, branch family and law exponent; other changes of realisation domain open |
| 6 | Counterexamples and scope restrictions documented | Met |
| 7 | Foundational implications stated at the justified level | Met; the common-architecture hypothesis remains open |

Status of the investigation: records complete, Collective review pending. The monograph directory remains dormant.
