# IAS-I — Verification register

UNNS Research Collective. The register copies the check record of each release (`outputs/CHECKS.json`). A finite check tests a statement or one of its ingredients; it does not replace a proof, and no entry of this register changes the state of a statement.

## Check suites

| Release | Recorded run |
|---|---|
| R01 v001 | 18/18 PASS (Python 3.13.18, Linux) |
| R02 v002 | 15/15 PASS (Python 3.13.18, Linux) |
| R03 v003 | 17/17 PASS (Python 3.13.18, Linux) |
| R04 v004 | 12/12 PASS (Python 3.13.18, Linux) |
| R05 v005 | 17/17 PASS (Python 3.13.18, Linux) |
| R06 v006 | 16/16 PASS (Python 3.13.18, Linux) |

Re-execution at review: `RUN_VERIFY.bat` (Windows) or `python3 run_all.py` in each release folder; the record `outputs/CHECKS.txt` is overwritten by each run.

## R01 — v001

| Check | Tests | Status | Recorded result |
|---|---|---|---|
| K01 | T3 atoms | PASS | k=2: 30856 multisets of size>=2 with product <= 6001, none is a generator; k=3: 7803 multisets of size>=2 with product <= 3001, none is a generator; k=4: 2111 multisets of size>=2 with product <= 1501, none is a generator |
| K02 | C3.1 unique history | PASS | only the direct step for N<=3000 (k=2), 800 (k=3), 250 (k=4); control k=1: 1->4 has 2 histories |
| K03 | T1 canonical presentation (ratio sets) | PASS | 250 random ratio sets, states <= 240: Prim <= P <= Cl, equal reachability; 881 removals of a primitive all change it |
| K04 | C1.2 anchored generators | PASS | 250 random anchored seed sets, states <= 200: primary covering pairs lie in the seeds, generate, and are each necessary |
| K05 | C1.1 composite criterion | PASS | 600 composites: 435 preserve, 165 change reachability; criterion agrees in every case |
| K06 | section 4 experiment | PASS | x16 and x64/3 preserve reachability on states<=1500; x24 on all integers adds 1->24; on domain DZ it preserves exactly when 2\|D or 3\|D (D<=30) |
| K07 | T2 invariants and non-invariants | PASS | core map and ancestry inclusion unchanged for y<=2500 (135 cores) while 239 ancestry sets grow; complete histories of 72: 4 -> 5 with x16; histories 3->64: 2 -> 3 with x64/3 |
| K08 | T4 critical exponent (floating point) | PASS | drift inequality of the proof holds in 28170 cases (composites of 2-3 labels); roots: nesting 1.546381..1.546381, +x16 1.550994, +x64/3 1.549338, +x2 1.680811 (reproduces the recorded 1.680811); partial drift sums at 2,3 positive |
| K09 | T6 reversible reachability | PASS | 1840 walks from pm to m (primes p<200, m<=40) constructed as in the proof; all 215280 steps are legal one-step moves |
| K10 | T5 common refinement, nesting witness | PASS | r8 r9 = r1 r2 r4; both realised 8->900 (7 histories); least different-content merger y<=800 is 784 (agrees with the recorded value) |
| K11 | T5 explicit relation | PASS | r2^(k(k-1)) r3^(k^2) = r1^(k^2+2k-1) holds exactly for k = 2..40 (k=2: r2^2 r3^4 = r1^7) |
| K12 | T7 successor from the value monoid | PASS | the unique z <= N+24 with (N^(k-1), z^k) an atom pair of the value monoid is N+1: N<=120 (k=2), N<=60 (k=3) |
| K13 | T7 successor from reachability | PASS | coprime covering pairs of reachability are exactly (a^(k-1),(a+1)^k): all states <=2500 (k=2), <=8000 (k=3) |
| K14 | T7 undirected one-step relation | PASS | successor on non-powers recovered (t<=800 k=2, t<=300 k=3); control t=25 has two solutions [2, 26]; addition identity checked on 54000 triples |
| K15 | T8 transport by a permutation of primes | PASS | anchors and products commute with the swap 3<->5 on 1554 words; abscissae 0.787885 vs 0.638731; words with E<=10^6: 80404 vs 10723 |
| K16 | T9 the case k=1 | PASS | k=1: reachability equals proper divisibility and Prim equals the set of primes (states <= 600) |
| K17 | C3.2 hierarchy of generator sets | PASS | 24 is primitive but not a value atom in {9/2,16/3,24}; 4 is not primitive in {2,4}; 24 lies in M but not in Cl for {9/2,16/3} |
| K18 | T2 identity levels are distinct | PASS | {2}~{2,4}: same reachability, different one-step; {2,3} vs {2,3,3/2}: same cores, different reachability and value monoid; {9/2,16/3} vs +24: same value monoid, different reachability and cores (states <= 600) |

