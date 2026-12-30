# MICS-I version 004 - assessment of the proposed programme

UNNS Research Collective, 29 December 2026. The programme proposed version 004 as "Intrinsic Nesting Realizability" with two starting
results (2.1 inverse displacement criterion, 2.2 fresh-prime pyramid theorem) and five tasks A-E.

## Verification of the proposed results

| Proposal | Outcome |
|---|---|
| 2.1 Inverse displacement criterion | Proved (Thm. 2.1), with uniqueness n = A(w); checked on all 1502 labels over the primes <= 47. |
| 2.2 Fresh-prime pyramid theorem | The rank statement is proved for every alphabet (Lem. 2.3). The curvature statement follows from the pyramid law of version 003.1 (Thm. 5.1). The claim of "alphabets in every rank >= 3 with q* = 3/2, k = 2" holds, and is extended: with other bases k = 1 and k = 3 occur in every rank >= 3 with the same q*. |
| Examples {1,3,4,9}, {1,2,3,4,9}, {1,3,4,7,9} | {1,3,4,9}: rank two, q* = 3/2, k = 1, confirmed. {1,2,3,4,9} and {1,3,4,7,9}: rank three, q* = 3/2, k = 2, confirmed (both belong to the census of rank three). |

## Tasks

| Task | Outcome |
|---|---|
| A. Affine realization of relations | Relation lattice and incidence obstruction proved (Prop. 2.4). The realized planar relations over the primes <= 29 are listed (41). Open: which relations are realized in general; type (3,1) not found. |
| B. Intrinsic curvature spectrum | Rank two (primes <= 29): {43/38, 7/6, 5/4, 3/2, 2, 5/2}, bounded for five integer alphabets with larger labels. Rank three (primes <= 13): 62 thresholds in [151/150, 7/4]. Gamma* listed in rank two. |
| C. Intrinsic arithmetic optimality | Lower bound (Thm. 6.1, proved); records tabulated; the order of mu_r(N) is open (see Open 3). |
| D. Intrinsic regularity | Rank two: exact classification (parallelograms; collinear gives constant curvature); five integer realizations; rational labels give 14850 with a,b <= 60. Rank >= 3: none found; pyramids over bounded bases are singular. |
| E. Higher multiplicity | k = 3 in every rank >= 3 (Thm. 5.1); k = 3 has 52 alphabets in the rank three census, all pyramids over {1,4,7,49}; non-pyramidal k = 2 with q* < 3/2 (three alphabets); k >= 4 requires a rank-three base with (q*, k) = (2, 3) for a pyramid (Prop. 5.2); none in the census. |

## Independent discoveries

Closed form for the threshold of four planar points; parallelograms as exactly the bounded planar quadrilaterals; sign type (3,1) forces q* <= 5/4;
intrinsic height bound with explicit constant; bounded alphabets of integer labels; abundance of bounded alphabets for rational labels.

## Generalizations and counterexamples

The critical dimension k is not determined by the rank; non-pyramidal alphabets with k = 2 and q* below 3/2 exist; collinear triples give constant curvature 1/4.

## New proof techniques

The level vectors of four planar points form the hyperplane sum a_i d_i = 0 in the orthant; the threshold is read off from the extreme rays of the ordering cells.

## Programme items not carried out

The algebraic locus of regularity proposed in the review of version 003: in rank two the locus is combinatorial (the relation class (1,1,-1,-1)),
independent of the weights; for larger alphabets no cancellation of dangerous terms by special weights was found, and none is needed for the results above.
The later versions 005-008 depend on concrete findings and are not started.


## Correction status
The assessment above is frozen from 004. The sign type (3,1) is globally excluded by v001.1, not open; dependent higher-rank regularity is the intended question. The term exhaustive refers only to a certified enumeration. The new 004.1 result recovers all rank-four sample pairs. See REVIEW_v004.md.
