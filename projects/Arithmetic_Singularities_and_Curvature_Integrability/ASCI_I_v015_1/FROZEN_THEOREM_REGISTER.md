# ASCI-I — FROZEN THEOREM REGISTER (versions v001 … v015.1)

UNNS Research Collective. Frozen at v015.1, December 2026. Unrefereed; no priority is claimed. The register consolidates the statements and errata of all versions. Where the original registers carried no statement text (v003–v005 give only paper references), the statement is abbreviated from the paper's abstract and marked "(abbr.)"; the paper is authoritative.

## Final status key
| Code | Meaning |
|---|---|
| **P** | proved (classical theorems used as black boxes); includes proofs that rest on an exhaustive exact computation stated in the theorem |
| **P(c)** | proved, written in condensed form (all inequalities stated; implied constants absolute but not computed) |
| **P\*** | derivation in which a stated step is not written out |
| **X** | exact computation (rational/integer arithmetic), reproducible by the version's script |
| **N** | floating-point or Monte-Carlo evidence only |
| **I** | input quoted from the monograph [M] or from the literature |
| **C** | conditional: proved only under a named open statement |
| **S→** | superseded or corrected by the item named; the old statement must not be cited |
| **O** | open (see list at the end) |

Dependencies are given in DEPENDENCY_MAP.md. "v" = first version stating the item.

---
## A. Curvature integrability and tails (v001, v002 / v002.1 / v002.2)
| ID | v | Statement | Final |
|---|---|---|---|
| T01 | 001 | Four labels, η<1: ∫\|K\|<sup>q</sup> dA finite iff q<q\*; endpoint diverges; η=1 (parallelogram) K bounded; independent of weights | P |
| T02 | 001 | Interior point: η=smallest barycentric coordinate, 1<q\*≤5/4; convex: q\* fills (1,∞]; ∫K² finite iff η>2/3; dual sector same q\* | P |
| T03 | 001 | Rational configurations give exactly the finite exponents ℚ∩(1,∞); realised by trapezoids hence by block alphabets ([M] Ch.14) | P, I |
| T04 | 001 | area{\|K\|>T} ~ C T<sup>−q\*</sup> (log T in kite type), C in closed form | P |
| T05 | 001 | ∫\|K\|<sup>q</sup> ~ q\*C/(q\*−q)<sup>1+e</sup> as q→q\*; truncated endpoint moment ~ log<sup>1+e</sup> | P |
| T06 | 002 | K−1/4 = −(1/4D²) Σ<sub>J</sub> (∏a<sup>J</sup>) p<sup>J</sup>, one term per four-point circuit | P |
| T07 | 002 | Integrability criterion for every configuration (circuit formula) | P |
| T08 | 002 | q\* = (2−η)/(2(1−η)), independent of weights | P |
| T09 | 002 | Log factor iff two minimal two-edges share a point and their far point; else C is a sum of Beta functions | P |
| C1 | 002 | q\* ≥ smallest q\* of the four-point subsets; points not among the four highest do not change q\*, C | P |
| T10 | 002 | K bounded iff every two-edge is parallel to the segment of its two points; affine-regular n-gons (n≥4) qualify | P |
| T11 | 002 | Five points: bounded iff affine-regular pentagon; never rational | P |
| T12 | 002 | ∫K dA = (π/2)(4−2h+Σk<sub>o</sub>), independent of weights | P |

