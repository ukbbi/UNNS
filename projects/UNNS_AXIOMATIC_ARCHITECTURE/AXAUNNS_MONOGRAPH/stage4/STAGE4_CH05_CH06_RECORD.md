# Stage 4 record: Chapters 5 and 6, and the correction pass of version 0.4.0 (version 0.5.0)

**UNNS Research Collective.** Supporting research record; it may use the research identifiers that the manuscript does not. It describes the correction pass requested by the review of version 0.4.0 and the writing of Chapters 5 and 6 as one unit.

## 1. Correction pass on version 0.4.0

| Item | Where |
|---|---|
| ineffective assertion in `scripts/chapters_3_4_checks.py` replaced by `assert S[2] == [(1, 1), (1, 2), (2, 3)]`; the full run passes and the evidence file is regenerated | `scripts/chapters_3_4_checks.py`, `stage4/evidence/chapters_3_4_checks.json` |
| weak and strong commutativity separated; strong commutativity fails: 2 ⊥_k 1 is defined while 1 ⊥_k 2 is not | Chapter 3 (definition, proposition on level 1, atlas row) |
| cancellation conclusion: holds for the elementary operation, the free monoid and the multiplier monoid; fails for partial transformations | Chapter 3 |
| "may disagree" for the repetition lifetimes; typed identity statement (the identity is the empty history; no positive integer is an identity) | Chapter 3 |
| inherited provenance of the relation r(2)^(k(k-1)) r(3)^(k^2) = r(1)^(k^2+2k-1) | Chapter 3, after the relation theorem; bibliography entry for Intrinsic Architecture, first release, section "Common refinement", blob a46ed77cb13119c66abf5faa9a40af3708534358 |
| statement that no degree is uniform: the multiset (1,...,1,2^l) | Chapter 4, new corollary (concordance row, no register identifier) |
| "irreducible three-label generators" and "cannot be built from smaller persistent patterns" replaced by "no proper nonempty persistent submultiset of their own labels" | Chapter 4 |
| exact source of "states not identifiable for k >= 3": Intrinsic Architecture, third release, section "Reach and limit of the covering relation", theorem "k>=3: no state is definable from covers", blob f8800dc1c54a9a4092ba8db0921b871d1f7ad630 | Chapter 2, bibliography |
| carrier uniqueness ("and nowhere else"); binary-tree free variables; degree-tie range n<=50; history-ratio range 1<=n<=3; reconstruction formula uses U and no growth inequality | Chapter 2 |
| four algebraic levels with the relational representation alongside; iteration, state recurrence and class recurrence distinguished; numerical trajectory versus observed degree sequence (counterexample: the observed sequence 2,4,6 arises from 2 at k=2 and from 27 at k=4); rhythm recovery relative to the true degree; illustrative computations versus exhaustive finite certificates | Introduction, Chapter 1 |
| the exact two-label round formula lies in Chapter 4 (Corollary 4.4); the Chapter 3 dichotomy is preliminary. The register assigns T21 to Chapter 3; the crosswalk keeps that assignment and the concordance records the Chapter 4 place | `stage4/MANUSCRIPT_CONCORDANCE.csv` |

## 2. Chapter 5: Cancellation and Contextual Equalization

Written from the registers v005 (T36 to T38) and their correction records.

