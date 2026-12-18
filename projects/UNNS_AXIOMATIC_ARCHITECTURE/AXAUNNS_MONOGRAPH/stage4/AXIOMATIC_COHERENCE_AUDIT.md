# Axiomatic coherence audit (version 1.0)

**UNNS Research Collective.** Supporting research record.

Founding question: how do mathematical structures and laws emerge as necessary consequences of the generative organization of the UNNS Substrate?

## 1. Mechanical checks (`scripts/axiomatic_coherence_audit.py`, all pass)

- Each of Chapters 1 to 17 opens with the statement of the property of the Substrate investigated and closes with the section "What the mathematics shows about the Substrate".
- All 389 labels used in `\ref`, `\eqref` are defined; no label is defined twice (523 defined).
- Schanuel's conjecture is mentioned only in the declared files (Chapters 12 to 17 where it is discussed, Appendices A, B, E, G, introduction, part five, bibliography, macros); every paragraph in Chapters 16 and 17 mentioning it states its status, and proofs belong to statements that carry the hypothesis.
- No skeleton marker remains. The vocabulary check on the sources and the typeset text has 0 hits.

## 2. Chapter map

| Chapter | Structure established | Origin of structure |
|---|---|---|
| 1 | the architecture of nesting: admissibility, degree, rhythm | generative |
| 2 | succession, identity and order from local data; non-definability of global comparison | generative, informational |
| 3 | elementary laws of one- and two-label operations | generative |
| 4 | persistence, decomposition, bounds on integral degrees | generative, arithmetic |
| 5 | cancellation and contextual equalization | relational |
| 6 | commutativity and independence of axioms | relational |
| 7 | associativity and the universal monoid | relational, representational |
| 8 | torsion, recurrence and two-sorted representations | representational, recurrence-driven |
| 9 | the Gaussian carrier | arithmetic |
| 10 | dyadic completion, collapse of the completed relation | arithmetic, representational |
| 11 | general representation theory over carriers | representational, arithmetic |
| 12 | finite generation, transcendental extension | arithmetic |
| 13 | infinite histories and limits | recurrence-driven |
| 14 | recurrence laws and transcendence | recurrence-driven, arithmetic |
| 15 | information, observation, identifiability | informational |
| 16 | generative transcendence and algebraic independence | recurrence-driven, informational |
| 17 | synthesis: axioms as structural identifications | all six |

## 3. Chapter 17 against the review

Chapter 17 distinguishes (a) identities of the nesting law and admissibility, (b) laws inherited by representation classes, (c) limitations and independence at distinct structural levels, (d) carrier dependence and the singular completed relation, (e) recurrence and transcendence consequences under continuation rules, (f) observation-dependent recoverability versus non-identifiability of the unrestricted marking, and (g) unconditional, conditional on Schanuel's conjecture, and open statements (status table in Section 17.8). It does not claim that every axiom is derived or that all of mathematics is reconstructed.

## 4. Manuscript-wide items for the final audit

Product versus normalized limit usage across Chapters 13 to 16; hypotheses of cited theorems; public cross-references; frozen-source hashes (workspace verifier); evidence scopes (Appendix E); build output. All are checked in this version; the final audit is performed after the review of this version.