## B. Bounded curvature and lattice polygons (v003, v004, v005)
| ID | v | Statement | Final |
|---|---|---|---|
| T13 | 003 | Strictly convex sector has bounded curvature iff all triangles of three consecutive vertices have equal area (abbr.) | P |
| T14 | 003 | Lattice n-gon with this property exists for every n≥3, n≠5 (abbr.) | P |
| T15 | 003 | Minimal lattice area (½ per vertex triangle) attainable iff n∉{5,7,11}; non-existence by exhaustive integer computation | P/X |
| T16–T18 | 003 | Classification of five-label bounded sectors (collinear: three rational families; general position: affine-regular pentagon only) and corollaries (abbr.) | P |
| T19–T22 | 004 | No three collinear: hull polygon with equal vertex triangles, other labels in the depth-three core; core nonempty iff h≥7; total curvature (4−h)π/2 (abbr.) | P |
| T23 | 004 | Minimal lattice area constant of a heptagon is Δ=120 (exhaustive exact computation) | P/X |
| T24 | 004 | Δ≤1200 realised by lattice heptagons iff 120\|Δ or 385\|Δ (remark; computation) | X |
| T25 | 005 | Heptagon recurrence: a<sub>i</sub> a<sub>i+1</sub>>1 (abbr.) | P |
| T26 | 005 | Heptagons up to affine maps ↔ (p,q), pq>1 (abbr.) | P |
| T27 | 005 | Rational vertices iff an explicit polynomial D(p,q) is a rational square (abbr.) | P |
| T28 | 005 | Attainable lattice constants up to 1785 are exactly the multiples of 120, 385, 1785 | X |
| T29 | 005 | q=8/5: elliptic curve of rank 2, torsion ℤ/7; P of infinite order | P; rank/conductor by PARI (X) |
| T30 | 005 | Infinitely many rational shapes; minimum lattice constants unbounded | P |
| v005.1 corrections | | 240-point check uses \|n<sub>i</sub>\|≤5; G1,G2 independent of infinite order, saturation ≤13 only; PARI SKIP not PASS; search 1201–1785 rerun | errata |

## C. Elliptic/K3 family, alphabets (v006)
| ID | v | Statement | Final |
|---|---|---|---|
| T31 | 006 | Elliptic family E<sub>q</sub> with ℤ/7 torsion; identity and group law | P (computer algebra V1,V2); Mazur [I] |
| T32 | 006 | Rank criterion / structure of E<sub>q</sub> | P/X |
| T33, T33a, T33b | 006 | Family statements; all 21 coefficients of the 120, 385, 1785 heptagons have positive rank; symbolic identity + 240 points | P, X |
| T34 | 006 | K3 surface, ρ=20 | P modulo standard elliptic-surface theory; X |
| T36a | 006 | Index = lcm of denominators of the e<sub>i</sub>∧e<sub>j</sub> (gcd formula); gives 5544, 6300, 6552, 20202 | P; completed by T96b |
| T36 | 006 | Nesting realisability ([M] Thm 14.6(iv)+v003) | P, I |
| T35 | 006 | Alphabets of index 120 (B=46), 385 (B=105), 1785 (B=168) | X |
| T37a, T37b | 006 | Least source / minimal generators | P/X, X |
| T38, T39 | 006 | Section-3 data; divisor searches | X, O (generator classification) |

## D. Block alphabets and probability models (v007, v007.1, v008, v008.1)
| ID | v | Statement | Final |
|---|---|---|---|
| T40 | 007 | B<sub>min</sub> is a finite exhaustive optimisation over all nonsingular integer embeddings (v007.1: attained only if the set is non-empty) | P |
| T41a | 007 | Equal consecutive dets: area ≥7Δ/4; in the triangle Δ≤2B²/7 | P |
| T41 | 007 | Minimum block length of a bounded-curvature convex heptagon: B<sub>min</sub>=46 | P/X |
| T42 | 007 | Exactly six alphabets at B=46 (coordinate permutations of one alphabet, class 120, unimodular) | X |
| T43 | 007 | B<sub>min</sub> by index: 120→46, 240→114, 385→105, 840→127, 1680→183, 1785→168, 5544→369, 6300→465, 6552→509, 20202→1161; minimisers \|det\|=1 | X |
| T44 | 007 | Least source over minimising alphabets (shape 840 has twelve) | X |
| T45 | 007 | A<sub>B</sub> exact sum; A<sub>46</sub>=6, A<sub>79</sub>=17970; cB<sup>6</sup>≤A<sub>B</sub>≤CB<sup>8</sup> | X, P |
| T45′ | 007 | Collective review's A<sub>B</sub>≤CB<sup>6</sup> log²B | P in v008 (T49) |
| T46, T47 | 007 | Model A (uniform sets) c B<sup>-8</sup>≤P≤CB<sup>-6</sup>; Model B (words) cB<sup>-4</sup>≤P≤CB<sup>-3</sup>; P<sub>A</sub>(46)=1.3259e-17 | P, X |
| T48 | 007 | Enrichment of Dirichlet–multinomial (α=½) over uniform sets at B=46: 7.49 (7.4871 vs distinct sets) | X/N (errata v007.1) |
| T49 | 008 | cB<sup>6</sup>≤A<sub>B</sub>≤C B<sup>6</sup> log²B; A<sub>B</sub><sup>(c)</sup>=vol(P<sub>c</sub>)B<sup>6</sup>+O(B<sup>5</sup>); degenerate pairs lie on a quadric | P |
| T50 | 008 | P<sub>A</sub>∈[cB<sup>-8</sup>,CB<sup>-8</sup>log²B], P<sub>words</sub>∈[cB<sup>-4</sup>,CB<sup>-4</sup>log²B]; crossover class 120 at B=232 | P; crossover N (errata v008.1) |
| T51 | 008 | Matched-profile control at B=46: 116,640 / 1,776 / 6 | X |
| T52 | 008 | Neutrality of exchangeable laws | P |
| T53 | 008 | Fixed Dirichlet α: bounds B<sup>-8</sup> (α≥1) and cB<sup>-8</sup>≤P≤CB<sup>-8α</sup>(log B)<sup>14−12α</sup>; Jeffreys ≤CB<sup>-4</sup>(log B)<sup>8</sup> | P; **S→** T69/T74/T75 |
| T54 | 008 | Torsion-orbit law: {X>0} arc of Haar length 2/7; each coset outside ⟨T⟩ has two points with X>0 (not "no other real torsion point") | P |
| T55 | 008 | No rational equal-area heptagon shape has a non-trivial affine symmetry (\|Aut\|=1) | P (803/803 classes X) |
| T56 | 008→011 | (i) rational recurrence e<sub>i−1</sub>+e<sub>i+1</sub>=a<sub>i</sub>e<sub>i</sub> ⇔ equal consecutive determinants; (ii) positive recurrence ⇒ convex for n≤8, fails n≥9; (iii) bounded curvature ⇒ positive recurrence for heptagons only | P (final wording: v011 errata) |
| T57 | 008 | Curvature-selectivity: first steps only; no blockwise-symmetric law is selective | partial; O |

