# Stage 4 record: Chapter 17, the appendices and the amendments of Chapter 16 (versions 0.12.0 and 0.13.0)

**Version 0.13.0 note.** Appendix G (open problems) was removed from the published monograph in version 0.13.0; its content is preserved in `stage4/OPEN_PROBLEM_REGISTER_BY_THEME.md`. Mentions of Appendix G below describe version 0.12.0.

**UNNS Research Collective.** Supporting research record; it may use the research identifiers that the manuscript does not.

## 1. Scope

Version 0.12.0 incorporates the review of version 0.11.0 and the axiomatic coherence note: Chapter 16 amendments, Chapter 17 (title retained, nine sections plus the closing section), part openings tied to the founding question, a chapter-group table in the introduction, and all seven appendices. It is not labelled a completed release.

## 2. Chapter 16 amendments

| Review item | Location | Treatment |
|---|---|---|
| finite family of limits and rank | Section 16.4 | restricted to finite rational data; example of a finite family of degrees concealing any rank (Q_i = p_i^K) |
| ambiguous final clause of the marking remark | Remark on raw versus normalized limits | replaced; unrestricted marking model named |
| sharpness of tau = 2r | Lemma on countable fields; Proposition 'bound attained' | new, unconditional |
| scaled squares | Corollary after the independent-pair theorem | C_d = sinh(pi/d)/(pi/d); pairwise independent; trdeg of Q(C_d, d >= 1) equals 2 |
| fixed-history scope | Definition and scope remark | unrestricted marking model; finite families give the rationals; normalized versus product field |
| e, pi wording | Section 16.8 | established only conditionally on Schanuel's conjecture; no claim that it logically requires it |
| Hermite-Lindemann baseline | Proposition 'elementary lower bound' | tau >= 1 unconditional; rank one unconditional |
| evidence script | scripts/chapters_16_checks.py | exact raw-state integer identity; renamed key; interval arithmetic for relations; truncated-product gap stated as a bound |
| source for Euler products | bibliography, Appendix B | DLMF 4.36.1-2 |

## 3. Evidence

`scripts/chapters_16_checks.py` full run passes; the record is `stage4/evidence/chapter_16_checks.json`. No other script changed. Chapters 12 to 15 evidence is unchanged (not rerun).

## 4. Appendix sources

- B: only classical results used in the text (Liouville, Ridout, Hermite-Lindemann, Mahler-Manin with the eta identity, Nesterenko, Euler products, Hensel, local-field structure, unique factorization, Gaifman locality); Dirichlet's theorem is omitted because the text does not use it.
- C, D: standard constructions and valuation theory, proved or cited in place.
- E: protocol, per-chapter evidence table, result data from the JSON records, reproduction.
- F: provenance (commits 5754abcc..., pinned 3a56310c...), restated statements in mathematical terms, the withdrawn statement on two-sorted representations (T-identifier of the withdrawn row is recorded in CORRECTION_REGISTER.md and the crosswalk, not in the manuscript).
- G: 25 open remarks by theme plus the unlabelled open statements.

## 5. Not claimed

No independent proof review of Chapters 3 to 17; no assessment of novelty; no completed release; the manuscript-wide audit awaits the review of this version.
