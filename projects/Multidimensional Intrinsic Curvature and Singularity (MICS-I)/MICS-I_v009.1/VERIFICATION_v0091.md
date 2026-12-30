# Verification, MICS-I version 009.1

`python3 code/verify_v0091.py` (fail-closed; about ten minutes on two cores, log in `data/verify_v0091.log`): **36 checks passed, 0 failed.**

Re-executed from version 009 (exact arithmetic): equivalence (T)=(X)=(C) on 95 structured and 204 random simple polytopes; exact exponents of 11 simple/octahedral examples and of the non-simple examples; weighted runs; rank-four products; the 537 grid classes (0 mismatches; exactly 2 simple, both bounded); Proposition 9.4 on all non-simple vertices of the grid classes; corner coordinates of the equal-cut truncated simplices (r=2,3,4); constant corner determinant and Delta^2=Gram c_F^2 on five polytopes; products; the permutohedron; the polytope of type (3^6,7^6) and the failure of its tests; the stored search log.

New in version 009.1:
- opposite-side ratios of the equal-cut hexagon (t=(1-2 lambda)/lambda, six cuts);
- symbolic doubled areas of the cut hexagon and exact grids for independent cuts (125, 625 and 40 cases);
- combinatorial pattern of the proof of Theorem 9.16 on the exact polytope (six placements), symbolic algebra, matrix lemma;
- first-layer exponents on six configurations, three weight vectors each;
- pyramid formula against the curvature operator from cumulants (4 fresh points), exact rule q*=min(q_B,3/2) on 6 fresh pyramids; stored: deviation 4e-12, 30 pyramids;
- stored total-curvature checks (6 polygons, agreement to 3e-3);
- corrected localization (535 classes, no exception);
- provenance table (15 archives), forbidden-word scan.

Not rerun: all computations of versions 001-008.1 (hashes in PROVENANCE.md); the numerical search of version 009 (stored log); the pyramid and total-curvature batch runs (stored, about twenty minutes).
Frozen evaluator `code/mics2_core.py` sha-256 c1fa839a5be98b4e16a33bc34a712fdbddfe5c51ec725160419470d8bc4a38b9 (checked by the verifier).
