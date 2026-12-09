# Reading notes on Part IV and on the review of version 0.3

UNNS Research Collective review. December 2026.

## Release statements

Read while Part IV was written: v003 T3, T4, C4.1, T7, P8, B3, B4; v004 P2.5, T3, C3.1, L4, T5, C5.1, R5.2, T6; v005 T14, C14.1, T15. **No gap was found.**

Differences of presentation from the releases:

- v003 T3: the formula omits the cover conjunct; the formula for y=(x+1)^2 already determines the value.
- v004 P2.5: the prime model is obtained from the definability of every state (v003 C9.5).
- v004 L4: a consequence of the same induction is stated (codes of x and y differ at a position at most v_2(x-y)).
- v004 T6: the two facts on computable infinitary formulas are quoted as classical (Ash-Knight).
- v004 R5.2: the survey up to 10^4 was recomputed by src/check_part4.py with the same counts.

All states stay **PENDING**. This reading was made together with the writing; a separate reading remains to be done.

## Quoted results not proved in the text

Gaifman locality; composition theorem for disjoint unions; omitting types theorem; Robinson's definability of arithmetic from successor and divisibility; Tarski's theorem on true arithmetic; definability in computable infinitary logic; uniform recurrence, minimality and unique ergodicity of the Fibonacci subshift. Each is to be compared with its source in the form used.

## Review of version 0.3: what was done

| Point | Action |
|---|---|
| Theorem 9.1: keep the two qualifications prominent | remark "Scope of the theorem" after the theorem; the non-uniformity of the positive direction is stated with it |
| Chapter 7, propagation of definability | exact finite neighbourhood description written out |
| Chapter 10, control with the positive integers under order | now speaks of unary definable subsets |
| Fibonacci word corollary | aperiodicity and uniform recurrence cited |
| Model-theoretic consequences | references for atomic and prime models and omitting types added |
| Introduction, reconstruction | complete-neighbourhood query assumption stated |
| Ultrametric corollary | recorded for Part V in editorial/ARCHITECTURE.md |
| Orbit against original domain | made the organizing distinction of Part IV (Proposition new:numbering) |
| Higher-exponent coincidence hypothesis | left open |
| Version 0.2 LaTeX source | received as IASUNNS_MONOGRAPH_v0.2.tex (SHA-256 7f1ef1793c99e8bc5b5fe085706c89dbd597a827c35094039754860b93e6c0d4); used as the base of the Introduction and Parts I-II, see REVISIONS.md |
| check_part2.py | the earlier script is not available; a new src/check_part2.py was written for Part II (see REVISIONS.md) |
| R02_PART_II_NOTES.md | not available; not recreated |

## Finite checks

src/check_part4.py: dyadic class recursion, codes, periodic orbits, survey to 10^4, walks on the orbit of 1, the defining formula for u+2 in the monoid, palindromes, centres and the reflection test for the symmetric Fibonacci word. Release test suites were not rerun (NOT_RERUN).