- **Convention.** The product is in execution order: in tau_u . tau_v the first transformation is performed first, so tau_u . tau_v = tau_v after tau_u. The registers write products from right to left; "prepend" and "append" in a register therefore correspond to the other side in the text, and the statements were re-derived, not copied.
- **Composition law.** Least source lcm(d1, den(r1/d2)), multiplier r1 r2. It is inherited in an equivalent form (bicyclic form g = gcd(E1, d2), d = d1 d2 / g, E = E1 E2 / g, with E = d rho) from Analytic Structures of the UNNS Substrate, fourteenth release of the first investigation, section "Composition of words", blob 71c334a14f53eed3cc07d105dc3f341a5c69a982 (direct sum of bicyclic monoids). The text states the law, proves the equivalence by valuations, and marks it as inherited in the heading.
- **Failure of cancellation, every k.** u=(1,2), v=(2,1): same multiplier 2*3^k, least sources 1 and 2^(k-1). Left: prefix label 1. Right: suffix label 4 (common domain 2^(2k-3) times the positive integers).
- **Equalization theorem.** The three conditions are equivalent; with L = lcm of the least sources, N = L-1 is a prefix equalizer and N' = rho L (an integer because den(rho) divides L) is a suffix equalizer.
- **Universal cancellative quotient.** Left- and right-cancellative targets are treated separately; any congruence with a one-sided cancellative quotient contains the kernel of the multiplier, so such a quotient is a quotient of the multiplier monoid and is commutative.
- **Not identified with each other:** the free monoid of histories, the partial-action monoid, the commutative quotient and the binary universal representation of Chapters 7 and 8 are four different objects; the text says so (Remark "Cancellation imposed on which structure" and Remark "Scope" in Chapter 6).

## 3. Chapter 6: Commutativity and Axiomatic Independence

Written from the registers v006 to v008 (T39 to T45, T56) and their correction records.

- **Commutative quotient.** Defined independently as the quotient by the least congruence containing all commutation relations; universal property proved before any separation is asserted.
- **Exact description.** Classes over a multiplier correspond to the components of the fibre graph (label multisets as vertices, adjacency when some orderings have a common least source). Proof through the relation "permutation of one label multiset" and its equivalence closure.
- **Finiteness and decidability.** r_N >= 4 and r_N > N give length at most log_4 rho and labels below rho.
- **Fibre parametrization (T56).** If Q0/Q = a/b in lowest terms then A = A0 a^k/b^k, B = B0 a^(k-1)/b^(k-1), b^k | A0, b^(k-1) | B0, 1 <= a < b Q0. Rigidity: for k above the largest prime exponent of A0, b = 1; if also 1 < Q0 <= 2 the fibre is the product fibre (the sharpened form of correction C-v008-02).
- **Universal separation.** U=(4,14,15), V=(5,7,24); products 840 and 1200; the multiplier is 1200^k / 840^(k-1) for every k >= 2. Valuation lemma for the least source; the spectra of the six orderings of each are tabulated (by hand in the text, and by script for k = 2..60). The spectra are disjoint. The fibre is exactly {U, V}: the parametrization reduces it to three product fibres (840,1200), (210,600) at k=2 and (105,300) at k=3, enumerated by hand in the text (multiplicative partitions 74, 15, 5 are the exhaustive counts of the script). The register's T43 part 3 is superseded by T45 (C-v007-01): the text proves the full fibre.
- **Independence.** Every one-sided cancellative quotient of the partial transformations is commutative, while the commutative quotient is not cancellative in any degree; the least congruence with a commutative quotient is strictly smaller than the least with a cancellative quotient. Each of the four combinations of the two properties occurs at one of the four levels.
- **Open problems stated beside the theorems:** the classification of the multipliers with a disconnected fibre graph and the number of components. The census of the script (multiplier bound 2500, k=2,3,4) shows 348 fibres with several label multisets, 22 disconnected, all with two components. The register's statement of up to three components is consistent with this: the three-component fibre of Example 6.17 (k=2, multiplier 73984/7) has multiplier above 2500 and is taken from the sixth-release census file with the larger bound 40000, and was reproduced here by an independent exhaustive search (see section 7).

## 4. Statements in the text that are not stated in a register

- Exact sizes of finite sets used for decidability (Lemma on r_N, finiteness of fibres) are proved in the text from r_N >= 4.
- The by-hand derivation of the spectra table (valuation computations) and the enumeration of product fibres: the register gives the spectra and the fibre as computed results.
- The table comparing the four levels (Chapter 6, Section 6.7) collects statements of Chapters 3, 5 and 6.

## 5. Finite checks (`scripts/chapters_5_6_checks.py`, evidence `stage4/evidence/chapters_5_6_checks.json`)