## R02 — v002

| Check | Tests | Status | Recorded result |
|---|---|---|---|
| K01 | degrees; covers = labelled steps | PASS | k=2: degrees to 3000, covers to 6000; k=3: degrees to 3000, covers to 6000; k=4: degrees to 3000, covers to 6000 |
| K02 | T1 connectivity certificates | PASS | explicit two-sided paths p*h ~ h verified edge by edge; k=2: primes to 43, longest path 378; k=3: primes to 23, longest path 1262; k=4: primes to 13, longest path 2025; k=5: primes to 11, longest path 3762 |
| K03 | L2 no coincidence containing label 1 | PASS | 542731 pairs (a,e), k=2..7: r_a r_e / r_1 is never a ratio |
| K04 | L3 top label | PASS | 38832 candidates (k=2..4, a<=8, h in 1,2,3,5, j<=13): solutions occur only at j=0 (220) |
| K05 | C4.2, T5 degrees along the translation orbit | PASS | orbit formula on 1500 states; difference sequences of k=2..11 are pairwise distinct |
| K06 | C4.2, T9 valuation recovery from degrees | PASS | the floors (v+ke)//(k-1) determine v for v<120 and k<=11; Hermite identity for v<300 |
| K07 | L6 image labels | PASS | 11859 pairs (c S-smooth, b<=20000, S={2,3,5,7}): equal S-valuations of r_b and r_c force b=c*m with m prime to S |
| K08 | L7 squares and identities | PASS | 1200 dilated squares legal and commuting; the move identity holds |
| K09 | L7 polynomial identity | PASS | 12000 samples: the coefficient identity holds only for equal labels and multipliers |
| K10 | L8, T9 constructions on large integers | PASS | 24 complete constructions (k=2,3; q=3,5,7; e=2): legality, divisibility, avoided primes, v_q(N)=ke; largest multiplier 9766 bits |
| K11 | P12 single universal cover when x+1 is prime | PASS | 781 states x<6000 with x+1 prime: only the cover 4x meets every other cover |
| K12 | Conjecture C, finite range | PASS | no solution for x<=20000; three coincidences between other labels confirmed. A compiled search to 3000000 is recorded in outputs/CONJECTURE_C.txt |
| K13 | finite rigidity certificate under ambient degrees, G_2 | PASS | radius 5 ball around 1: 1448 states, 1306 individually distinguished by colour refinement started from distance and ambient numbers of upper and lower covers, hence fixed by every automorphism of the induced ball preserving these ambient numbers; fixed states <= 100: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 16, 17, 18, 19, 22, 24, 25, 26, 27, 28, 29, 30, 32, 33, 34, 35, 36, 37, 38, 39, 40, 42, 44, 45, 48, 49, 50, 51, 52, 54, 55, 56, 58, 60, 62, 64, 66, 68, 70, 72, 75, 76, 80, 81, 90, 91, 93, 95, 96, 98, 99, 100] |
| K14 | control k=1 | PASS | exchanging the primes 2 and 3 preserves the covering relation of proper divisibility and moves 2 |
| K15 | first-order classes | PASS | x<=200000: out-degree m prime iff x=p^(m-1); no lower cover iff squarefree |

