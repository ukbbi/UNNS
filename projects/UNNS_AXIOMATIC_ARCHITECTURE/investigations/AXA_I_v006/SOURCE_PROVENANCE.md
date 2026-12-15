# AXA-I v006 — Source provenance

Authorship: UNNS Research Collective. Reference repository ukbbi/UNNS at commit
3a56310c76259ad6238a6b7dc52d05c22c772d57 (read-only), read in a local clone of that commit and in the local
PROJECTS working folders:
https://github.com/ukbbi/UNNS/tree/3a56310c76259ad6238a6b7dc52d05c22c772d57/projects

Frozen internal inputs: AXA-I v001 to v005 (unchanged). v005 results used: T36, T37 (universal cancellative quotient), T38.

## Sources read in this release

| Source | What was read | Use |
|---|---|---|
| ANS-I v014, PROOFS.md and THEOREMS.md (ANS-T47); Analytic Structures Atlas, entry ATL-01 | composition law $`K(uv)=K(u)K(v)/d`$, $`E(uv)=E(u)E(v)/d`$, $`d=\gcd(E(u),K(v))`$; bicyclic monoid prime by prime | v005 T36 part 1 is this law in the coordinates $`(D,\rho)=(K,E/K)`$ (CORRECTIONS.md) |
| IAS-I v001, PROOFS.md (§0 setting, T2, T3, T5, C5.1) | least legal source $`K(w)`$ (= $`D`$), levels of structural identity, atomicity of the ratios, common refinement and the identity $`r_8r_9=r_1r_2r_4`$ | antecedents; T3 and T5 are now read, no longer only quoted |
| IAS-I v006, PROOFS.md, C2.1 | monoid of self-embeddings left cancellative, not right cancellative | related, different monoid (cited in CORRECTIONS.md) |
| Common Refinement project (selected files) | commutative cancellative monoids as a hypothesis | no quotient statement found |
| Mathematical Foundations, Vol. I, theorem "Integral pair index" | read; unrelated meaning of "integral pair" | none |
| GEO-HD notes ("threshold law") | headings only | not the same object (admissibility, not integrality degree) |

Search scope: keyword searches (cancellative, congruence, universal quotient, bicyclic, equalizer, Vieta, integral pair or triple, stable triple, threshold law) over `.md`, `.tex`, `.txt` and `.py` files of the local clone and the local PROJECTS folders. PDFs and zip archives were not searched, and the search was not exhaustive; **absence of a match is not a proof of novelty.** No exact match for the following was found: the universal cancellative quotient (v005 T37, T38), the fibre-graph description of the universal commutative quotient (AXA-T39), the separation of the two quotients (AXA-T40, T41, T43), the stable-triple classification (T33) and the uniform degree thresholds (T30).

## Review input

The proposals T39 to T42 and the three audit multipliers (288, 1400/3, 225/2) come from an independent review of v005. Every statement used was re-derived and recomputed here by an implementation written independently of the review's audit script, which was not executed. The proof of T39 in REGISTER.md differs from the review's in the converse direction (closure of a compatible relation instead of "permuting representatives"). The family of AXA-T43, the census, the verification of the direct congruence and the extension to $`k=3,\dots,6`$ are new in this release.

New in this release (record: rerun here): AXA-T39 to AXA-T43 and all tables in results/.
