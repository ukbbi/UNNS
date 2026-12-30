# Review of MICS-I v004 (29 December 2026)

## Decisions

- The inverse image criterion is correct directly by unique factorization; Størmer finiteness concerns finite prime support, not the elementary inverse proof. Smooth-pair enumeration is bounded at 10^13, and its reported totals are not unbounded completeness certificates.
- The four-point classification is general geometry, not a new intrinsic sign-type question. The v001.1 convex-position theorem excludes interior points and collinear triples for distinct integer labels. Type (3,1) is consequently impossible for integer alphabets. Rational labels do not obey this restriction. Weight-independent statements are expressly scoped; numerical classification otherwise uses unit weights.
- Five integer parallelograms are exact witnesses; the original float candidate enumeration does not certify exhaustiveness. New `par_exact.py` enumerates all exact residue collisions, checked at N=500 (one solution: (4,450),(32,81)). Full N=15000 exact modular census NOT_RUN. Rational counts are absolute counts, not density or infinitude claims.
- Rank-two and rank-three census records are maximal flats within the stored smooth-label corpora; the original flat-enumeration method used floating-point minor selection. Complete independent census regeneration NOT_RERUN. Rank-two pairs (41), six rank-three representative pairs, and all rank-four sample pairs (300) were independently recomputed exactly.
- The new solver uses exact ordering-gap rays for a single affine relation. General exact cell-ray critical dimension replaces the triangulation-dependent route. All 206 previously classified rank-four samples agree, and 94 timeouts are recovered: k=1,2,3 in 231,61,8 cases, with 44 distinct q values in [91/90,7/4]. The sample is not an exhaustive rank-four census. All 300 are six-label, one-relation configurations.
- Rank-raising and the pyramid logarithm theorem are valid as transfers. A rank-three (2,3) base is required for a four-dimensional pyramid with k=4; this does not exclude other non-pyramidal routes. Higher-rank regularity refers to dependent alphabets, since independent alphabets are already regular.
- Scalar/Ricci equality is open. The v003.1 correction is retained. Earlier versions were not modified or rerun.

## Verification boundary

`code/verify_v004_1.py` passed; its output and recovered records are included. `code/par_exact_500.json` records the tested exact modular enumeration. The prior full verification log is frozen, not a fresh execution. The corrected complete TeX source is included; the accompanying correction PDF is separately rendered, because the local TeX engine lacks its offline resource bundle. No claim is made that the full revised LaTeX source was compiled.