## R03 — v003

| Check | Tests | Status | Recorded result |
|---|---|---|---|
| K01 | T1 coincidence theorem, direct search | PASS | no solution for x<=20000; 3727372 triples (x,N,b) |
| K02 | T1 reduced system, steps 1-3 | PASS | N<=400: 229 integer solutions with m>=2, all with b<=s-2 and j>=2; none satisfies s \| (x+1)(b+1) |
| K03 | T1 algebraic steps as formal identities | PASS | all identities used in steps 1-7 verified as polynomial identities |
| K04 | T2 shared covers of the other labels | PASS | 161144 pairs (x,N), x<=20000 |
| K05 | T2(i) formula for 4x | PASS | x<=4000: the formula holds for exactly one cover, 4x |
| K06 | T2(ii) formula for (x+1)^2 | PASS | x<=1500 and the 15 prime squares up to 47^2 |
| K07 | T3 formula for 2x+1 | PASS | x<=120: the formula holds for exactly one state, 2x+1 |
| K08 | T4 dyadic residue classes | PASS | 120015 membership tests, x<=3000, j<=9; complete partition for x<200, j<=6 |
| K09 | T4 square step | PASS | 25000 states; the induced map of classes is injective for j<=10 |
| K10 | T2 facts at the states 1 and 4 | PASS | 1, 4, 25 explicitly singled out |
| K11 | T6 balls for k >= 3 | PASS | 144 pointed balls of radius 3 (k=3,4) isomorphic to their translates; k=2 differs at radius 0 |
| K12 | P8 successor and squaring | PASS | x<3000 |
| K13 | B3 prime symmetries of finite grammars | PASS | exchange of 11 and 13 commutes with 25663 steps and moves 11 |
| K14 | B4 units and ring automorphisms | PASS | 8975 sampled steps over Z, Z[i] and F_2[t] preserved |
| K15 | C9.5 explicit formulas for 2, 3, 4 and 6 | PASS | the formulas single out 2, 3, 4, 6 in the ranges tested |
| K16 | T7 growth bound; P9 finite search for k = 3, 4, 5 | PASS | step bound x<4000; k=3: no coincidence for x<=100000 (11703 states); k=4: no coincidence for x<=1000000 (22701 states); k=5: no coincidence for x<=1000000 (4921 states) |
| K17 | P9 shared-cover formula for k = 3, 4 | PASS | k=3: 693 states x<=6000; k=4: 905 states x<=40000 |

## R04 — v004

| Check | Tests | Status | Recorded result |
|---|---|---|---|
| K01 | T1 finite neighbourhoods separate small states of G_2 | PASS | pointed balls of x<=60 pairwise non-isomorphic at radius <=3; states still unseparated by the invariant at radius 1, 2, 3: [54, 11, 0] |
| K02 | C2.3 translated balls for k=3, 4 | PASS | 64 pointed balls of radius 3 isomorphic to the ball around p*x |
| K03 | P2.4 bounds for the uniqueness radius | PASS | bounds rho(n) <= d(1,n)+R reproduced: 1:1, 2:10, 3:6, 4:2, 5:10, 6:10, 7:8, 8:8, 9:8, 10:8, 12:8, 15:10, 16:5, 18:5, 24:8, 25:5, 32:8, 64:7, 81:7, 100:6 |
| K04 | T5 the map D evaluated through covering formulas | PASS | x<=60: symbol and value agree with the arithmetic form; counts {'E': 1, 'O': 29, 'Z': 15, 'T': 15} |
| K05 | L4 codes separate integers | PASS | 1999000 pairs x<y<=2000: first differing symbol at index <= v2(y-x); equality in 1332308 |
| K06 | L4, T5 identities used for the symbol T | PASS | 50000 states |
| K07 | T5 addition and multiplication on the index set, through covers | PASS | 36 sums (exponents <6) and 16 products (exponents <4) |
| K08 | T5 comparison of joint orbits | PASS | x, n <= 600: the first 12 symbols agree only for n = x |
| K09 | R5.2 periodic codes | PASS | x = 2(4^l - 1) returns after exactly the word T Z^(l-1), l <= 200 |
| K10 | R5.2 orbit survey (observation, no statement depends on it) | PASS | x<=10000: {'reaches 1': 2737, 'enters a cycle of the family 2(4^l-1)': 552, 'exceeds 3000 bits': 6711} |
| K11 | T7, P8 monoid examples | PASS | <(2,0),(1,1),(0,2)>: swap preserves it (entries < 40) and (2,0)+(0,2)=(1,1)+(1,1) has no refinement; <2,3>: lower-cover sets separate all elements 4..499 |
| K12 | C9.1 Fibonacci word (finite illustration) | PASS | prefix of length 75025: no period < 2000; L+1 factors of length L; largest return gaps [3, 8, 13, 34, 55, 144] |

