# Stage 4 record: Chapters 14 and 15 and the corrections of version 0.9.0 (version 0.10.0)

**UNNS Research Collective.** Supporting research record; it may use the research identifiers that the manuscript does not. It describes the writing of Chapters 14 and 15 and the corrections required by the review of version 0.9.0. The review accepted version 0.9.0 as the working baseline through Chapter 13 and decided that its amendments and Chapters 14 and 15 appear in one release.

## 1. Sources

| Section of the manuscript | Manuscript content | Register results |
|---|---|---|
| 14.1 | tail estimate; Ridout threshold; growth coordinate; algebraic limits have limsup Theta <= 1 | T81, T82 (and Lemma 0 of the twelfth release) |
| 14.2 | multiplicative recurrences; exact dichotomy; constant c | T83 |
| 14.3 | consecutive amplification; Mahler-Manin theorem (cited); modular identity | T84 |
| 15.1 | class of a dyadic history in G_k | T80 |
| 15.2 | finite blindness | T88 |
| 15.3 | complete family of degrees; least separating degree | T89 |
| 15.4 | two consecutive labelled degrees (with scope) | T87 |
| 15.5 | non-identifiability of the marking (unrestricted model) | accepted supplement on marking (no theorem number, no fresh identifier) |
| open remarks | O45, O46, O49, O50 | |

## 2. Decisions

- **One release.** The amendments of the review of version 0.9.0 and Chapters 14 and 15 appear in version 0.10.0; there is no separate corrective release.
- **Ridout's theorem.** Cited in the restricted-denominator form (algebraic alpha, finite set S of primes, epsilon > 0; finitely many p/q with q an S-integer and |alpha - p/q| < q^{-1-epsilon}); only S = {2} is used. The elementary Liouville criterion (limsup a_{m+1}/s_m = infinity) is kept separate (Theorem 13.2), and the stronger threshold limsup > 1 is Theorem 14.3.
- **Constants.** The tail lemma has constant 4 (2 * (e-1) < 4) with a lower bound 2^{-a_{m+1}}; the growth-coordinate proposition carries the additive error log_2(4L)/s_m.
- **Multiplicative dichotomy.** The limit is rational exactly when c_m = 1 eventually; rational limits for the rules (1,1,...), (2,1,...), (3,2,1,...), (1,1,2,1,...) are 3, 15/7, 771/455, 257/91 (exact).
- **Consecutive amplification.** Transcendence of prod(1 + b^{-j}) for integers b >= 2 follows from the Mahler-Manin theorem (cited) and the classical identity j = (t+256)^3 / t^2 with t = (eta(tau)/eta(2 tau))^24; the identity is cited and its q-expansion is checked coefficientwise to order 69 (exact).
- **No Schanuel dependence.** No statement in Chapters 14 or 15 depends on Schanuel's conjecture. Relations among several limits are not treated; the logarithmic-exponential field and the conditional statements of the review belong to Chapter 16 only and are not written here.
- **Marking (Chapter 15).** The supplement on marking is stated as Proposition 15.6 with its scope: unrestricted model; restricted label-1 model contrasted; finite or empty marking convention; the claim is non-identifiability, not the absence of a canonical normalization. O49 is narrowed, not closed. The transcendence classification depends on Theorem 14.3 and hence on the cited Ridout theorem.
- **Two consecutive degrees.** Stated with the scope that labels are elements of the carrier; it is not an intrinsic detection and not an algorithm.
- **Open problems.** O45 (polynomial schedules; selection of a continuation rule), O46 (intrinsic invariants), O49 (intrinsic normalization), O50 (profiles of Theta below 1) stand beside the theorems; O45 is partly resolved, O46 reduced, O49 narrowed.

## 3. Reviewed versus inherited

| Item | Status |
|---|---|
| register statements T80 to T84, T87 to T89 | restated; proofs written afresh in the manuscript; NOT_RERUN against the frozen releases; no independent proof review is claimed |
| accepted supplement on marking | incorporated as Proposition 15.6; reviewed with scope; no independent proof review is claimed |
| Ridout's theorem; Mahler-Manin theorem; the identity j = (t+256)^3/t^2; Nesterenko (Example 13.11) | cited, not proved |
| novelty | not assessed |

## 4. Finite checks (scripts/chapters_14_15_checks.py; stage4/evidence/chapters_14_15_checks.json)

Full run. Entries marked EXACT use integer or rational arithmetic; entries marked NUMERICAL use multiprecision floating point. The checks test statements; they do not prove them.

