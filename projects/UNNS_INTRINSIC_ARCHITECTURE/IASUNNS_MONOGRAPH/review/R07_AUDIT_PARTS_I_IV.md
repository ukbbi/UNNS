# Parts I–IV compared again with the source releases

UNNS Research Collective review. Written 5 December 2026. Review state of every statement: **PENDING**.

Scope: the statements and written proofs of IAS-I v001–v004 (`PROOFS.md`, commit d4c598b) read
against `part1.tex`–`part4.tex`, `part2_reconstruction.tex` and `part3_radius.tex`. The purpose was
to find lost hypotheses, conclusions, qualifications, counterexamples and supporting arguments. It is
a comparison of texts and arguments; it is not a new independent verification of the results.

## Restored in version 0.7

| Source | What had been trimmed | Where restored |
|---|---|---|
| v001 §1, remark | least generating family for anchored operations `ha → hb` | Part I, after the restricted-domain corollary |
| v001 C2.1 | history complexes, multiplicative-dependence class and critical exponent as non-invariants | Part I, invariants of the order |
| v001 §4, existing generators | a second labelled letter `r_N` is not covered by T4 | Part I, remark after C4.1 |
| v001 §7 | undirected graph: rigid together with divisibility; the graph-alone questions stay open | Part I, after C7.3 |
| v001 T8 | transport of mergers, cores, history complexes and of the series `F_P(z)` | Part I, Transport theorem |
| v001 C8.1 | the value-monoid case, the example `G_2 ∪ {16}`, item (iii) on the exponent | Part I, remark |
| v001 T9 | the value relation, besides reachability | Part I, case k = 1 |
| v003 §2 | explicit definitions of the states 2, 3 and 6 | Part IV, after the three maps |
| v003 P8 | undecidability stated | Part IV |
| v003 P9 | states with one or two labels are not covered | Part III |
| v004 T6 | level Π₃ of the computable defining formula | Part IV |

## Differences retained

- v001 T6: the short induction on primes for k = 2 is not repeated; the connectivity theorem for every
  k ≥ 2 (v002 T1) is given with its proof.
- v002 P12, Conjecture C, P13: contained in v003 T1 and T2 and recorded in a remark; the separate
  proof of the case "x + 1 prime" and the finite search bound are not repeated.
- Further differences are listed in the column "Change from original" of
  `registers/MANUSCRIPT_CROSSWALK.csv`.

## Part II

Compared with IAS-I v002: Theorem T1, Lemmas L2, L3, L6–L8, Theorems T4, T5, T9, Corollaries C4.1,
C4.2, C9.1–C9.4 and Propositions P10–P13. No lost hypothesis or conclusion was found beyond the
retained differences above. The direct argument for infinitary definability replaces the appeal to
Scott's theorem and proves the same assertion. These notes were written for version 0.7.

## Parts I, III and IV

No further difference affecting a hypothesis or a conclusion was found.
