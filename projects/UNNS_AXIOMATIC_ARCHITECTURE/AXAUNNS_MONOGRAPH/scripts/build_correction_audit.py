#!/usr/bin/env python3
"""Build stage3/CORRECTION_AUDIT.csv from the frozen CORRECTIONS.md and REGISTER.md files.

For each correction entry C-vNNN-NN the script reads (never writes) the frozen sources and records
  - the exact line of the correction in CORRECTIONS.md and its verbatim text,
  - the location (file, line) and an excerpt of the ORIGINAL claim in the earlier register,
  - the location of the corrected or replacing statement,
and combines them with the audit data below (audited class, verdict, the statement used in the manuscript).
Usage: python3 scripts/build_correction_audit.py [--frozen PATH] [--out PATH]
"""
import argparse
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)

# (id, correction release, row index in the table (1-based) or 'text', [(release,token) original claims],
#  [(release,token) corrected/replacing statements], audited class, verdict, manuscript statement, note)
A = []


def add(cid, aff, repl, cls, verdict, stmt, note=""):
    A.append(dict(id=cid, aff=aff, repl=repl, cls=cls, verdict=verdict, stmt=stmt, note=note))


add("C-v002-01", [("v001", "@SOURCE_PROVENANCE.md")], [("v002", "@SOURCE_PROVENANCE.md")], "provenance", "confirmed",
    "The continuation s(x)=4x is cited as IAS-I v003 T2.")
add("C-v002-02", [("v001", "T02")], [("v002", "T12")], "corrected", "confirmed",
    "AXA-T02: if D(s(x))>D(x) along the orbit, n->s^n(o) is injective and the orbit is a copy of (N,S,0). Reading as a directed graph path additionally needs E(x,s(x)) along the whole orbit (AXA-T12); non-recurrence itself needs no such hypothesis.")
add("C-v002-03", [("v001", "T05")], [("v002", "T14")], "corrected", "confirmed",
    "AXA-T05 with: distinct labels give distinct multipliers (T14: (N+1)^k/N^(k-1) is in lowest terms with denominator N^(k-1)); the multiplier is not monotone in N for k>=3 (k=3: 8 at N=1, 27/4 at N=2).")
add("C-v002-04", [("v001", "T06")], [], "qualified", "confirmed",
    "AXA-T06 density statement is the classical count: for m=k-1>=2 the number of m-th-power-free integers up to X is sum_{d>=1} mu(d) floor(X/d^m) = X/zeta(m) + O(X^(1/m)).")
add("C-v002-05", [("v001", "C01")], [("v002", "T09")], "qualified", "confirmed",
    "Degree ties are sparse for n<=50 (AXA-T09); global sparsity is open (AXA-O08).",
    "Original claim: AXA-C01 of v001. Replacing statement: v002 AXA-T09 and AXA-O08.")
add("C-v002-06", [("v001", "T07")], [], "qualified", "confirmed",
    "AXA-T07 together with: the ratio log2 F(4^n)/(D-1) equals 0.5 for 1<=n<=3 and is undefined at n=0.")
add("C-v002-07", [("v001", "O02")], [("v002", "O02")], "editorial", "confirmed",
    "AXA-O02 is split into (i) the established obstruction to parameter-free first-order identification of origins for k>=3 and (ii) recovery through stronger languages or alternative interpretations.")
add("C-v002-08", [("v001", "@scripts")], [("v002", "@scripts")], "code", "confirmed",
    "No statement affected. The v002 history engine uses tuple keys (k,a) with no range restriction; its values for k<=64 agree with the frozen Binary Architecture baseline and for k<=22 with an independent predecessor recursion.")
add("C-v004-01", [("v003", "T17")], [], "corrected", "confirmed",
    "AXA-T17: r_N>=4 with equality iff N=1; no elementary step is an identity; the identity of the multiplier monoid is 1, represented by the empty route, and the empty route is the only route with multiplier 1 (this is the content of the statement).")
add("C-v004-02", [("v003", "T18")], [], "corrected", "confirmed",
    "AXA-T18 (2) with corrected hypotheses: M|N, N*M | x and N(M+1)^2/M | x. For M|N the left side (x perp N) perp M is defined iff N*M | x (example x=18, N=M=2: 18 perp 2 = 81 is odd, so the left side is undefined). The ratio formula is unchanged.",
    "The corrected hypotheses are stated only in the v004 CORRECTIONS file; the v003 register keeps the original hypotheses (frozen).")
add("C-v004-03", [("v003", "T20")], [("v003", "T19")], "corrected", "confirmed",
    "AXA-T20: the generative commuting square exists iff both two-step routes are admissible, i.e. v_p(N)+v_p(M)<=v_p(x) for all p (T19). N|x and M|x separately is not enough (x=4, labels 2 and 4). Statements on symmetry of admissibility, numerical commutativity and the dynamical level are unaffected.")