- tail lemma (EXACT): 4,400 pairs on random strictly increasing schedules, bracketing L between Q_n and Q_n (1 + 4 * 2^{-a_{n+1}});
- threshold inequality along N_{m+1} = A_m^2, (4L)^2 < 2^{s_m} for m = 4 to 7 (EXACT); squaring schedule Q_m = 2 (1 - 2^{-2^m}) for m = 1 to 11 (EXACT);
- multiplicative recurrences (EXACT): c = 1: exponents 1, 1, 2, 4, 8, 16 and 3 - Q_m = 3/A_m for m <= 10; c = 2, 3, 4: exponents and s_m = (c+1)^{m-1}; eventually-1 rules with limits 3, 15/7, 771/455, 257/91 and the bound 0 < L - Q_m < 4 / 2^{s_m}; telescoping identity; strict monotonicity from j = 2 for all c in {1,2,3}^5; Theta_m = c_m;
- constants prod(1+2^{-j}) = 2.38423102903137172 and prod(1+3^{-j}) = 1.56493401856701153 (NUMERICAL, with rigorous tail bound);
- modular identity (EXACT): q j(q) = (1 + 256 q w^24)^3 / w^24 with w = prod(1+q^n), integer q-series to order 69, j = 1/q + 744 + 196884 q + 21493760 q^2 + ...; and prod(1-q^{2n}) = prod(1-q^n) prod(1+q^n) to order 69;
- growth profile of the strict greedy expansions of sqrt 2 and the golden ratio, 90 steps, 1200 digits (NUMERICAL; no claim): maximum of Theta_m for 8 <= m < 90 equals Theta_8 (0.2564 for sqrt 2 and 0.2576 for the golden ratio);
- class of a dyadic history (EXACT): 114 stages in actual integer histories (k = 2 to 7, four schedules): v_2(x_m) = s_m (mod k) and the odd part is a k-th power; s_m = (m+3)!/24 and k | s_m for m >= max(k-3, 5), k = 2 to 39 (m <= 13);
- finite blindness (EXACT): families {2,3}, {2,3,5}, {4,6}, {2,...,8}, {12,8}: s'_m = 2^m - 1 (mod K), strictly increasing, a'_{m+1} >= (m+1) s'_m; class equality with the squaring history in actual integer histories (28 cases); least separating degrees of the K = 6 schedule against squaring from stage 1 to 12: none, none, 4, 4, 5, 5, 4, 4, 7, 4, 4, 8;
- two consecutive degrees (EXACT): 1,888 identities over Q, Q(i), Q(sqrt 2) for k = 2 to 5 (S_N, M_N, xy = M_x(y), z+1 = S_z(z), x+y = x S_w(w));
- marking (EXACT): squaring identity and (1+u)(1-u^2) > 1 for j <= 11; all 4,096 subsets of {1,...,12} give distinct L_S; 300 random pairs satisfy the interval separation c(1+u) > c/(1-u^2); prefix identity x = P A Q^k at every prefix for every marking of the first four steps (k = 2, 3; 416 prefixes); cofinite values 2 (1 - 2^{-2^J}) / prod over the complement; the gap criterion a_{m+1}/s_m > 2 in 7,032 random cases.

## 5. Open problems stated beside the theorems

- polynomial schedules and a continuation rule selected by the architecture (O45); profiles of the growth coordinate below 1 (O50);
- an intrinsic invariant detecting transcendence from unlabelled or single-degree data (O46);
- an intrinsic normalization of the limit (O49);
- carried: axioms of limits (O48); which domains satisfy J_R = F^x (O41); disconnected architectures (O42); positive characteristic (O43); global domains (O44).

## 6. Note on Chapter 16

The review of version 0.9.0 describes a bridge between the logarithmic-exponential field and the transcendence degree of several limits that holds only conditionally on Schanuel's conjecture. It is not part of Chapters 14 and 15; any Chapter 16 statement of this kind will be explicitly conditional.

## 7. Refinements after the review of version 0.10.0 (version 0.11.0)

- The history-class check now verifies the exact identity x = 2^v B^k with B the accumulated odd product (114 stages); the squaring ratio a_{m+1}/s_m = 2^m/(2^m - 1) is computed from the schedule (m = 1 to 11); eventual divisibility is tested at the threshold stage and eleven later stages for every degree 2 to 39 (456 cases); the numerical constants carry interval-arithmetic enclosures with a relative tail bound.
- New exact checks: arbitrary reference traces for finite blindness (480 stage checks), separation by powers of two and by primes, shifted consecutive schedules, identification of 1, -1, 2, -1/2 from the labelled data (over Q, Q(i)), and the label-one marking identities (1,076 cases).
- The corrections to Chapters 14 and 15 are listed in EDITORIAL_NOTES.md, Section 21.