## R05 — v005

| Check | Tests | Status | Recorded result |
|---|---|---|---|
| K01 | T3(i) existential and universal parts against direct isomorphism of balls | PASS | 600 comparisons on 150 random connected digraphs on 7 vertices agree (230 isomorphic pairs) |
| K02 | P6 scaling is an induced embedding of the cover graph | PASS | 3600 states: upper and lower covers of cx inside cZ are the multiples of those of x |
| K03 | T7 the ball of the root occurs, induced, at every state | PASS | 117 states z: z times the ball of 1 is an induced pointed copy inside the ball of z |
| K04 | T7 no state other than 1 has all its finite patterns at 1 (sample) | PASS | k=2: z<=400 excluded by radius 1; k=3: z<=30 excluded by radius 7; k=4: z<=30 excluded by radius 8 |
| K05 | T7 radius at which an automorphism of the ball of 1 must fix x | PASS | k=2: 887 states certified by radius 5, smallest 1:1,2:5,3:3,4:1,5:5; k=3: 3363 states certified by radius 7, smallest 1:1,2:6,4:7,6:5,8:1; k=4: 1148 states certified by radius 7, smallest 1:1,6:5,8:7,10:7,12:7 |
| K06 | C7.1 the universal formula for 1 in G_2 | PASS | exactly one state x<=100000 has at most one upper cover, namely 1 |
| K07 | T8 finite parts of the scaling limit lie in G_k | PASS | 3000 steps between rationals become covering pairs of G_k after multiplication by a common denominator |
| K08 | P9 scaling by 2 does not reflect reachability | PASS | k=2..12: 2^(k-1) -> 3^k -> 3*4^k, while 3*2^(2k-1) is not reachable from 2^(k-2) (exhaustive) |
| K09 | P10 degrees in the undirected graph | PASS | 1 is the only vertex x<=100000 of degree at most one |
| K10 | T11 observationally null scalings | PASS | 32 balls of radius 3 reproduced at mx for a product m of three large primes; 620 non-admissible m change the number of covers |
| K11 | C11.1 divisibility fact used for coprime scalings | PASS | 552006 cases: for j-free m coprime to z, d^j \| mz implies d^j \| z, and likewise for j+1 |
| K12 | C14.1 the step u -> u+2 defined from covers in <2,3> | PASS | the existential formula selects u+2 for all u<2000; 0 is the only element without a lower cover |
| K13 | T14 forward walks give addition and multiplication | PASS | orbits of 0 in <2,3> (576 tests), of 1 under 4x in G_2 (144) and of position 0 in a word (576) |
| K14 | P15 translations of <2,3> are induced embeddings | PASS | x -> x+c preserves and reflects covers on all pairs below 120, c in {2,3,4,7} |
| K15 | P16 universal definitions of positions in the one-sided Fibonacci word | PASS | positions n<=40: the forbidden-pattern formula holds at n only (z<300); longest pattern 54 |
| K16 | T14 and P15: other upper cover reaches the odd elements of <2,3> | PASS | every element below 999 is s^n(0) or the other upper cover of one |
| K17 | T15 nested even palindromes and the centre of symmetry | PASS | palindrome lengths [2, 16, 74, 320, 1362], each central in the next; in a window the only position of mirror symmetry (radius 200, within 60 of the middle) is the centre |