add("C-v004-04", [("v003", "T21"), ("v003", "T22")], [("v004", "T28")], "corrected", "confirmed",
    "AXA-T22 classifies the pairs with r_N r_M integral (integrality is necessary for infinite iteration). Infinite iteration needs, in addition, the first round admissible; for an integral pair this holds iff N | x (AXA-T28, part 4, k=2).")
add("C-v004-05", [("v003", "T23")], [], "corrected", "amended",
    "AXA-T23: the multiplier group is cancellative; what fails is the determination of the route (or its length) by its multiplier, which is different from failure of algebraic cancellation. The finding that no single multiplier equals a pair multiplier for labels <=1000 is, for all lengths and degrees, the INHERITED statement IAS-I v001 T3 (not re-read here).",
    "Stage 3: the inherited element of this correction was missing from the first register; T23 now carries class inherited_part and the external input IAS-I v001 T3. The inherited part is not re-run and not claimed as new.")
add("C-v004-06", [("v003", "@REGISTER.md")], [], "corrected", "confirmed",
    "Atlas entry, column B (single steps (x,N)->x perp N): cancellation holds in both arguments (not 'not applicable').", "Atlas table only; no theorem affected.")
add("C-v004-07", [("v003", "T24")], [], "corrected", "confirmed",
    "AXA-T24: '1 is not a successor' holds on all of Z_{>0} (checked k=2,3,4). '1 is the only state without a predecessor' fails on Z_{>0} (a fraction 1-2^{-k} of states have none) and holds on the carrier {2^{kj}} generated from 1; induction holds on that carrier and fails on Z_{>0}.")
add("C-v005-01", [("v004", "T29")], [], "corrected", "confirmed",
    "AXA-T29: the set of degrees at which a word is integral is the segment 2..k_max of the architecture (empty if k_max=1); k=1 is only an arithmetic extension of rho_k=A Q^k. A word with k_max=1 is integral at no admissible degree. Formula and thresholds unchanged.")
add("C-v005-02", [("v004", "T28")], [("v004", "T28")], "corrected", "confirmed",
    "AXA-T28 part 4 for every k>=2: the domain invariant of an integral pair (N,M) is D=N^(k-1); infinite iteration iff D_w | x and rho is an integer.")
add("C-v005-03", [("v004", "@REGISTER.md")], [("v005", "@REGISTER.md")], "qualified", "confirmed",
    "Composition convention: H.F means 'apply F first'. With the opposite convention the two cancellation failures of AXA-T36 swap sides; both fail in either convention.")
add("C-v006-01", [("v005", "T36")], [], "corrected", "confirmed",
    "AXA-T36 part 1 (composition law (D2,rho2).(D1,rho1)=(lcm(D1,den(rho1/D2)),rho2 rho1)) is the composition law of ANS-T47 (ANS-I v014) in other coordinates: INHERITED (equivalent form), verified on 20,000 + 8,000 random word pairs. Part 2 (explicit witnesses u=(1,2), v=(2,1), every k>=2) remains a NEW REFINEMENT.")
add("C-v006-02", [("v005", "T37"), ("v005", "T38")], [], "qualified", "amended",
    "AXA-T37, T38 (universal cancellative quotient; equalization by one label): NEW CANDIDATE RESULT, no novelty claim. The map w -> (D,E) lands in a direct sum of bicyclic monoids, so the classical congruence theory of the bicyclic monoid (not consulted) may give T37 as a corollary. Related, to be cited: IAS-I v006 C2.1 (a different monoid).",
    "Stage 3: the first register omitted the bicyclic-monoid qualification and the novelty statement; both are restored.")
add("C-v006-03", [("v006", "T40")], [], "provenance", "confirmed",
    "The identity r_8 r_9 = r_1 r_2 r_4 = 225/2 (control of AXA-T40) already appears in IAS-I v001 T5 as a witness that M(G_2) lacks the refinement property. IAS-I v001 T5 is the antecedent of the content-fibre viewpoint.",
    "Contextual provenance only; the certificates for 288 and 1400/3 are not inherited.")
add("C-v006-04", [("v005", "O25")], [("v006", "T39")], "superseded", "confirmed",
    "AXA-T39: a pair of contents is identified iff both lie in one component of the fibre graph. AXA-O25 is answered negative for k=2..6 and open only as AXA-O28 for larger k (resolved for all k by T45).")
add("C-v006-05", [("v005", "@SOURCE_PROVENANCE.md")], [("v006", "@SOURCE_PROVENANCE.md")], "provenance", "confirmed",
    "The v005 statement that repository pages were not reachable concerns the web host; the sources were afterwards read in the local clone at the pinned commit.")
