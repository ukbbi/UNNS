# Chapter 4 proof review: record

**UNNS Research Collective.** This record belongs to the supporting research records. It is not part of the public manuscript, and it may use the research identifiers that the manuscript does not. It records the independent review of the proofs proposed for Chapter 4, received after version 0.2.1 and before the writing of Part I. The record is kept apart from the structural verification of the workspace: structural verification (counts, hashes, dependency graph, vocabulary) says nothing about the correctness of a proof, and this record says nothing about structure.

## 1. Decision

The independent review accepts the proofs proposed for Chapter 4 (Sections 4.1 to 4.10), with the scope notes of Section 2. The theorems concerned are T21 to T35 of the registers. The review reproduces the finite certificates that the proofs use; the reproduced values are listed in Section 3. The decision does not change any frozen register and creates no research-release identifier.

## 2. Scope notes

1. **Permanent stabilization (T32).** The theorem states that for each fixed length $`\ell`$ there is an explicit threshold $`K_\ell`$ with $`\mathcal P_{k,\ell}=S_\ell`$ for all $`k>K_\ell`$. It does not assert a threshold that is uniform over all lengths. The manuscript states it for fixed $`\ell`$ and says so in the statement.
2. **The exact threshold is open.** The known bounds are $`5\le T_3\le23`$. The review suggests $`\kappa_{\max}(\ell)`$ as a more readable notation than $`T_3`$ for the maximal threshold of length $`\ell`$. The notation is proposed for the text of Chapter 4 and is confirmed when that chapter is written; the bounds are stated beside the theorem that produces them.
3. **Sufficient and necessary.** The general editorial requirement of Stage 4 applies to Chapter 4: a sufficient condition is stated as sufficient, and what is known about necessity is stated separately.

## 3. Finite certificates reproduced by the review

| Item | Reproduced values |
|---|---|
| Cubic integral-pair classification | invariants $`7`$, $`6`$, $`4`$, $`3`$; bounds $`729`$, $`512`$, $`216`$, $`125`$; surviving pairs $`(1,1)`$, $`(1,2)`$, $`(2,3)`$, $`(3,8)`$, $`(8,27)`$ |
| Stable triples | twelve stable triples |
| Indecomposable stable triples by degree | degree $`2`$: $`2`$; degree $`3`$: $`4`$; degree $`4`$: $`5`$; degree $`5`$: $`5`$; degree $`12`$: $`5`$ |

## 4. Corrections of the pasted mapping

One entry of the received mapping paired the wrong register identifier with the universal cancellative quotient. The correct pairing is: T37 is the universal cancellative quotient and T38 the equalization criterion. The crosswalk already has this pairing; no change was required.

## 5. Effect on the supporting records

| Record | Change |
|---|---|
| `THEOREM_CROSSWALK.csv` | column `independent_proof_review` for T21 to T35 records the decision above; all other rows keep `not recorded` |
| `NOTATION.md` | the corrections listed in `stage4/STAGE4_RECORD.md`, Section 2 |
| `stage3/EDITORIAL_FOLLOWUP.md`, `stage3/STAGE3_REVIEW_LEDGER.md` | a pointer to this record |
| `scripts/verify_workspace.py` | check 12 accepts this decision for exactly T21 to T35 |

The statements of the registers are not edited. The notation $`\kappa_{\max}(\ell)`$ and the scope notes enter the manuscript text of Chapter 4 when it is written.