## R06 — v006

| Check | Tests | Status | Recorded result |
|---|---|---|---|
| K01 | T2 root family: all neighbours of f(1), and the induced property on finite sets | PASS | 472 pairs (k, q), k=2..5, q<=120: complete neighbourhood of f(1); induced on sets of sizes [2764, 6115, 3036] for q<=11 |
| K02 | T3 relocation of arbitrary sets of leaves, k >= 3 | PASS | 3393 relocated leaves checked against their complete neighbourhoods; 12 maps f_L induced on finite sets |
| K03 | T4 a single relocated leaf: x is taken to (2x-1)^(k-1), prime to x | PASS | 723 pairs (k, x), x<400 (147 with 2x-1 not squarefree); 16 maps induced on finite sets; 3 -> 25 for k=3 |
| K04 | L5 algebraic ingredient: solutions of r_b r_e = r_u r_v with u != b | PASS | 488908 ordered solutions with u != b (labels to 600, 300, 200 for k=2,3,4) satisfy b=1 <=> v=1, then e=u |
| K05 | L6 connectivity without the translation step, k = 2 | PASS | every x in 2..200 is joined to 2 by steps with labels >= 2 through states <= 100000 |
| K06 | T8 direct scan: r_l r_{p(p-2)} = r_m r_p | PASS | 561223 pairs (p, l), odd p<=601, l<6p+60: the only solutions are l=p, m=p(p-2) |
| K07 | T8 equation E1 solved exhaustively in the branch j>0 | PASS | 8211523 triples (p, a, j), odd p<=4001, a \| p+1, 0<j<a: no solution |
| K08 | L9 the six-step word and its only admissible image labels | PASS | word legal from 1000 states 4\|x; candidates [2, 3, 4, 5, 6]; unique multiset of image labels (2, 2, 3, 3, 3, 3) |
| K09 | T10 move sequences realising a ratio in <2,3> | PASS | 586 random pairs (z, u) with zu an integer >= 2: every move legal, each path ends at 4^(M-n) zu |
| K10 | T10 induction identities at the labels p and p(p-2) | PASS | 3540 pairs (p, y): z1, z2 as stated, all new prime factors below p |
| K11 | T11 values of f(1): complete neighbourhoods against the criterion | PASS | c<=1500: both lists agree; 358 scales have a value other than c, the smallest c=9; at most 9 values for one scale |
| K12 | T11, C11.2 induced property and composition of the maps f_{c,d} | PASS | 25 maps induced on 2100 states; 625 compositions follow the stated law |
| K13 | F12 exclusions for self-embeddings that move the translation, 2<=x<=6, y<=30 | PASS | 148 of 150 pairs excluded; undecided [(2, 27), (5, 8)]; undecided with x not dividing y: [(2, 27), (5, 8)] |
| K14 | OP32 record: the analogous equation for k = 3 | PASS | 561223 pairs (p, l), odd p<=601, l<6p+60, k=3: only l=p, m=p(p-2); a computation, not a proof |
| K15 | C2.1 cancellation and commutation in the monoid of self-embeddings | PASS | 59052 states: f_q o m_2 = m_(q^k) o m_2 for k=2..5, q<40; values at 1 differ; both compositions induced |
| K16 | C3.1 embeddings with the same image of 1 that differ only on leaves, k >= 3 | PASS | 12 maps f_L with 1 not in L: f_L(1)=3^k, equal to m_(3^k) off L, induced on finite sets, pairwise different |