add("C-v006-06", [("v005", "T30")], [], "provenance", "confirmed",
    "AXA-T30 to T34: no counterpart found in the sources read; classification unchanged.")
add("C-v006-07", [("v006", "@scripts")], [("v006", "@scripts")], "code", "confirmed",
    "No theorem affected. The first fibre enumeration for k>=3 stopped at the first label with r_N above the remaining multiplier; since N->r_N is not monotone for k>=3 (r_1=2^k>r_2) it missed contents. Replaced by a scan of every label below the remaining multiplier, cross-checked against brute force.",
    "Correction of working code stated in the text after the v006 table; it is the one entry of the register that is not a table row.")
add("C-v007-01", [("v006", "T43"), ("v006", "O28")], [("v007", "T45")], "superseded", "confirmed",
    "AXA-T43 part (3) is superseded by AXA-T45: the complete fibre of rho_k(4,14,15) is {(4,14,15),(5,7,24)} for every k>=2, hence F_A is not equivalent to F_B in all degrees. AXA-O28 is resolved.")
add("C-v007-02", [("v006", "T43")], [("v007", "T44")], "qualified", "confirmed",
    "AXA-T43 'Observation (not a theorem)' on (prod N, prod(N+1))-collisions: explained for k>h(prod N) and 1<Q_0<2 by AXA-T44 (product fibres), later sharpened to 1<Q_0<=2 (T56); otherwise it remains a statement about census data.")
add("C-v007-03", [("v006", "O26")], [("v007", "T46")], "superseded", "confirmed",
    "AXA-O26 is resolved for cancellative targets by AXA-T46; the associative-only case is AXA-O32 (partly resolved by T50 to T55).")
add("C-v007-04", [("v006", "O29")], [("v007", "T44")], "editorial", "confirmed",
    "AXA-O29 and AXA-O30 are unchanged; AXA-T44 and AXA-O33 mark the part reducible to product fibres.")
add("C-v008-01", [("v007", "T49")], [("v008", "T53")], "withdrawn", "confirmed",
    "AXA-T49 (universal-object statement of two-sorted representations) is WITHDRAWN and replaced by AXA-T53(b). The v007 assertion f(x)=f(1)g(x), with g valued in the group of fractions of the monoid generated by the label values h(N), fails because that group need not contain f(1) (C=(N_0,+), f=1, h=0). Correct statement (T53(b)): take the group of fractions of the whole target; the universal objects are Q_{>0}^x (normalized f(1)=0), Z+Q_{>0}^x (abelian group targets, f(1) free) and Z*Q_{>0}^x (arbitrary group targets). The reading that torsion appears when labels are identified with states is unchanged and is proved in T53(b)(3).",
    "T49 stays in the crosswalk with class withdrawn, never cited as a theorem.")
add("C-v008-02", [("v007", "T44")], [("v008", "T56")], "sharpened", "confirmed",
    "AXA-T44: for k>h(A_0) and 1<Q_0<=2 one has A(c)=A_0 and B(c)=B_0 (a=2 is excluded at Q_0=2 by a<Q_0), so the fibre is the k-independent product fibre (T56).")
add("C-v008-03", [("v007", "T46")], [("v008", "T53")], "sharpened", "confirmed",
    "AXA-T46 holds for left cancellative targets (T53(a)); the v007 proof used left cancellation only. Right cancellation alone is AXA-O35 (open).")
add("C-v008-04", [("v007", "O32")], [("v008", "T50"), ("v008", "O32")], "superseded", "confirmed",
    "AXA-O32 partly resolved by T50 to T55: U_k is not commutative (for every k>=2), not left cancellative, has no zero, has free submonoids, and the hierarchy over U_k^ab and G_k is strict.")
add("C-v008-05", [("v007", "O33")], [("v008", "T56")], "superseded", "confirmed",
    "AXA-O33: a finite parametrization of every fibre in every degree is given (T56); the classification of fibres with more than one pair (A,B) remains open.")
add("C-v008-06", [("v007", "@REGISTER.md")], [("v008", "T50")], "editorial", "confirmed",
    "Numbering: T50 singleton classes, T51 free submonoids and non-commutativity, T52 failure of left cancellation, T53 left cancellation suffices and corrected two-sorted theorem, T54 hierarchy, T55 recurrence contrast, T56 fibre parametrization, T57 to T59 Gaussian. Neither review's numbering is used.")
add("C-v008-07", [("v006", "O27")], [("v008", "T57")], "superseded", "confirmed",
    "AXA-O27: the Gaussian part is addressed by T57 to T59; the dyadic comparison is not resolved at v008 and no claim is made about Q_2^x/(Q_2^x)^k (AXA-O36).")