## E. Counting, sieve, fixed-class laws (v009–v011)
| ID | v | Statement | Final |
|---|---|---|---|
| T58 | 009 | A<sub>B</sub><sup>(c)</sup> ≤2500B<sup>6</sup>/(H(p)H(q))² | **S→** T58′ (false count) |
| T58′ | 010 | A<sub>B</sub><sup>(c)</sup>≤256B<sup>6</sup>/((u+g)(v+h))² | P |
| T59 | 009 | Admissible ⇒ quartic Φ<sub>v,h</sub>(u,g) perfect square; disc; Hasse; sieve | P |
| T60, T60′ | 009–011 | A<sub>B</sub>~C<sub>A</sub>B<sup>6</sup>, C<sub>A</sub>=Σvol(P<sub>c</sub>)<∞; C<sub>A</sub> ≥ 1.88961777795e-7 (exact rational sum; v010 decimal …178 false) | P; X |
| T61 | 009 | P<sub>words</sub><sup>(c)</sup> ~ 7!·729/((2π)<sup>4</sup> det G<sub>c</sub>) B<sup>-4</sup>; P<sub>words</sub>~C<sub>W</sub>B<sup>-4</sup>; class 120: 5.128015e-4 | P, X |
| T62 | 009 | P<sub>α</sub>(B)≥cB<sup>-min(8,14α)</sup> (one alphabet in a corner) | P |
| T63, T64 | 009 | Endpoint distinguishability: counts at B=46; replication gives no curvature-selectivity (Fisher p≈0.10 descriptive only) | X; negative |
| T65 | 009 | Integral nine-block example, winding 2, non-convex position | X |
| T66 | 009 | Resolution-dependent arithmetic selection | O |
| T67, T67′ | 010 | Large sieve bounds N<sub>q</sub>(T) | **S→** T72 |
| T68 | 010 | A<sub>B</sub>=C<sub>A</sub>B<sup>6</sup>+O(B<sup>6−1/24</sup>log²B) | **S→** T73 |
| T69 | 010 | Fixed class 0<α<1: cB<sup>-min(8,14α)</sup>≤P≤C(log B)<sup>14</sup>B<sup>-min(8,14α)</sup>; rank lemma | **S→** T74 for exponents |
| T70 | 010–011 | B<sup>4</sup>P<sub>words</sub><sup>(c)</sup> approaches C<sub>W</sub>(c) from below, deficit ~κ<sub>c</sub> ln B/B (monotonicity not shown; c<sub>0</sub>=−β<sub>c</sub>) | P (statement of v011 errata) |
| T71 | 010,011,015 | Uniformity over classes of T69/T74 | partial: α>11/14 (T75); α<11/21 corner law (T97, v015.1); global Jeffreys law reduced to OP1 |
| T72 | 011 | N<sub>q</sub>(T)≪T log T; Σ(H(p)H(q))<sup>−s</sup><∞ for s>3/2 (no divergence claim) | P |
| T73 | 011 | A<sub>B</sub>=C<sub>A</sub>B<sup>6</sup>+O(B<sup>23/4</sup>log²B); P<sub>A</sub>=7!2<sup>7</sup>C<sub>A</sub>B<sup>-8</sup>(1+O(B<sup>-1/4</sup>log²B)) | P |
| T74 | 011 | Fixed class: P<sup>(c)</sup>≍B<sup>-14α</sup> (α<4/7), B<sup>-8</sup>log²B (4/7), B<sup>-8</sup> (>4/7); rank lemma 7r≥3m, m−r≤8 | P (≍ only; errata v011); refined by T94 |
| T75 | 011 | (a) uniform bound C<sub>α</sub>B<sup>-min(8,14α)</sup>, C<sub>α</sub> independent of c; (b) α>6/7 …; (c) global B<sup>-8</sup> for α>11/14, ≪B<sup>3−14α+ε</sup> for 4/7<α≤11/14 | P |
| T76A, T76B | 011 | Second-order term of P<sub>words</sub>: Bσ<sub>c</sub>=κ<sub>c</sub> ln B+β<sub>c</sub>+O(B<sup>-1/2</sup>); class 120: β=−3451.82, κ=639.984; Edgeworth step | P\*/N (errata v011: −ln B term, weighted envelope) |

