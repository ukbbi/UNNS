"""MICS-I version 012.1: single source of the cross-version theorem register.  Status vocabulary:
PROVED | PROVED-CONDITIONAL | FINITE-EXACT (exact computation over a stated finite set) | NUMERICAL | CONJECTURE | SUPERSEDED | FACT (taken from the corpus, not proved here).
Origin codes INT / TRF / GEN / EXT record where a result comes from; they are not evidence levels.
Layers: G pure geometry; L1 single integer labels; L2 single rational labels; L3 composite integer words; L4 new rule (none used)."""
ROWS=[]
def R(ref,origin,layer,support,weights,obs,rank,status,stmt,deps="",supersedes=""):
    ROWS.append(dict(ref=ref,origin=origin,layer=layer,support=support,weights=weights,observable=obs,rank=rank,status=status,statement=stmt,depends=deps,supersedes=supersedes))
OP="operator"
# ------------------------------------------------------------------ v001.1
v="v001.1:"
R(v+"3.1","INT","L1","vertex","n/a","-","any","PROVED","A displacement point of an integer label is never a convex combination of the others.")
R(v+"3.2","INT","L1","vertex","n/a","-","any","PROVED","Integer labels give vertices only: no collinear triple, no interior point; every affine relation has at least two coefficients of each sign.",v+"3.1")
R(v+"4.3","GEN","G","all","all positive",OP,"any","PROVED","|R-1/4| <= C/lambda_{r-1} (component form 1/sqrt(lambda_i1 lambda_i2)).")
R(v+"5.1","GEN","G","all","all positive",OP,"any","PROVED","The integral of |R| is finite, so q* >= 1 (uses o-minimality).")
R(v+"6.1-6.3","GEN","G","all","all positive",OP,"any","PROVED","One relation: exact component formula; q* = min V/rho, G* = max 2 rho/delta, both attained on two-level profiles.")
R(v+"7.1-7.2","GEN","G","all","all positive",OP,">=3","PROVED","One relation on >=4 labels: G* = 2 max(1,S/tau); G* >= 2 with equality iff both sign classes have <= 3 members.")
R(v+"8.1-8.5","GEN","G","all","all positive",OP,">=3","PROVED","Circuit classification: four-label lemma; 1 < q* <= 3/2 (or 7/4 for a ~ (2^k,(-1)^2k)); q* = 3/2 for (1^k,(-1)^k); q* <= 1+3/(2(r+1)) with one positive entry; R = 1/4 or 1 < q* <= 7/4.")
R(v+"9.1-9.2","GEN","G","all","all positive",OP,"circuit","PROVED","Polar duality (R-1/4)(R*-1/4) = 1/16 and signature of R-1/4 for one relation.")
R(v+"10.1","GEN","G","all","all positive",OP,"any","PROVED","Curvature operator and threshold of a join (affinely independent placement).")
R(v+"10.3","GEN","G","all","all positive",OP,"pyramid","PROVED","Transfer law for the curvature tail of a pyramid; flat square base gives tail ~ pi^2 s^(-3/2)/12.")
# ------------------------------------------------------------------ v002.1
v="v002.1:"
R(v+"3.1","GEN","G","all","all positive",OP,"any","PROVED","Circuit expansion of R - (1/4) g^g as a sum over (r+2)-point subsets.")
R(v+"4.1-4.3","GEN","G","all","all positive",OP,"any","PROVED","Pyramid decomposition with positive coefficients; sectional curvature as a positive weighted sum with coefficients <= 1; reduction q* >= min over pyramids.")
R(v+"5.1-5.4","GEN","G","all","all positive",OP,"any","PROVED","Single-point bound norm <= C exp(Phi); uniform bound by the second largest level; Phi attained at a regular maximizing point.")
R(v+"5.5-5.6","GEN/INT","G, L1","vertex","all positive",OP,"2-3","PROVED","Inverse-square bound (rank three in convex position, rank two in general); every integer alphabet of rank 2 or 3 has norm <= C/d^2.")
R(v+"6.1","GEN","G","all","all positive",OP,"any","PROVED","Exact exponents by support functions and extreme rays; divergence at q*.")
R(v+"6.2","GEN","G","all","all positive",OP,"any","PROVED","q* > 1 for every configuration with positive weights.","v001.1:5.1")
R(v+"7.1-7.3","GEN","G","all","all positive/generic",OP,"any","PROVED","7.1: no cancellation of leading terms for at most two affine relations or for generic weights; 7.2: eight points (a planar four-point set times a segment) whose regularity and threshold depend on the weights; 7.3: R = 1/4 for a free join of collinear sets with all weights, and the converse (R = 1/4 only for free joins) for at most two affine relations or generic weights.")
R(v+"8.1-8.4","GEN","G","all","all positive",OP,"any","PROVED","Facet strata are regular; local thresholds of strata; codimension-two criterion and a sufficient condition for a regular codimension-two stratum.")
R(v+"9.1","GEN","G","all","product weights",OP,"any","PROVED","Product configurations with product weights.")
R(v+"C1-C3","INT","L1","vertex","unit",OP,"2-6","FINITE-EXACT","Face table of {1,2,3,4,5,8}; thresholds of four alphabets with 2-6 relations; all 638 rank-three alphabets over the primes 2,3,5.")
# ------------------------------------------------------------------ v003.1
v="v003.1:"
R(v+"3.1","GEN","G","all","all positive",OP,"any","PROVED","Normal form on the cones of a fan: volume density and curvature converge uniformly along every face.")
R(v+"3.2","GEN","G","all","all positive","operator, Ricci, scalar (each separately)","any","PROVED","Tail law Vol{F > T} = (C+o(1)) T^(-q) (log T)^(k-1) with explicit C > 0 for each unbounded observable separately; a bounded observable has no tail law.","v003.1:3.1")
R(v+"3.4-3.5","GEN","G","all","unit","operator","2","PROVED","Four planar points: Vol ~ (2/(81 sqrt3)) T^(-3/2) log T; constants pi^2/12, 1/9, 1/(81 sqrt3) with k = 1,2,3; transverse integral pi^2/8 (correction A).","v003.1:3.2","v003:3.5")
R(v+"3.5c","INT","L1","vertex","unit","operator","2-3","FINITE-EXACT","644 integer alphabets: k = 1 in 629, k = 2 in 15.")
R(v+"3.6","GEN/TRF","G","all","all positive","operator","pyramid","PROVED","Tail laws of pyramids from the base.","v003.1:3.2")
R(v+"4.1-4.3","GEN","G","all","all positive","operator","any","PROVED","Critical, supercritical and near-critical moments; weak limit law (Corollary 4.2) of the large-curvature set, which concentrates on the critical cones of minimal V/rho (no rate; correction C); distance laws at and above the critical exponent.","v003.1:3.2","v003:4.2")
R(v+"5.1-5.2","GEN","G","all","all positive","Ricci, scalar","any","PROVED","Ricci and scalar formulas; Ricci can blow up in a direction where the scalar curvature is bounded (exact rational check). Equality of q_S, q_Ric, q* and of multiplicities is open (correction D).")
R(v+"6.1-6.2","GEN/TRF","G, L1","all","all positive","operator","any","PROVED","q* >= 1 + 1/(2 Delta), Gamma* <= 2 Delta, Delta <= r^(r/2) H^r for integer points; corollary in terms of the largest label.","v002.1:6.2")
R(v+"6.3-6.4","GEN","G","all","all positive","operator","2, any","PROVED","Planar: Delta = 1 bounded, Delta >= 2 singular with q* >= 1 + 1/(2(Delta-1)) and equality for every integer Delta >= 3 (correction: scope narrowed); a family in every rank with 2 Delta (q*-1) -> 1.","v003.1:6.1")
R(v+"7.1-7.2","GEN","G","all","all positive","operator","any","PROVED","Smooth corners are regular; configurations with smooth corners at every vertex are bounded; the criterion is weaker than toric smoothness (example {(0,0),(2,0),(0,2),(3,3)}).")
# ------------------------------------------------------------------ v004.1
v="v004.1:"
R(v+"2.1","INT","L1","vertex","n/a","-","any","PROVED","w is some w_n iff its positive coordinates are even and B(w) = A(w)+1 (A = prod over w_p<0 of p^(-w_p), B = prod over w_p>0 of p^(w_p/2)); then n = A(w). Checked on 1502 labels.")
R(v+"2.2","INT","L1","vertex","n/a","-","any","FINITE-EXACT","Labels over the first primes: 1, 4, 10, 23, 40, 68, 108, 167; 1502 for primes <= 47 within the 10^13 smooth-pair bound.",v+"2.1")
R(v+"2.3","INT","L1","vertex","n/a","-","any","PROVED","A label with a prime outside P(A) raises the rank by one.")
R(v+"2.4","INT","L1","vertex","n/a","-","any","PROVED","Relations prod r_{n_i}^{a_i} = 1, sum a_i = 0; incidence obstruction.")
R(v+"3.1-3.2","GEN","G","all","all positive","operator","2","PROVED","Four planar points with no collinear triple: closed form for q*; bounded iff parallelogram; sign types; q* <= 5/4 for type (3,1). Four points with a collinear triple are outside this criterion (R = 1/4, constant curvature, v002.1:7.3).")
R(v+"3.4","TRF","L1","vertex","all positive","operator","2","PROVED","Four-label alphabet of rank two is bounded iff r_x r_y = r_z r_w.",v+"3.1")
R(v+"3.5","INT","L1","vertex","unit","operator","2","FINITE-EXACT","Five integer parallelograms with labels <= 15000 (all bounded).","","v004:3.5")
R(v+"4.1","INT","L1","vertex","unit","operator","2","FINITE-EXACT","Rank two over primes <= 29: 41 maximal dependent planes, exact thresholds and k.","","v004:4.1")
R(v+"5.1-5.2","TRF","L1","vertex","unit","operator","any >=3","PROVED","Alphabets of every rank >= 3 with q* = 3/2 and k = 1,2,3 (pyramid law); k = r in a pyramid iff q_b = r/2 and k_b = r-1.","v003.1:3.6")
R(v+"5.3","INT","L1","vertex","unit","operator","3","FINITE-EXACT","Rank three over primes <= 13: 1843 alphabets; k = 1,2,3 in 1153, 638, 52.")
R(v+"6.1","TRF","L1","vertex","all positive","operator","any","PROVED","q* >= 1 + 1/(2 Delta), Delta <= r^(r/2) (3 log2(N+1))^r (intrinsic height bound).","v003.1:6.1")
R(v+"7.1","EXT","L2","vertex","n/a","-","any","PROVED","Inverse criterion for rational labels r_{a/b} = (a+b)^2/(ab).",v+"2.1")
R(v+"7.2","EXT","L2","vertex","unit","operator","2","FINITE-EXACT","Rational parallelograms: 21, 235, 3898, 14850 for a,b <= 10, 20, 40, 60.")
# ------------------------------------------------------------------ v005
v="v005:"
R(v+"5.1-5.2","EXT/TRF","L2","vertex","all positive (unit metric splits)","operator","any >=2","PROVED","Rational triangular prism (rank three) and 2r-label rational simplex prism in every rank: bounded for all fixed positive weights; executable witnesses r = 2..6.")
R(v+"5.3","GEN/TRF","G","all","all positive","operator","4","PROVED","Six distinct rank-four points cannot have k = 4.")
R(v+"5.4","INT/TRF","L1","vertex","all positive","operator","3","PROVED","Integer rank-three (q,k) = (2,3) requires an independent four-label square-product basis (necessary, not sufficient).")
R(v+"C5.1-C5.5","INT/TRF","L1","vertex","unit","operator","3-4","FINITE-EXACT","671 stored subalphabets excluded for (2,3); seven non-pyramidal new-prime flats excluded; 12 eight-label rank-four alphabets excluded for k = 4; 345 labels with no repeated ratio on three pairs; 300 six-label rank-four pairs recheck.")
# ------------------------------------------------------------------ v006
v="v006:"
R(v+"6.1-6.3","INT/TRF","L1","vertex","all positive (6.3), fixed (6.2)","operator","any","PROVED","Necessary conditions for k = r: gcd divisibility of the volume vector; raw exponent proportionality; same-sign support term with strict upper bound excludes k = r at all fixed positive weights.")
R(v+"6.4-6.5","INT","L1","vertex","n/a","-","any","PROVED","Fixed rational ratio a/b > 1: finite integer orbit, x < a, square-root-time enumeration; exact fixed-ratio integer prism rank capacity; no fixed-ratio all-rank ladder.")
R(v+"6.6","GEN/TRF","G","vertex","all positive","operator","any","PROVED","Face tangential curvature convergence; global bounded curvature is inherited by every exposed face.")
R(v+"6.7-6.9","INT/TRF","L1","vertex","all positive (6.7-6.8), simplicity assumed (6.9)","operator",">=3","PROVED","In the stated height range (15000): no regular rank-three alphabet contains a parallelogram; no quadrilateral two-face of a bounded integer alphabet of rank >= 3; no pentagonal two-face at any height; regular simple dependent configurations need m >= r+9.","v006:6.6")
R(v+"C6.1-C6.6","INT/TRF","L1","vertex","unit / all fixed positive","operator","3-4","FINITE-EXACT","64 rank-four extensions without k = 4; exactly five integer parallelograms <= 15000 (112507500 products); fixed-ratio pair counts; 1502 smooth labels, no triple group; unique rank-three extension of a parallelogram is singular; 671 rank-three subalphabets singular at unit weights.")
# ------------------------------------------------------------------ v007.1
v="v007.1:"
R(v+"7.1-7.3","INT","L1","vertex","n/a","-","any","PROVED","Parametrization of fixed-ratio integer orbits; squarefree numerator gives an empty orbit, orbit size < b/(alpha u) < u; every orbit pair has 1 <= x < y < a (checked on 338,824 pairs).")
R(v+"7.4-7.7","INT","L1","vertex","n/a","-","any","PROVED","Disjoint orbit pairs in convex position modulo translation; an orbit of size >= 3 is an integer triangular prism; equal-ratio pairs are disjoint and give parallelograms (qualified).")
R(v+"7.8-7.10","INT","L1","vertex","unit","-","2","FINITE-EXACT","Numerators <= 2e7: 35,038,790 non-empty orbits, 26 of size two, none larger; eight integer parallelograms with labels <= 30000.")
R(v+"C7.9","INT","L1","vertex","n/a","-","any","CONJECTURE","Every fixed-ratio orbit has at most two elements.")
R(v+"C7.11","INT","L1","vertex","n/a","-","2","CONJECTURE","There are infinitely many integer parallelograms.")
R(v+"7.12-7.13","INT/TRF","L1","vertex","unit","operator","3","FINITE-EXACT","Rank-three extension of the eight parallelograms to 30000; the exceptional flat {3,7,32,98,162,1792} has (q,k) = (5/4,1) at unit weights; face consequence.")
R(v+"7.14","GEN","G","vertex","all positive","operator","2","PROVED","Planar normal form of convex hexagons with equal consecutive vertex triangles: H_t, t > 0, H_t ~ H_{1/t}.")
R(v+"7.15","TRF/GEN","G","vertex","all positive","operator","any >=2","PROVED","W_{r,s} bounded for all r >= 2, s > 1 and all positive weights.","", "v007:7.11")
R(v+"7.16","GEN","G","vertex","all positive","operator","3","PROVED","Twelve-vertex dependent regular simple rank-three configurations have four triangles and four hexagons.")
R(v+"C7.17","INT","G","vertex","all positive","operator","3","CONJECTURE","Bounded in rank three implies simple (vertex-supported).")
R(v+"7.18","INT","L1","vertex","all positive","operator","2","PROVED","Integer centrally symmetric hexagons need two parallelograms sharing two labels (none <= 30000); integer H_t needs three four-label relations.")
R(v+"T8.3","INT","G","vertex","unit","operator","3","FINITE-EXACT","Census in {0,1,2}^3, 4-6 vertices, exact affine classes; bounded: tetrahedron, triangular prism; seven vertices not completed.")
# ------------------------------------------------------------------ v008.1
v="v008.1:"
R(v+"8.1-8.3","INT","L1","vertex","n/a","-","any","PROVED","r_y/r_x is an l-th power iff w_x = w_y mod l iff l divides the content of w_y - w_x; l = 2 and l = 3 characterizations; for r_y/r_x = (m/n)^c: y < m^c and n^(2c) > alpha m^c.")
R(v+"8.4-8.7","INT/TRF","L1","vertex","all positive","operator","2","PROVED","Integral normal form of an asymmetric bounded integer hexagon; parity classes; odd content; centrally symmetric case.")
R(v+"8.8","INT","L1","vertex","n/a","-","any","FINITE-EXACT","Odd-power ratios with labels <= 4e8: 134 with l = 3, one with l = 5, none with l >= 7.")
R(v+"8.9","INT","L1","vertex","n/a","-","any","NUMERICAL","Cube pairs grow roughly like N^(1/6) (empirical).")
R(v+"8.10-8.11","INT","L1","vertex","n/a","-","any","PROVED","l = 3 pairs are pairs of integral points on cubic twists with equal twist (Siegel for fixed c, no finiteness claim); partner reduction to a fixed-ratio orbit.")
R(v+"8.12","INT","L1","vertex","all positive","operator","2","FINITE-EXACT","No bounded integer hexagon of any shape with all six labels <= 3e5; no asymmetric one with an odd-content segment with both labels <= 4e8.","", "v008:8.12")
R(v+"8.13-8.13a","EXT","L2","vertex","all positive","operator","2","FINITE-EXACT","Rational labels: no asymmetric or symmetric bounded hexagon with m <= 160 (7806 labels); 25,443 four-label relations with m <= 70.","", "v008:8.13")
R(v+"C8.14","EXT","L2","vertex","all positive","operator","2","CONJECTURE","No bounded hexagon with rational labels.")
R(v+"8.15","GEN","G","vertex","all positive","operator","3","PROVED","Simple 3-polytope with face sizes 3 or >= 7, not a tetrahedron: triangles pairwise disjoint, V even, V >= 20; V = 20 forces six triangles and six heptagons.")
R(v+"8.16","GEN/INT","L1","vertex","all positive","operator",">=3","PROVED-CONDITIONAL","Bounded integer alphabets with labels <= 30000, simple hull, more than r+1 vertices: at least r+17 vertices (conditional on the quadrilateral census, pentagon irrationality and the hexagon exclusions).","v008.1:8.12, v006:6.8")
R(v+"8.17-8.20","INT","L1","vertex","n/a","-","2","PROVED / FINITE-EXACT","Segment matching; every asymmetric bounded integer hexagon has at least three labels above 4e8 (finite exhaustive); two triples of odd-power pairs, neither extends; orbit of a/b from divisors.")
R(v+"8.21-8.22","GEN","G","vertex","all positive","operator","3","PROVED","A simple polytope with face vector 3^6 7^6 exists (truncated cube, 20 vertices); truncated parallelepipeds of that type have no heptagonal face with equal consecutive vertex triangles.")
# ------------------------------------------------------------------ v009.1
v="v009.1:"
R(v+"9.1","GEN/TRF","G","vertex","all positive","operator",">=2","PROVED","Simple polytope: bounded for some weights <=> for all weights <=> (T) equal consecutive triangle areas in all two-faces <=> (X) common exit height per facet <=> (C) corner coordinates in {0} u [1,inf).")
R(v+"9.2-9.4","GEN","G","vertex","all positive","operator",">=2","PROVED","Weight independence; faces of bounded simple polytopes are bounded simple; for r >= 3 bounded iff all facets bounded; constant corner determinant; the smooth-corner criterion holds only at simple vertices.",v+"9.1")
R(v+"C9.5","-","G","vertex","all positive","operator","3","CONJECTURE","Rank three: bounded implies simple (open).")
R(v+"9.6","GEN","G","vertex","all positive","operator",">=2","PROVED","P x Q bounded iff P and Q bounded; prisms over bounded simple polytopes are bounded.")
R(v+"9.7-9.8","GEN","G","vertex","all positive","operator",">=2","PROVED","Equal-cut truncated simplex (cut lambda < 1/2) is bounded in every rank, planar H_t with t = (1-2 lambda)/lambda; independent cuts at the vertices of a simplex give bounded iff all cuts are equal.")
R(v+"9.9","GEN","G","vertex","all positive","operator",">=3","PROVED","Facet stabilizers vertex-transitive implies (X) implies bounded.")
R(v+"9.10-9.11","GEN","G","vertex","unit / random","operator","3","FINITE-EXACT","Pyramids over square, H_1, H_2: q* = 3/2; bipyramid 7/6; octahedron 3/2; 60 random weighted pyramids singular; each of the 535 non-simple grid classes has a positive ray topped by one non-simple vertex.")
R(v+"9.12-9.13","GEN/TRF","G","all","all positive","operator",">=3","PROVED","Pyramid over a base of rank d is the warped product dpsi^2 + sin^2(psi/2) g_B with F = F_B/sigma; bounded iff F_B = 0; tail law q* = min(q_B, r/2). Scope corrected in v010 (F_B not identically 0) and v011 (resonance constant C_B/k_B).")
R(v+"9.14","GEN/TRF","G","all","all positive","operator","3","PROVED","Rank three, unique top vertex with polygonal first layer (>= 4 coplanar vertices): rho = delta, V = 3 delta/2, q* <= 3/2. Superseded in generality by v011:11.3.","", "")
R(v+"9.15","GEN/EXT","G","vertex","all positive","operator","3","PROVED","Rational rank-three bounded simple polytopes: faces are triangles, parallelograms or >= 6-gons; with no face > 4 it is a simplex, prism or parallelepiped.")
R(v+"9.16","GEN/TRF","G","vertex","all positive","operator","3","PROVED","No simple polytope of type (3^6,7^6) has a regular realization over R.")
R(v+"9.17","GEN","G","vertex","unit","operator","3","SUPERSEDED","Numerical search for a regular realization of (3^6,7^6): none; superseded by 9.16.","", "v009:9.13")
R(v+"9.18","INT/TRF","L1","vertex","all positive","operator",">=3","PROVED-CONDITIONAL","Integer labels <= 30000, rank three, bounded simple, not a tetrahedron: V >= 22 (even); rank r: m >= r+19.","v008.1:8.16, v009.1:9.16","v008.1:8.16")
# ------------------------------------------------------------------ v010
v="v010:"
R(v+"10.1-10.2","INT","L3","n/a","n/a","-","any","PROVED","Steps N -> N (n+1)^2/n, admissible iff n | N; valuations transport by the exponent vector w_n.")
R(v+"10.3","INT","L3","n/a","n/a","-","any","PROVED","Block grammars, letters, endpoints, composite letters; the affinely independent composition model.")
R(v+"10.4","INT/GEN","L3","all","corresponding","-","any","PROVED","Multiplicity lemma: the endpoint set is affinely isomorphic to the set of letter counts. Weight scope corrected in v011:11.1.","v010:10.3")
R(v+"10.5","GEN/INT","L3","vertex","all positive","operator",">=2","PROVED","Simplex (B=1), prism (2), hypercube (r), equal-cut truncated simplex (a+b), product of k simplices (k) are generated in every rank; bounded for all weights.","v010:10.4, v009.1:9.6, v009.1:9.7-9.8")
R(v+"10.6","GEN","L3","all","natural","operator","3","PROVED","Same labels 1,3,5,7 and block length two: triangular prism (bounded) versus square pyramid (q* = 3/2, k = 1).")
R(v+"10.7-10.8","GEN/TRF","G, L3","all","all positive","operator",">=3","PROVED","Cone over a base: a pyramid over a simplex is a simplex; q* = r/2 for a bounded base with F_B not identically 0; resonance constant C_B/k_B; cone over the rank r-1 prism has block length 2, r+1 letters, q* = r/2. Corrects 9.13(ii).","v009.1:9.12-9.13")
R(v+"10.9","GEN/EXT","G","all","all positive","operator",">=3","PROVED","First layer in every rank: V = r delta/2; rho = delta for pyramids and verified exactly in ranks 3-5. Completed by v011:11.3.")
R(v+"10.10-10.11","INT","L3","n/a","n/a","-","any","PROVED","Exact minimum starting state for m blocks: v_p(N_min(m)) = max(0, A_p + (m-1) max(0,-mu_p)); constant iff every word has an integer multiplier.")
R(v+"10.12-10.13","GEN/INT","L3","vertex","n/a","-",">=2","PROVED","Block length B(P) = min of max_P sum f_i over integer-valued nonnegative affine functions independent modulo constants; B(product of k simplices) = k.")
R(v+"10.14","EXT","L3","vertex","n/a","-","2","FINITE-EXACT","B(H_{p/q}) = p+2q for q <= p <= 7 (exhaustive); completed by v011:11.2.")
# ------------------------------------------------------------------ v011
v="v011:"
R(v+"11.1","INT/GEN","G, L3","all","corresponding / natural / factorized","-","any","PROVED","Multiplicity lemma, scoped: geometry transfers for corresponding endpoint weights; natural weights depend on the grammar, not on the count set.","v010:10.4","v010:10.4 (scope)")
R(v+"11.2","GEN/INT","L3","vertex","n/a","-","any","PROVED","Minimum block length of the equal-cut truncated simplex: min(a+b, 2b-a) in rank 2, a+b in rank >= 3; hexagon H_{p/q}: min(p+2q, 2p+q).","v010:10.12","v010:10.14")
R(v+"11.3-11.4","GEN","G","all","all positive","operator",">=3","PROVED","First layer with nonzero base excess: uniform expansion, F >= c e^{delta t}, q* <= r/2; rank three: convex polygonal layer with >= 4 vertices gives q* <= 3/2. Tensor normalization stated in v012.1:@thm:layernorm.","v009.1:9.12","v009.1:9.14, v010:10.9")
R(v+"11.5","INT/TRF","L3","all","natural","operator","any","PROVED","Source-one transfer by a fixed legal prefix (credit: forward divisibility and prime-block lemma of the monograph); matched prism/pyramid over labels 1,2,4,6.","v010:10.10")
R(v+"11.6","GEN/INT","G, L3","all","natural convolution","operator","any","PROVED","Repetition: g_m = m g, T_m = m T, R_m = R/m; regularity, q*, k preserved; C_m = m^{r/2-q*} C. Does not apply to the unweighted deduplicated support.")
R(v+"11.7-11.8","GEN","G, L3","all","factorized","operator","any","PROVED","Direct products: Riemannian product, F = max(F_1,F_2,1/4), tail law, q* = min; rank lifting by appending a choice of 1 or fresh letters preserves regularity and q*.","v011:11.6")
R(v+"11.9-11.10","GEN/INT","G, L3","all","all positive factorized","operator","2","PROVED","Three segments with directions e_1, e_2, a e_1 + b e_2: regular iff (a,b) in {(1,1),(1,2),(2,1)}; otherwise q* = min(Q(a,b),Q(b,a)), k = 1; integer production over labels 1,3,5, block length a+b+2. Weight-invariance argument corrected in v012.1:@thm:three.","v011:11.7")
R(v+"11.11","EXT","G","all vs vertex","natural vs unit","operator","2","PROVED","Support/weight dichotomy: three-segment (1,2): full natural support regular, its six hull vertices with unit weights q* = 2.","v011:11.10, v009.1:9.1")
R(v+"11.12","GEN","G","all","factorized","operator",">=2","PROVED","Basis plus a dependent direction with two nonzero entries: three-segment family times segments (all ranks).","v011:11.7, v011:11.10")
R(v+"11.13","EXT","G","all","natural unit","operator","3","FINITE-EXACT","Six rank-three directions singular (exact evaluator); comparison with rank two withdrawn in v012.1:@obs:withdrawn.")
R(v+"11.14","EXT","G","all","all positive factorized","operator",">=3","SUPERSEDED","Conjecture: three or more nonzero entries are singular. Resolved by v012.1:@thm:class.","", "")
R(v+"11.S","EXT","G","all","unit","operator","2","FINITE-EXACT","Convolution with the unit square: A1 (q* = 3/2) becomes regular; A2 (q* = 2) becomes 5/4.")
# ------------------------------------------------------------------ v012.1 (this record); refs are completed from the labels of the LaTeX source
# v012:@@label is the number of that label in version 012 (static, data/v012_label_numbers.json); v012.1:@label is the number in this record.
v="v012.1:@"
R(v+"prop:inv","INT","L1, L2","vertex","n/a","-","any","PROVED","Inverse criterion: w = w_n for an integer n iff its positive coordinates are even and B(w) = A(w)+1; then n = A(w); for rational labels r_{a/b} = (a+b)^2/(ab) the exponent vector is 2 fac(a+b) - fac(a) - fac(b).","v004.1:2.1, v004.1:7.1")
R(v+"lem:mult","INT/GEN","L3","all","corresponding / natural","-","any","PROVED","Multiplicity lemma, scoped: the endpoint set is affinely isomorphic to the set of letter counts; same count set gives corresponding configurations; natural weights depend on the grammar, not only on the count set.","v010:10.4, v011:11.1")
R(v+"prop:finvol","GEN","G","all","any positive","-","any","PROVED","Finite intrinsic volume: for a weighted configuration affinely spanning R^r, Vol(R^r, g) is finite (Cauchy-Binet expansion of det g as a sum of positive terms, each integrable).")
R(v+"thm:layernorm","GEN","G","all","all positive",OP,">=3","PROVED","First layer with relative weights a_i, gamma = 1 without a deeper layer, eta in a compact subset of u^perp: R_cov = eps R0 + O(eps^(1+gamma)); orthonormal coefficient L = R0 with A^(-1/2) in four slots, R_orth = eps^(-1) L + O(eps^(-1+gamma)); V = r delta/2; nonzero base excess gives q* <= r/2. A pyramid over a singular base has min(q_B, r/2); q* = r/2 is for a bounded base of nonzero excess.","v011:11.3","v011:11.3 (proof step, correction B)")
R(v+"thm:tail","GEN","G","all","all positive","operator, Ricci, scalar (each separately)","any","PROVED","Tail law per observable for unbounded observables: Vol{F > T} = (C+o(1)) T^(-q) (log T)^(k-1), C > 0; concentration on critical cones of minimal V/rho; weak limit v003.1:4.2; q* > 1 by v002.1:6.2.","v003.1:3.2, v003.1:4.1-4.3, v002.1:6.2")
R(v+"thm:simple","GEN/TRF","G","vertex","all positive",OP,">=2","PROVED","Simple polytope: regular for some weights iff for all weights iff (T) equal consecutive triangle areas in two-faces iff (X) common exit height per facet iff (C) corner coordinates in {0} u [1,inf); faces of a regular simple polytope are regular simple; for r >= 3 regular iff all facets regular.","v009.1:9.1, v009.1:9.2-9.4")
R(v+"def:Q","GEN/INT","G","all","all positive factorized","-","2","DEFINITION","Threshold function: Q(a,b) = infinity if a = 1 or a = b+1; (1+b/(a-1))/2 if 1 < a < b+1; (1+a/(b+1))/2 if a > b+1; q(a,b) = min(Q(a,b), Q(b,a)). The infinite branches are kept.","","v011:11.10 (correction A)")
R(v+"thm:three","GEN/INT","G, L3","all","all positive factorized","operator","2","PROVED","Three segments e_1, e_2, a e_1 + b e_2: regular iff (a,b) in {(1,1),(1,2),(2,1)}, else q* = q(a,b), k = 1. Level slopes |l_j(u)|: positive levels give sign convergence with additive corrections, zero levels give no growth; logit shifts by constants leave levels, signs and cancellation orders unchanged, so the statement holds for every positive factorized weight vector; integer production over labels 1,3,5 with block length a+b+2.","v012.1:@def:Q, v011:11.10","v011:11.9-11.10")
R(v+"thm:gauss","GEN","G","all","all positive factorized","operator",">=2","PROVED","Hypersurface identity: Z = (1+c0 e^(d.x)) prod (1+c_i e^(x_i)) embeds isometrically in R^(r+1); explicit second fundamental form and sectional curvature K_ij of every coordinate plane.")
R(v+"prop:principal","GEN","G","all","all positive factorized","operator",">=2","PROVED","The curvature operator of the family is the second exterior power of the shape operator of the hypersurface; F = max over a<b of |lambda_a lambda_b - 1/4|.","v012.1:@thm:gauss")
R(v+"thm:real","GEN","G","all","all positive factorized","operator",">=3","PROVED","d in R^r with at least three nonzero entries (real entries allowed): curvature unbounded for every fixed positive factorized weight vector; the proof uses 0 < eps < min(1, d_k - D).","v012.1:@thm:gauss","v011:11.14 (resolved)")
R(v+"thm:int","GEN/INT","G, L3","all","all positive factorized","operator",">=3","PROVED","Integer d with a triple of nonzero entries: 1 < q* <= 1 + |z-D|/(2 d_k) <= 3/2 (upper bound, from three-coordinate tubes with xi in the compact transverse set u^perp, |xi| <= 1; lower bound from v002.1:6.2); sharpness is not claimed.","v012.1:@thm:gauss, v002.1:6.2")
R(v+"prop:pair","GEN","G","all","all positive factorized","operator",">=3","PROVED","Pair tubes: q*(d) <= q(|d_i|,|d_k|) for every pair of nonzero entries with q finite (upper bound only).","v012.1:@thm:gauss, v012.1:@thm:three")
R(v+"obs:exact","EXT","G","all","natural unit","operator","3","FINITE-EXACT","Exact q* (frozen evaluator, unit weights) of 16 rank-three directions: in all 16 the value equals min(triple bound, pair bound); this is not general (see the counterexamples).","v012.1:@thm:int, v012.1:@prop:pair")
R(v+"lem:chart","GEN","G","all","all positive factorized","operator",">=2","PROVED","Deleted-logit chart: isometric immersion into R^n with H = sum a_l phi^(-1)(z_l); frame E_i with Gram I + v v^T uniformly conditioned when the deleted index has maximal level; Gauss entries R(ij,ij) = a_i a_j [s_i s_j + (s_m/a_m)(a_j s_i + a_i s_j)]/(4 G h_i h_j), R(ij,ik) = (s_m/a_m) a_i s_i a_j a_k/(4 G h_i sqrt(h_j h_k)), R(ij,kl) = 0 for four distinct indices; exact rational check of 16206 components.","v012.1:@thm:gauss")
R(v+"thm:chart","GEN/INT","G, L3","all","all positive factorized","operator",">=2","PROVED","Exact threshold of the dependent-direction family: q*(d) = min V/rho over the vertices of the level polytopes P(sigma,m) with rho > 0, infinity if none; independent of the positive factorized weights; rational for integer d. Operator norm only; multiplicity and Ricci/scalar not claimed.","v012.1:@lem:chart, v002.1:6.1, v002.1:6.2")
R(v+"obs:counter","EXT","G","all","all positive factorized","operator","3-4","PROVED / FINITE-EXACT","Conjecture of v012 is false: d = (2,3,6) has q* = 11/10 < beta = 7/6 (witness ray (1,1,-5/6); frozen evaluator confirms 11/10); d = (4,7,10,20) has q* = 41/40 < beta = 21/20 (proved from the lower bound and a witness); nine fresh frozen-evaluator runs agree with the formula; in eight of them (all but (1,2,5)) beta is strictly larger.","v012.1:@thm:chart, v012.1:@thm:lower","v012:12.14")
R(v+"thm:lower","GEN/INT","G, L3","all","all positive factorized","operator",">=3","PROVED","For integer d with a singular family, q* >= 1 + 1/(2A), A = max(1,|d_i|); vertex case analysis.","v012.1:@thm:chart")
R(v+"thm:near","GEN/INT","G, L3","all","all positive factorized","operator",">=3","PROVED","d = (1,1,M,0,...,0): q* = 1 + 1/(2M) exactly for every M >= 1 and rank r >= 3; unpadded block length r+M+2. The scale is the coefficient size A, not a determinant or single-label height.","v012.1:@thm:int, v012.1:@thm:lower, v012.1:@prop:prod","v012:12.18 (upper bound only)")
R(v+"cor:equal","GEN/INT","G, L3","all","all positive factorized","operator",">=3","PROVED","If a maximal entry A and two other nonzero entries differ in absolute value by 0 or 2, then q* = 1 + 1/(2A).","v012.1:@thm:int, v012.1:@thm:lower")
R(v+"obs:equal","EXT","G","all","all positive factorized","operator","3-4","FINITE-EXACT","Converse of the equality condition holds for all 560 sorted triples with entries <= 14 and fails in rank four (21 of 495 quadruples with entries <= 9).","v012.1:@cor:equal")
R(v+"thm:class","GEN/INT","G, L3","all","all positive factorized","operator","any >=2","PROVED","All-rank classification of the basis-plus-one-direction family with integer d by the number nu of nonzero entries: nu <= 1 regular; nu = 2 regular iff (1,1) or (1,2), else q(a,b); nu >= 3 singular with 1 + 1/(2A) <= q* <= 3/2 and q* given by the exact threshold. Scope: this family, all positive factorized weights, operator norm.","v012.1:@thm:chart, v012.1:@thm:lower, v011:11.12")
R(v+"obs:withdrawn","EXT","G","all","natural unit","operator","3","SUPERSEDED","Observation 11.13 claim that no rank-three threshold coincides with a rank-two pair threshold is withdrawn: (1,2,2) and the pair (2,2) both give 3/2; coincidence is not a reduction.","","v011:11.13 (correction D)")
R(v+"prop:prod","INT","L3","all","natural","operator",">=3","PROVED","Integer production: block length r + sum|d_i|; 2^(r+1) distinct words for d != 0, 2^r distinct words for d = 0 (as a multiset 2^(r+1)); regular (1,2,0) and singular (1,1,1) share letters, block length 6 and N_min = 12.","v012.1:@thm:class, v010:10.4, v010:10.10")
R(v+"thm:witness","INT","L3","vertex","natural","operator","3","PROVED / FINITE-EXACT","Same eight-point count support, same letters 1,2,3,4, same length 12, same N_min(1) = 1; unit weights (8 words) regular (proved), weights 3,7,11,2,13,5,17,19 (77 words) q* = 2 (frozen evaluator). Reversing the words gives N_min = 192.","v012.1:@lem:mult, v011:11.7, v002.1:7.1-7.3")
R(v+"prop:determ","INT/GEN","L3","all","natural","operator","any","PROVED","The weighted count multiset determines the geometry; hull, support, letters, block length and the unweighted count set do not; B_min is a geometric obstruction and the source formula is a lower bound for a specified grammar and number of blocks; no shape-only lower bound on N_min beyond 1.","v012.1:@lem:mult, v012.1:@thm:witness")
# ---- historical v012 row (static number) for the withdrawn conjecture
R("v012:@@conj:exact","EXT","G","all","natural unit","operator",">=3","SUPERSEDED","Version 012 conjecture q*(d) = min(triple bound, pair bound) for integer d with at least three nonzero entries: false (d = (2,3,6) gives 11/10 < 7/6); replaced by the exact threshold.","v012.1:@obs:counter","")
# Concordance of the version 012 labels with this record: label -> (relation, note)
LABELREL={
 'prop:inv':('restated','unchanged'),'lem:mult':('restated','unchanged'),'thm:layernorm':('corrected','item 5: a_i, gamma = 1, compact transverse uniformity'),
 'thm:tail':('corrected','item 1: unbounded observable, minimal V/rho'),'thm:simple':('restated','unchanged'),'def:Q':('restated','infinite branches kept'),
 'thm:three':('corrected','item 3: level slopes, weights'),'thm:gauss':('restated','unchanged'),'prop:principal':('restated','unchanged'),
 'thm:real':('corrected','item 2: eps < min(1, d_k - D)'),'thm:int':('corrected','item 2: transverse set'),'prop:pair':('restated','upper bound only'),
 'obs:exact':('reframed','agreement with beta is not general'),'conj:exact':('withdrawn','refuted by (2,3,6) and (4,7,10,20)'),
 'thm:class':('strengthened','exact threshold and lower bound'),'obs:withdrawn':('restated','unchanged'),'prop:prod':('corrected','item 7: d = 0'),
 'thm:near':('strengthened','exact value 1 + 1/(2M) for every M'),'prop:determ':('corrected','item 8: (b), (c)')}