add("C-v009-01", [("v008", "T59")], [("v008", "T59"), ("v009", "T60")], "withdrawn", "confirmed",
    "AXA-T59 (a), (b), (c) unchanged: (c) the restriction psi: G_k -> K^x/(K^x)^k is injective iff 8 does not divide k, with kernel {0,(k/2)e_2} for 8|k. The interpretive 'Reading' sentence (abstractly all these groups are the direct sum of Z/k, the distinction only relative to the structure) is withdrawn for 8|k and replaced by AXA-T60: G_k and G_k^G are isomorphic iff 8 does not divide k.",
    "What is withdrawn is one interpretive sentence, not the theorem T59. The class 'withdrawn' applies to the sentence only (Section A of the register); the crosswalk class of T59 is 'corrected'. No amendment needed.")
add("C-v009-02", [("v008", "T53"), ("v008", "T58")], [("v009", "T63")], "qualified", "confirmed",
    "AXA-T53(b) and T58 unchanged. The choice of a common admissible source x divisible by all N_j^(k-1) of both words is sufficient: the state before step j is x*prod_{i<j} r_{N_i}, divisible by prod_{i>=j} N_i^(k-1) because each earlier step removes only N_i^(k-1). A wording refinement, not a repair.")
add("C-v009-03", [("v008", "O36")], [("v009", "T62"), ("v009", "T66")], "superseded", "confirmed",
    "AXA-O36 is resolved by T62 to T64 (nonzero dyadic architecture) and T66 (full completed relation, left-cancellative representations).")
add("C-v009-04", [("v008", "@REGISTER.md")], [("v009", "T60")], "editorial", "confirmed",
    "Numbering: T60 Gaussian isomorphism criterion, T61 dyadic multiplier surjectivity, T62 dyadic connectivity, T63 universal dyadic representation, T64 finite decomposition, T65 integer-to-dyadic map, T66 collapse at zero.")
add("C-v009-05", [("v008", "O27")], [("v009", "O40")], "superseded", "confirmed",
    "AXA-O27 narrowed: the completed relation as a partial-action monoid (its multiplier monoid and universal cancellative quotient) is carried as AXA-O40.")
add("C-v009-06", [("v009", "T62")], [], "provenance", "confirmed",
    "AXA-T62 for k=2 is already known (BIA-I v002, BIA-14) and is not claimed as new; T62 is stated for every k>=2 and strengthened by T70 (directed diameter exactly 2).")
add("C-v010-01", [("v010", "T67")], [("v010", "T67")], "not-adopted", "confirmed",
    "AXA-T67 (3) as registered: B_k(R)=F^x/J_R^k whenever F^x/J_R is a torsion group. The first review's claim that B_k(R) is a group for every weakly connected architecture is not established by its argument (invertibility of [x] does not give invertibility of [N] modulo J^k). The general case was AXA-O41; Supplement A (Stage 3 review: accepted) proves the group property by working modulo J.",
    "Stage 3: Supplement A is a replacement proof, not a reinstatement of the rejected argument (stage3/SUPPLEMENT_A_REVIEW.md).")
add("C-v010-02", [("v010", "T67")], [], "confirmed", "confirmed",
    "AXA-T67 (4): the projection F^x/J_R^k -> F^x/(F^x)^k is onto and is an isomorphism iff J_R^k=(F^x)^k; this holds if J_R=F^x.")
add("C-v010-03", [("v010", "T68")], [], "qualified", "amended",
    "AXA-T68: the universal group of the signed-integer architecture is Z/2 + G_k for all k (J_Z=Q_{>0}^x). For odd k its exponent is 2k, so the architecture is a countermodel to 'connected + associative + cancellative implies exponent k'. For even k the group coincides with Q^x/(Q^x)^k and has exponent k (J_Z^k=(Q^x)^k although J_Z is not Q^x). Hence J_R=F^x is sufficient, not necessary, for the standard group; the sharp criterion is J_R^k=(F^x)^k.",
    "Stage 3: the first register wording ('the sign sector survives only for odd k') was imprecise; the group formula is correct for all k and only the countermodel is restricted to odd k.")
add("C-v010-04", [("v009", "O39")], [("v010", "T69")], "adopted", "confirmed",
    "AXA-T69: weak connectivity and J_R=F^x for characteristic-zero local domains; IAS-I v002 T1 (inherited, NOT_RERUN) supplies the seed [2]=0. No completeness, valuation or Hensel assumption.")
add("C-v010-05", [("v009", "O40")], [("v010", "T73")], "adopted", "confirmed",
    "AXA-T73: associative collapse for any commutative ring; right cancellation also collapses. The partial-action monoid is not resolved (AXA-O40).")
add("C-v010-06", [("v009", "O39")], [("v010", "T70")], "adopted", "confirmed",
    "AXA-T70: two-step accessibility, stated for complete rings (Henselian suffices; remark (a)); the proof uses only Hensel's lemma.")