## F. Four-block critical exponent q<sub>\*</sub>, extremal values (v012, v013)
| ID | v | Statement | Final |
|---|---|---|---|
| Lemma A | 012 | Non-full lattice triangle in T<sub>B</sub> has 2·area≤B(B−1) | P, X |
| T77 | 012 | min Q<sub>4</sub>(B)=1+1/(2(B(B−1)−1)), max Q<sub>4</sub>(B)=(B+1)/2 (B≥2); B=2: three configurations η=½, three parallelograms (v013 Corr. a) | P, X |
| T78 | 012 | cB<sup>4</sup>≤\|Q<sub>4</sub>(B)\| | P |
| T79 | 012 | max(√s,s/m)≤B<sub>min</sub>(Q)≤C max(s/m,√(s m/φ(m))); B<sub>min</sub>=s for m=1 | P |
| T80 | 012 | Exact algorithm for B<sub>min</sub>; B<sub>min</sub>(r,s)≤s (v013 Corr. b) | P, X |
| T81, T81b | 013 | q\* of block configurations converges weakly to q\* of four iid points; Gaussian relation direction uniform on S²; P(convex)=(6/π)arcsin(1/3) | P |
| T82a | 013 | Gaussian: P(q\*−1≤ε)=(8√6/π)ε+O(ε²); P(q\*≥Q)=3/(8πQ²)(1+O(1/Q)) | P |
| T82b | 013→014.1 | Q²G→3I(f) for bounded a.e.-continuous f; C<sub>∞</sub>=3∫f(x)f(x+u)f(x+v)f(x+u+v) | P (v014.1) |
| T82c | 013 | Uniform triangle: strong constant 7; C<sub>∞</sub>=11/105 | 7: P (v014.1); 11/105: P given J=11/90 (v014) |
| T83, T83b | 013, 014 | Γ<sub>\*</sub> bounds for planar labels; rank-2 labels with collinear triples: \|K−¼\|≤Cd<sup>-2</sup>, Γ<sub>\*</sub>≤2 | P (inputs I) |
| T84, T84b | 013, 014 | Four labels Γ<sub>\*</sub>=2; no three collinear: Γ<sub>\*</sub> independent of weights | P; X |
| T85 | 013 | 2/(2q\*−1)≤Γ<sub>\*</sub>≤2/q\*, equality cases (trapezoid, kite) | P |
| Lemma d | 013 | d<sub>bdry</sub>(p(θ))≍exp(−δ<sub>\*</sub>(θ)/2) | P (from [M] M101) |

