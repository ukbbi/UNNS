# AXA-I v004 — Source provenance

Authorship: UNNS Research Collective. Reference repository ukbbi/UNNS at commit
3a56310c76259ad6238a6b7dc52d05c22c772d57 (read-only):
https://github.com/ukbbi/UNNS/tree/3a56310c76259ad6238a6b7dc52d05c22c772d57/projects

Frozen internal inputs: AXA-I v001, v002 and v003 (unchanged).

Inherited statements (cited, not re-audited; record NOT_RERUN):

| Used in | Statement | Origin |
|---|---|---|
| CORRECTIONS.md (T23), REGISTER.md (setting, atlas) | IAS-I v001 T3: no elementary multiplier equals a product of two or more elementary multipliers, in every nesting degree $`k\ge2`$ | Intrinsic Architecture, IAS-I v001, PROOFS.md |
| REGISTER.md (setting, AXA-O23) | IAS-I v001 T5: common refinement of equal-content histories; collision identity $`r_2^{k(k-1)}r_3^{k^2}=r_1^{k^2+2k-1}`$ | Intrinsic Architecture, IAS-I v001, PROOFS.md |

These statements are taken from the independent review of v003 that accessed the page; the page itself was not reachable from the environment in which this release was built (the host refuses automated retrieval). What was verified here: the collision identity as an exact identity of rational numbers for $`k=2,\dots,14`$ (results/collision_identity.csv, verifier V7a), and absence of any single multiplier equal to a product of two or three multipliers for labels $`\le120`$ ($`k=2,3,4`$, generator) and $`\le60`$ ($`k=2`$, verifier V7b). No theorem of this release depends on these statements.

New in this release (record: NEW, rerun here): AXA-T25 to AXA-T29 and all CSV tables in results/.