add("C-v010-07", [("v010", "T72")], [("v010", "T72")], "confirmed", "confirmed",
    "AXA-T72 is a different invariant from BIA-22: at k=2 the two universal groups are isomorphic and they differ exactly when 4 | k. It does not resolve BIA-O6.")
add("C-v010-08", [("v009", "@REGISTER.md")], [("v010", "T67")], "editorial", "confirmed",
    "Numbering: T67 general theorem, T68 signed integers, T69 local domains, T70 two-step accessibility, T71 local-field formula, T72 visibility, T73 collapse.")
add("C-v010-09", [("v010", "@scripts")], [("v010", "@scripts")], "editorial", "confirmed",
    "The reviews' own computations were not run; all numerical evidence of v010 is from scripts/run_axa10.py and the independent scripts/verify_axa10.py. Interpretive sentences of the reviews are not statements of the register.")
add("C-v010-10", [("v009", "T62")], [("v010", "T70")], "sharpened", "confirmed",
    "AXA-T62 strengthened (not corrected) by AXA-T70: directed diameter exactly 2 for every k>=2.")
add("C-v010-11", [("v009", "O38"), ("v009", "O39"), ("v009", "O40")], [("v010", "T67"), ("v010", "T69"), ("v010", "T73")], "superseded", "confirmed",
    "AXA-O38 narrowed (T67), O39 resolved for local domains and local fields (T69 to T71), O40 narrowed (T73); the comparison-table row 'full completed dyadic relation' is refined to {1,e} for associativity alone and trivial for either cancellation law.")
add("C-v010-12", [("v009", "T66")], [("v010", "T73")], "qualified", "confirmed",
    "AXA-T66 statement and proof unchanged; T73 shows that its hypothesis (Z_2) can be dropped (any commutative ring) and that right cancellation also suffices.")
add("C-v011-01", [("v011", "T77")], [("v011", "T77")], "corrected", "confirmed",
    "AXA-T77 (3): for N_1=2, N_{m+1}=A_m^(m+3) the first active labels are N_2=2^4, N_3=2^25, N_4=2^180, N_5=2^1470, N_6=2^13440 (the review's list 2, 256, 2^45, 2^324 is inconsistent with the recursion). Theorem and proof unaffected.")
add("C-v011-02", [("v011", "T77")], [], "qualified", "confirmed",
    "AXA-T77: tail bound 0<L-B_m/2^(s_m)<6*2^(-a_{m+1})<2^(-m s_m) with reduced denominator exactly 2^(s_m); criterion generalized to limsup a_{m+1}/s_m = infinity for strictly increasing exponents (T77(2)); L<3 suffices.")
add("C-v011-03", [("v011", "T78")], [("v011", "T78")], "not-adopted", "confirmed",
    "Normalization is a convention: the state is divided by the product of the active labels A_m and by 2^(ks) (s = number of neutral label-1 steps). By T78 every real x>1 is a normalized limit, so a transcendental limit is a property of the schedule, not of the nesting law; canonical emergence is AXA-O45.")
add("C-v011-04", [("v011", "T75")], [("v010", "T69")], "qualified", "confirmed",
    "AXA-T75 (1): J_F=F^x follows from N=1/(a-1); weak connectivity of the field architecture comes from T69 (a field is a characteristic-zero local domain); the universal object is F^x/J_F^k because F^x/J_F is trivial.")
add("C-v011-05", [("v008", "T59")], [("v008", "T59"), ("v009", "T60")], "not-adopted", "amended",
    "The v011 item (that the 8 does not divide k criterion of T60 is an abstract-isomorphism statement, not a statement about preservation of power classes) is inaccurate and is withdrawn in part by v012 item 1 (C-v012-01). Two distinct theorems have the same boundary: v008 T59(c) (psi injective iff 8 does not divide k, i.e. Gaussian extension preserves the integer power classes) and v009 T60 (G_k isomorphic to G_k^G iff 8 does not divide k). The review's row 'integer -> Gaussian: preserved subject to the 8 does not divide k criterion' is supported by T59(c). The row 'integer -> dyadic' is T65 (never injective).",
    "Stage 3: class not-adopted is what v011 recorded. The Stage 2 register did not say that v012 item 1 reverses the reasoning of v011 item 5 (the review's row is supported by T59(c)); the register entry now says so, and C-v011-05 is no longer listed among the plain not-adopted proposals.")
add("C-v011-06", [("v011", "T75"), ("v011", "T76")], [("v011", "T80")], "confirmed", "confirmed",
    "AXA-T75, T76: adjoining a transcendental generator creates new coordinates, adjoining its roots can destroy them; U_k(F) depends only on F^x/(F^x)^k and on the abstract field and cannot see which real number was adjoined (Q(pi) is isomorphic to Q(e)); by T80 it cannot distinguish a rational from a transcendental limit.")