## G. Reinforced Dirichlet law and the face technique (v014, v014.1, v014.2)
| ID | v | Statement | Final |
|---|---|---|---|
| Rev. a / J | 014 | Hexagon gauge: A0=22/9, J=A0/20=11/90; C<sub>∞</sub>(uniform)=(6/7)J=11/105 | P, X |
| Lemma R | 014 | η≤η<sub>0</sub> ⇒ some point within η<sub>0</sub>·dist of a line through two others | P |
| T86 | 014.1 | F<sub>α</sub>(ε)≍ε<sup>min(1,3α)</sup> (log at α=⅓), all α>0; unequal weights ε<sup>min(1,3 min α<sub>k</sub>)</sup> | P (v014.1; unequal-weight upper bound P in v014.2) |
| T87 | 014 | α=⅓: F/ε=κ ln(1/ε)+O(1), **κ=4.5495** (4.44 wrong) | lower bound with log P; κ N (**S→** v014.2) |
| T88 | 014 | **False as stated for α≤1/8** (v014.1); v014.2: G(Q)≍Q<sup>−1−2s</sup>, Q<sup>−2</sup>ln Q, Q<sup>−2</sup> for s<,=,>½, s=S+min α; s>½: Q²G→3I | P (v014.2) |
| N1–N3 | 014.1 | Face criterion; I<sub>a</sub><∞ iff Σa<sub>k</sub>+min a<sub>k</sub>>½; proper faces: **402 at 0, 24 at −¼, 12 at 1/8** (339/87 wrong); Fatou liminf | P, X (v014.2) |
| T89 | 014 | Tables c<sub>1</sub>(α), C<sub>∞</sub>(α) | N (values for α≤0.1 not asymptotic limits) |
| T90 | 014–014.2 | Dirichlet-multinomial degeneracy: P<sub>deg</sub>≍B<sup>−min(2,3α)</sup> with log for α≥2/3; row mechanism; P3~(6/π²)J3 B<sup>-2</sup>ln B (α<sub>min</sub>>2/3); P<sub>deg</sub>~4P3; second term for α<⅓ | P (v014.2); constants N; constant at 2/3 O |
| Flow | 014.2 | Strata classification e=v+m−2−c+Σ<sub>N</sub>α; only the 12 two-vertex strata can be critical | P, X |