Exact integer or rational arithmetic; full run, all assertions pass. Composition law in its three forms (20,000 trials); cancellation witnesses and equalizing labels for k=2..12; equalization on 165,305 pairs of words with equal multipliers (117,474 with different maps; multiplier bound 2500, k=2..4); this is not exhaustive: the fibres contain 170,668 pairs in all (k=2: 141,181 of which 135,818 tested; k=3: 20,779 and 20,779; k=4: 8,708 and 8,708), because in ten fibres with more than 40 words a random sample of 40 words was used with a control for unequal multipliers; r_N >= 4 for k=2..12 and N<3000; fibre graph components compared with a directly generated congruence on 348 fibres with several label multisets (22 disconnected; maximum components 2, 2, 1 at k=2, 3, 4); examples 288, 1400/3, 225/2; spectra of U and V for k=2..60 against the formulas of the text; fibre {U,V} by an independent exhaustive search for k=2..9; product fibres; the parametrization on 27,197 fibres; 5,593 rigidity cases (degree 4 only: the degrees of the fibre census, 2 to 4, intersected with the loop degrees, 4 to 6); the separated pair (6,14,15), (7,9,20) at k=6.

## 6. Not claimed

- No independent proof review of Chapters 3 to 6, and no assessment of novelty. The finite checks verify computations; they are not proofs of the all-degree statements, which are proved in the text.
- No claim about the efficiency of the decision procedure.
- Inherited results are marked as inherited and are not rerun.

## 7. Correction pass of version 0.6.0 on version 0.5.0

The review of version 0.5.0 accepts it as the working baseline, requires no separate 0.4.1, and approves Chapters 7 and 8 as one unit with focused corrections first. The corrections were applied in the same release as Chapters 7 and 8.

| Item | Where |
|---|---|
| all-degree witnesses u_k=(2^{k(k-1)},3^{k^2}), v_k=(1^{k^2+2k-1}) for the item on equal multipliers with different maps; prefix equalizer h=L-1 with L=lcm of the least sources; verified for k=2..14 (13 degrees) | Chapter 5, Proposition on what the cancellative quotient forgets; `scripts/chapters_5_6_checks.py` |
| "preimage of M_k" replaced by "mapping surjectively onto M_k"; suffix-versus-prefix explanation corrected; passage separating information lost before cancellation from information lost through cancellation | Chapter 5 |
| "Product fibres have a degree-free multiplier" renamed "Multiplier coincidence in every degree"; h(1)=0 added; sentence after the rigidity corollary corrected (degree relative to the largest prime exponent, not to the size of A); zero-length chain clause in the proof of the exact description | Chapter 6 |
| "four monoids of the hierarchy from histories to multipliers" distinguished from the four algebraic levels of Chapter 1; part (1) of the independence theorem headed "Independence in the hierarchy" | Chapter 6 |
| disjoint least-source spectra are not disjoint domains: every pair of orderings has infinitely many common admissible states (multiples of the lcm of the two least sources), on which the actions coincide; the separation is that no ordering of one multiset has the same complete domain as an ordering of the other | Chapter 6, Section 6.8, Remark 6.20 |
| three-component fibre at k=2, multiplier 73984/7: multisets (1,1,1,7,16), (5,15,84), (11,21,33), spectra {7,28,112}, {35,84,175,252,315,525}, {21,63,77,693,847,2541}; source: sixth-release census file `results/separated_fibres.csv`, repository https://github.com/ukbbi/UNNS, commit 5754abcc871c4e9eb2fd7886d4d674df7d4de323, blob e7675bbe0c3420c6f392f5fe1dad7f9e8349919e (multiplier bound 40000); reproduced by an independent exhaustive search with exact arithmetic and recorded as `three_component_fibre` in the evidence file | Chapter 6, new example; remarks on further fibres and open problems: the maximum number of components is at least 3, and whether four or more occur is open |
| evidence-record scopes: the pair test is not exhaustive (section 5); the rigidity cases concern degree 4 only | this record |

Not claimed: the review is neither a referee report nor a novelty assessment, and the reviewer did not complete the full evidence script; no frozen or original file was modified.