add("C-v011-07", [("v011", "T79")], [("v011", "T79")], "confirmed", "confirmed",
    "AXA-T78, T79: a single dyadic admissible history has normalized limit e^k; transcendence of e^k is Hermite's theorem plus the fact that a power of a transcendental number is transcendental.")
add("C-v011-08", [("v011", "T75")], [("v011", "T75")], "adopted", "confirmed",
    "AXA-T75 (2): E^x/(E^x)^k is isomorphic to F^x/(F^x)^k + (sum over associate classes of irreducibles of Z/k) for E=F(T) with T algebraically independent over F; the map F^x/(F^x)^k -> E^x/(E^x)^k is injective.")
add("C-v011-09", [("v011", "@REGISTER.md")], [("v011", "O45")], "editorial", "confirmed",
    "The register states only theorems; research targets appear as AXA-O45 to O49. The title 'Transcendental Architecture and Generative Completeness' is used for v011 (and for Part IV of the monograph).")
add("C-v011-10", [("v011", "@SOURCE_PROVENANCE.md")], [], "editorial", "confirmed",
    "External markup of the review is not copied; classical results are cited by name only.")
add("C-v011-11", [("v011", "T67")], [("v010", "T67")], "editorial", "confirmed",
    "The general theorem U_k(R)=F^x/J_R^k is AXA-T67 of v010 (complete, verifier 14/14).")
add("C-v012-01", [("v011", "@CORRECTIONS.md")], [("v008", "T59"), ("v009", "T60")], "withdrawn", "confirmed",
    "Withdrawn in part: the v011 CORRECTIONS item 5 explanation is inaccurate. v008 T59(c) states that the restriction of the integer power classes to the Gaussian architecture is injective iff 8 does not divide k (kernel {0,(k/2)e_2} for 8|k); v009 T60 (G_k isomorphic to G_k^G iff 8 does not divide k) lists the same boundary. Two distinct theorems with the same boundary.",
    "A correction of a CORRECTIONS file, not of a registered theorem.")
add("C-v012-02", [("v011", "T75")], [], "corrected", "confirmed",
    "AXA-T75 (1): the universal left-cancellative representation is F^x -> F^x/(F^x)^k, a group of exponent DIVIDING k (trivial for algebraically closed F; at most 2 for the reals), not necessarily equal to k. The decomposition statements are unaffected.")
add("C-v012-03", [("v011", "T78")], [], "corrected", "confirmed",
    "AXA-T78, Reading (a): under the stated normalization the limits are the reals x>1 (not 'any real'). If the greedy expansion terminates (x rational), the finite history is continued indefinitely by neutral label-1 steps, which leave the normalized value unchanged.")
add("C-v012-04", [("v011", "T80")], [("v012", "T88"), ("v012", "T89")], "qualified", "confirmed",
    "AXA-T80: the observations are synchronized active-stage observations of the class [x_m]; the number and timing of padding steps are not part of the class. Part (2) concerns a single degree k; the finite-family version is T88 and the complete-family version is T89.")
add("C-v012-05", [("v012", "@REGISTER.md")], [("v012", "T81")], "editorial", "confirmed",
    "Numbering: T81 threshold, T82 growth coordinate, T83 multiplicative dichotomy, T84 consecutive and modular, T85 divisibility, T86 embedding, T87 two-degree reconstruction, T88 finite-family blindness, T89 complete-family recovery.")
add("C-v012-06", [("v011", "T77")], [("v012", "T81")], "sharpened", "confirmed",
    "AXA-T81, Lemma 0: 2^(-a_{m+1}) <= L-Q_m < 4L*2^(-a_{m+1}) for exponents strictly increasing from some index on; the v011 constant 6 is not used.")
add("C-v012-07", [("v012", "T84")], [("v012", "T84")], "provenance", "confirmed",
    "Classical input of T84: Mahler-Manin theorem, Barre-Sirieix, Diaz, Gramain, Philibert, Invent. Math. 124 (1996), 1-9 (for complex q with 0<|q|<1 at least one of q, J(q) is transcendental); the identity j=(t+256)^3/t^2 is classical. Cited, not claimed as new.")
add("C-v012-08", [("v012", "O46")], [("v012", "T87")], "adopted", "confirmed",
    "AXA-T87 with scope: a label is a carrier element, so the labelled pair of families encodes the field; T87 is an encoding-faithfulness result, not an intrinsic detection of transcendence from unlabelled or single-degree data. O46 is reduced, not resolved.")
add("C-v012-09", [("v010", "O41")], [("v010", "O41")], "not-adopted", "confirmed",
    "The proof proposed in the review after v010 was not supplied for v012, so nothing was registered and AXA-O41 stays as in v010. Stage 3: the proof is Supplement A of the review packet; reviewed and accepted, unnumbered, until the Collective records acceptance.")
