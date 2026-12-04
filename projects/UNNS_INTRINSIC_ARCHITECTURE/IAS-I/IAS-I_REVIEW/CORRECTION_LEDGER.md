# IAS-I — Correction ledger

UNNS Research Collective. Part A repeats the revision records of the releases, in release order, so that every change made after a release was first written can be traced to its review point. The hashes before and after each change are in the `REVISIONS.md` of the release. Part B records the matters carried forward to the coordinated review. A correction here is a change of wording, of a check or of a proof; no statement of any release has been withdrawn.

## A. Revisions made

| Release | Revision | Date | Item | Review point | Change |
|---|---|---|---|---|---|
| R01 v001 | Revision 1 | 29 November 2026 | T4 | exclude existing generators when a new ratio is added to a set-valued grammar | T4 is stated for composites of $G_2$ (not generators by T3); a remark treats $R=r_N$; C4.1 takes $R\notin G_2$ |
| R01 v001 | Revision 1 | 29 November 2026 | T8 | distinguish transported history systems from integral-image grammars when ratios fall below one | labelled history system defined; example $\pi=(2\,5)$, $r_4\mapsto4/25$; the transport statement is one about history systems |
| R01 v001 | Revision 1 | 29 November 2026 | C7.4 | grammar recovery from reachability uses the arithmetic coordinates of the states | stated as a hypothesis, with the short proof |
| R01 v001 | Revision 1 | 29 November 2026 | C8.1 | separate quantities fixed by the arithmetic placement from those depending also on the grammar presentation | split into placement, presentation and consequence for $\sigma_c$; consistent with T4 |
| R01 v001 | Revision 2 | 4 December 2026 | `CROSSWALK.md`, section 1 | a vertical bar inside mathematics in a table cell splits the cell when the file is displayed on GitHub | the word-length bars in the series entry are written with `\lvert` and `\rvert`; same meaning |
| R02 v002 | Revision 1 | 29 November 2026 | K13 | the count of individually distinguished vertices should be asserted, not only printed | K13 now asserts 1,448 states in the ball, 1,306 individually distinguished, 64 of them at most 100, including 1–10 |
| R02 v002 | Revision 1 | 29 November 2026 | K13 | boundary vertices carry degree information from outside the radius-five induced neighbourhood | the certificate is described as rigidity under refinement using ambient degrees (check, report, statement index, OP4, crosswalk, register ISR-011 and ISR-015) |
| R02 v002 | Revision 2 | 4 December 2026 | `PROOFS.md`, degrees | the symbol `\#` inside mathematics is not accepted by the GitHub renderer (error: macro parameter character #) | the count of labels in the degree formula is written with `\operatorname{card}`; same meaning |
| R04 v004 | Revision 1 | 29 November 2026 | P2.5 | the countable-model conclusion should repeat the counting argument of C2.1 | the proof now states that each type is realised in some countable model, that a countable model realises countably many types, and that the prime model is $\mathcal G_2$ |
| R05 v005 | Revision 1 | 30 November 2026 | report, observation geometry | the non-standard twins occur in an elementary extension; they are not distinct standard states with identical complete types in the rigid graph | the report now says where the twin lives and that distinct states of the graph have distinct first-order types [v004, T1]; C11.1 in `PROOFS.md` already states this in an elementary extension |
| R06 v006 | Revision 1 | 4 December 2026 | `PROOFS.md`, C2.1 (new) | the monoid of all self-embeddings is left cancellative, not right cancellative and noncommutative for every $k\ge2$, from T2 | added as a corollary with proof; check K15; statement index, report, register (ISR-047) and connection record updated |
| R06 v006 | Revision 1 | 4 December 2026 | `PROOFS.md`, C3.1 (new) | for $k\ge3$ the image of $1$ and of all non-leaf states do not determine the embedding | added as a corollary of T3; check K16 |
| R06 v006 | Revision 1 | 4 December 2026 | `PROOFS.md`, T3 | the upper bound $2^{\aleph_0}$ | one sentence added to the statement |
| R06 v006 | Revision 1 | 4 December 2026 | `src/selfmaps.py`, `admissible_d` | exact integer bound | the bound $d\le\lfloor\sqrt{4c}\rfloor$ is taken with `math.isqrt`; the set of admissible $d$ is unchanged |
| R06 v006 | Revision 1 | 4 December 2026 | `tests/checks.py`, K13 | assert the expected counts, not only report them | K13 now asserts 150 pairs, 148 excluded, undecided exactly $(2,27)$ and $(5,8)$, 107 pairs with $x\nmid y$ of which 105 excluded, and all divisible pairs excluded |
| R06 v006 | Revision 1 | 4 December 2026 | OP32, K14 | keep computation and proof apart | unchanged: K14 is labelled a computation in the report, the open-problem list and its own output |
| R06 v006 | Revision 2 | 4 December 2026 | `PROOFS.md`, C3.1 and C11.2 | the same rendering error | the two counts are written with `\operatorname{card}`; same meaning |

## B. Carried forward to the coordinated review

| No. | Matter | Where | Proposed handling | State |
|---|---|---|---|---|
| B1 | The symbol $\Gamma_k$ denotes the undirected step graph on $\mathbb Z_{>0}$ in v002 C9.4 and the directed scaling-limit graph on $\mathbb Q_{>0}$ in v005 T8 | R02, R05 | rename at R07 ($\mathcal U_k$ and $\mathcal G_k^{\mathbb Q}$ proposed in `IAS-I_SYNTHESIS/PLAN.md`); the releases keep their symbols | PENDING |
| B2 | Statement numbers restart in each release | all | R07 numbers by part, with a table back to `v00X ID` (this register) | PENDING |
| B3 | v002 Conjecture C records the knowledge of v002; v003 T1 proves it | R02, R03 | R07 cites v003 T1; v002 is left unchanged | PENDING |
| B4 | Hypothesis $C_k$ of v003 for $k\ge3$ is open (OP11) | R03 | kept as a stated hypothesis wherever it enters | PENDING |
| B5 | Search results for higher exponents (v006 OP32, check K14) are computations, not proofs | R06 | kept apart from proofs in the register of verification | PENDING |
| B6 | K13 of v006 stopped at the reviewer's execution limit | R06 | re-execution at review of R06; expected counts are asserted by the check | PENDING |