## H. Global reinforcement, corner theory (v015, v015.1)
| ID | v | Statement | Final |
|---|---|---|---|
| T91 | 015 | Alphabets of class c are {AV+t}, \|Aut\|-to-one; transfer sum formula; minimal block length h(a<sub>1</sub>)+h(a<sub>3</sub>)+h(a<sub>5</sub>) | P (premises 803/803 X) |
| T92 | 015→015.1 | U<sub>c</sub>≤(Σφ<sup>7/3</sup>)³ (Hölder over 35 triples); U<sub>c</sub>,S<sub>c</sub><∞ iff α<4/7; n-gon threshold 1−3/n | **P** (v015.1) |
| T93 | 015 | Corner-region domination uniform in B and c | P |
| T94 | 015→015.1 | P<sup>(c)</sup><sub>α</sub>(B)~K<sub>α</sub>S<sub>c</sub>B<sup>−14α</sup>, α<4/7, K<sub>α</sub>=3·7!(Γ(3α)/Γ(α)³)<sup>7</sup> — proof by restricted Hölder; v015.1 replaces the Collective review's T74-chamber sketch | **P** (v015.1); rate O(B<sup>−(4−7α)/7</sup>) sketch only; heuristic B<sup>−(4−7α)</sup> N/O |
| T95 | 015→015.1 | Edge-normal rays, fixed class: T<sub>i</sub>(k)≍k<sup>5α−5</sup>, k<sup>−5/2</sup>log k, k<sup>7α−6</sup> for α<,=,>½ | **P** (fixed class); asymptotic constants N |
| T96a | 015 | Ear area D/2; area≥3D/2; width–area h(a)h(b)≥3D/2; D multiple of lcm den(a<sub>i</sub>) | P |
| T96b | 015.1 | **D = lcm den(a<sub>i</sub>)** (rewritten proof mod p; exhaustive check F<sub>p</sub>², p≤5; 803/803) | P |
| T96c | 015.1 | Min \|det\| over vertex triples is D, attained at consecutive vertices | P |
| T96d | 015.1 | Row lemmas: chord identity, den(a<sub>i</sub>)\|Δ<sub>i</sub>, sublevel arcs, flat edges, second largest ≥ max/2 | P |
| T97 (v015) | 015 | Global law under (H1),(H2) and uniform non-corner remainder | **S→** T97a, T97b (hypothesis insufficient) |
| T97a | 015.1 | Σ<sub>c</sub>S<sub>c</sub>(α)<∞ for α<11/21 (in particular α=½); Σ<sub>c</sub>U²<sub>c,R</sub>≪R<sup>−1/3+14(α−½)<sub>+</sub></sup>(log R)<sup>C</sup>; tail T<sup>−1/3</sup> | **P(c)** |
| T97b | 015.1 | For α<11/21: corner part → K<sub>α</sub>ΣS<sub>c</sub>; global law ⇔ P<sup>mix</sup>=o(B<sup>−14α</sup>) | **P** |
| T98 | 015.1 | liminf B<sup>14α</sup>P<sub>α</sub> ≥ K<sub>α</sub>Σ<sub>c</sub>S<sub>c</sub> (α<4/7), and →∞ if ΣS<sub>c</sub>=∞ | **P** |
| Const | 015 | P<sub>1/2</sub>(B)≈5.09e-5·B<sup>−7</sup>; class 120 share 93.9%; S<sub>120</sub>(½)=1.2199e-3 (1.2228e-3 larger truncation) | N; **C** on OP1; uncertified |
| Slope | 015 | v011's slope −7.30 at α=½ explained by B<sup>−1/2</sup> correction (c≈34) | N |
| Counterex. | 015 | Naive class decay S<sub>c</sub>~D<sup>7α−6</sup> false for α<½ | N/X |
| Obs. | 015 | S<sub>c</sub>~D<sup>−σ</sup>, σ=min(11/2−6α,6−7α) (fit on 280 classes); D≥1.79 min H<sub>i</sub>H<sub>i+1</sub> | N (subsidiary) |

## Withdrawn or superseded statements — do not cite
v005 "|n<sub>i</sub>|≤4" script (160 points); v007 "B≈thousands" crossover guess; v008 remark "no estimate for boundary vertices"; v008 T56 "⇔ for n≤8"; v009 T58 (2500 constant); v010 C<sub>A</sub> decimal …178; v010 T70 monotonicity wording; v011 T72 "iff"; v011 "T74 ~" (use ≍); v011 T76B expansion without −ln B; v012 T77 B=2 "all give 3/2"; v013 "no cancellation only for generic weights"; v013 "11/105 conditional"; v014 T87 κ=4.44, T88 for α≤1/8, T90 without log; v014.1 face counts 339/87; v015 "D=lcm iff cyclic quotient"; v015 T97 hypothesis.

## Open problems (final list)
| Label | Statement | Origin |
|---|---|---|
| OP1 | α<11/21: Σ<sub>c</sub> P<sup>mix</sup><sub>c</sub>(B)=o(B<sup>−14α</sup>) (⇔ global Jeffreys law with constant K<sub>1/2</sub>ΣS<sub>c</sub>); no uniform-in-class bound is summable | v015.1 |
| OP2 | Explicit constants in T97a and a certified value of ΣS<sub>c</sub>(½) | v015.1 |
| OP3 | Summability for 11/21≤α<4/7; global law for α≥4/7 between 4/7 and 11/14 and at 4/7 | v015.1, T75 |
| OP4 | Exact rate of the relative correction to the corner law | v015.1 |
| OP5 | (H1) D≫H(a<sub>i</sub>)H(a<sub>i+1</sub>); derivation of σ(α) | v015 |
| OP6 | Classification of attainable lattice constants beyond 1785; infinitely many minimal generators? | v005/v006 |
| OP7 | Curvature-selective correlated grammars (T57, T66); sharper sieve; C<sub>A</sub> beyond six classes | v008–v011 |
| OP8 | Uniform upper bound for G<sub>α</sub>(Q), α<1 beyond what v014.2 proves; closed form of κ at α=⅓; constant at α=⅔; second-order terms; large-α behaviour of C<sub>∞</sub> | v014–v014.2 |
| OP9 | Rate in T61/T76 beyond second order; true size of N<sub>q</sub>(T) | v010–v011 |
