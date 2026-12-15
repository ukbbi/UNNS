# AXA-I v006 — Release notes

Sixth research release of UNNS_AXIOMATIC_ARCHITECTURE: axiomatic congruences and structural independence.

- Starting point: an independent review of AXA-I v005 which resolved the exploratory question AXA-O25 negatively for $`k=2`$ and proposed an exact description of the universal commutative quotient. All proposed statements were re-derived and recomputed here; the review's script was not executed (an independent implementation was written).
- New register entries AXA-T39 to AXA-T43 and open problems AXA-O28 to AXA-O31.
- Central result: the congruence forced by commutativity is strictly contained in the one forced by cancellation (AXA-T41). The universal commutative quotient of the partial-action monoid is a new intermediate structure, described exactly by connected components of fibre graphs (AXA-T39), decidable (T42), and **not cancellative** (T41), with witnesses for $`k=2,\dots,6`$ and a pair separated in the domain spectra for every degree (T43; complete fibre computed for $`k\le20`$).
- Beyond the review: the extension from $`k=2`$ to $`k=3,\dots,6`$ (census of all multipliers up to 40,000), the infinite family of T43 with closed-form spectra, the direct verification of T39 against the generated congruence, and the observation that at $`k\ge5`$ every disconnected fibre of the census is an $`(\prod N,\prod(N+1))`$-collision.
- Provenance: the sources were read in the local clone. This changes the classification of v005 T36 part 1 (it is ANS-T47 in other coordinates); see CORRECTIONS.md. No exact prior statement of the new results was found; the search was keyword-level and not exhaustive.
- Correction to this release's own working code (non-monotone $`r_N`$ for $`k\ge3`$), recorded in CORRECTIONS.md.
- Verification: 9/9 independent checks PASS (about 90 seconds); generator about 95 seconds; standard library only.
- Not done: separation for $`k>20`$ and the classification of disconnected fibres (O28, O29); Gaussian and dyadic atlases; associative quotients (O26); an exhaustive novelty audit.