add("C-v012-10", [("v012", "T85")], [("v012", "T85")], "adopted", "confirmed",
    "AXA-T85: t=ceil((b-v_p(x))/k) applications of label p-1 raise v_p by k each and suffice to prepare the divisor (p-1)^((k-1)b); T85 proves the statement directly from an arbitrary state, so the dilation remark is unnecessary.")
add("C-v012-11", [("v012", "O45")], [("v012", "O50")], "confirmed", "confirmed",
    "AXA-O45 and AXA-O50 remain open (limsup Theta_m<=1 in general; N_m=2^(m^2) undetermined).")
add("C-v012-12", [("v012", "@scripts")], [], "editorial", "confirmed",
    "The reviews' statements about their own verification runs are not evidence of the register; v012 has its own generator and independent verifier.")
add("C-v012-13", [("v012", "@SOURCE_PROVENANCE.md")], [], "editorial", "confirmed",
    "External markup of the reviews is not copied; classical results are cited by author and journal only.")

REL_FILE = lambda r: "AXA_I_%s" % r


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().split("\n")


def locate(frozen, rel, token):
    """Return (relpath, line, excerpt) of the claim token in the register of release rel."""
    if token.startswith("@"):
        name = token[1:]
        base = os.path.join(frozen, REL_FILE(rel))
        p = os.path.join(base, name)
        rp = "%s/%s" % (REL_FILE(rel), name)
        if name.endswith(".md") and os.path.exists(p):
            return rp, 1, "(whole file)"
        return rp, 0, "(file or folder named in the correction; not part of the staged review material, location by name only)"
    path = os.path.join(frozen, REL_FILE(rel), "REGISTER.md")
    L = read_lines(path)
    tid = token
    full = "AXA-" + tid
    pats = [re.compile(r"^#{2,3}\s+%s\s+—" % re.escape(full)), re.compile(r"^\|\s*%s\s*\|" % re.escape(full)),
            re.compile(r"^- \*\*%s\b" % re.escape(full)), re.compile(r"^\|\s*%s\s*\|" % re.escape(full))]
    for p in pats:
        for i, l in enumerate(L):
            if p.match(l):
                text = l
                if l.startswith("#"):
                    j = i + 1
                    buf = []
                    while j < len(L) and not re.match(r"^#{2,3}\s", L[j]) and len(" ".join(buf)) < 360:
                        if L[j].strip():
                            buf.append(L[j].strip())
                        j += 1
                    text = l.lstrip("# ") + " :: " + " ".join(buf)
                return "%s/REGISTER.md" % REL_FILE(rel), i + 1, re.sub(r"\s+", " ", text)[:300]
    for i, l in enumerate(L):
        if full in l:
            return "%s/REGISTER.md" % REL_FILE(rel), i + 1, re.sub(r"\s+", " ", l)[:300]
    return "%s/REGISTER.md" % REL_FILE(rel), 0, "(token not found)"


def corrections_rows(frozen):
    """id -> (relpath, line, text) from the CORRECTIONS.md tables; C-v006-07 from the text after the v006 table."""
    out = {}
    for v in (2, 4, 5, 6, 7, 8, 9, 10, 11, 12):
        rel = "v%03d" % v
        p = os.path.join(frozen, REL_FILE(rel), "CORRECTIONS.md")
        L = read_lines(p)
        n = 0
        for i, l in enumerate(L):
            if l.startswith("|"):
                cells = [c for c in l.strip().strip("|").split("|")]
                if i >= 2 and not set(l.replace("|", "").strip()) <= set("-: "):
                    if n == 0 and (l.lower().startswith("| v00") or l.startswith("| #") or l.startswith("| Source") or l.startswith("| v0")) and ("location" in l or "Source" in l or "Clarification" in l or "Refinement" in l):
                        continue
                    n += 1
                    out["C-%s-%02d" % (rel, n)] = ("%s/CORRECTIONS.md" % REL_FILE(rel), i + 1, re.sub(r"\s+", " ", l.strip()))
        if v == 6:
            for i, l in enumerate(L):
                if l.startswith("**Correction of this release's own working code"):
                    out["C-v006-07"] = ("%s/CORRECTIONS.md" % REL_FILE(rel), i + 1, re.sub(r"\s+", " ", l.strip()))
    return out


def write_md(path, A, rows):
    from collections import Counter
    cnt = Counter(x["cls"] for x in A)
    L = []
    L.append("# Correction audit (Stage 3)\n")
    L.append("Scope: the 78 identifiers `C-vNNN-NN` of `CORRECTION_REGISTER.md`, each checked against the frozen CORRECTIONS file that reports it and against the earlier register that holds the affected claim. The machine-readable table is `CORRECTION_AUDIT.csv` (verbatim correction text with file and line, location and excerpt of the original claim, locations of the corrected or replacing statement, audited class, verdict, and the statement used in the manuscript). It is produced by `scripts/build_correction_audit.py`, which reads the frozen files and never writes to them.\n")
    L.append("## Count reconciliation\n")
    L.append("The CORRECTIONS tables contain 77 numbered rows (v002: 8, v004: 7, v005: 3, v006: 6, v007: 4, v008: 7, v009: 6, v010: 12, v011: 11, v012: 13). Row 8 of the v002 table (history engine) concerns code. A further code correction, `C-v006-07`, is reported in prose after the v006 table. Together these are the 78 identifiers; the script fails if a table row has no audit entry or an audit entry has no source row. No further numbered entry exists. Unnumbered scope paragraphs (v008: scope notes on the review material; v009: statements of the reviews not adopted, such as the table of universal objects for partial-action monoids) are not correction entries; they are recorded in `EDITORIAL_NOTES.md` as editorial context and are not used as sources of any statement.\n")
    L.append("## Result\n")
    L.append("| Verdict | Entries |\n|---|---|")
    vc = Counter(x["verdict"] for x in A)
    for k in ("confirmed", "amended"):
        L.append("| %s | %d |" % (k, vc[k]))
    L.append("")
    L.append("`confirmed`: the register entry reproduces the frozen correction with the right identifier, scope and class. `amended`: the Stage 2 register entry was imprecise or incomplete; the amendment is listed below and applied in `CORRECTION_REGISTER.md`. No entry was rejected, no identifier was renumbered, no frozen text was changed.\n")
    L.append("Audited classes: " + ", ".join("%s %d" % (k, cnt[k]) for k in sorted(cnt)) + ".\n")
    L.append("## Amendments to the Stage 2 register\n")
    for x in A:
        if x["verdict"] == "amended":
            L.append("- **%s** (%s). %s" % (x["id"], x["cls"], x["note"]))
    L.append("")
    L.append("## Corrected statements used in the manuscript, with source locations\n")
    L.append("Each row gives the statement the manuscript uses after the correction and the location of the correction text. The location of the original claim, its excerpt and the location of the replacing statement are in `CORRECTION_AUDIT.csv`. Statements are paraphrases of the frozen text; the frozen text prevails.\n")
    L.append("| ID | Class | Correction source | Statement used in the manuscript |\n|---|---|---|---|")
    for x in A:
        src, ln, _ = rows[x["id"]]
        st = x["stmt"].replace("|", "\\|")
        L.append("| %s | %s | %s:%d | %s |" % (x["id"], x["cls"], src, ln, st))
    L.append("")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frozen", default=next((q for q in (os.path.join(os.path.dirname(WS), "investigations"), os.path.join(os.path.dirname(WS), "UNNS_AXIOMATIC_ARCHITECTURE", "investigations")) if os.path.isdir(q)), os.path.join(os.path.dirname(WS), "UNNS_AXIOMATIC_ARCHITECTURE", "investigations")))
    ap.add_argument("--out", default=os.path.join(WS, "stage3", "CORRECTION_AUDIT.csv"))
    a = ap.parse_args()
    rows = corrections_rows(a.frozen)
    ids = [x["id"] for x in A]
    assert len(ids) == len(set(ids)) == 78, len(ids)
    missing = [i for i in ids if i not in rows]
    if missing:
        sys.exit("correction rows not found: %s" % missing)
    extra = [i for i in rows if i not in ids]
    if extra:
        sys.exit("unaudited correction rows: %s" % extra)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "correction_source", "correction_line", "correction_text_verbatim", "original_claim_locations",
                    "original_claim_excerpt", "corrected_statement_locations", "class_audited", "audit_verdict",
                    "statement_used_in_manuscript", "audit_note"])
        for x in A:
            src, ln, txt = rows[x["id"]]
            ol, ex = [], []
            for (r, t) in x["aff"]:
                p, l, e = locate(a.frozen, r, t)
                ol.append("%s:%d (%s)" % (p, l, t.lstrip("@")))
                ex.append(e)
            cl = []
            for (r, t) in x["repl"]:
                p, l, e = locate(a.frozen, r, t)
                cl.append("%s:%d (%s)" % (p, l, t.lstrip("@")))
            cl.append("%s:%d (correction text)" % (src, ln))
            w.writerow([x["id"], src, ln, txt, "; ".join(ol), " || ".join(ex), "; ".join(cl), x["cls"], x["verdict"],
                        x["stmt"], x["note"]])
    write_md(a.out.replace(".csv", ".md"), A, rows)
    amended = [x["id"] for x in A if x["verdict"] == "amended"]
    print("audit rows: %d; amended: %s" % (len(A), ", ".join(amended)))


if __name__ == "__main__":
    main()
