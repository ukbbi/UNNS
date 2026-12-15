# AXA-I v002 — Release notes

Second research release of UNNS_AXIOMATIC_ARCHITECTURE: structural neighbourhood expansion and intrinsic succession.

- New theorems AXA-T08 to AXA-T16, inherited-lemma record AXA-L01, countermodels AXA-C02 to AXA-C05, open problems AXA-O07 to AXA-O12.
- Principal advance: the numerical degree comparison of v001 is replaced by transport of outgoing neighbourhoods (P, I, X, F); the continuation $`s(x)=4x`$ is uniquely determined by relational compatibility (AXA-T15) and defined by a uniform two-level formula (AXA-T16); the four conditions are independent as hypotheses (AXA-C02 to C05).
- Strengthened beyond the proposals: AXA-T09 is stated as the closed form $`n_j=((j-1)t_j+3)/(2(t_j-1))`$ (each label exponent gives at most one carrier index, realized iff $`t_j\le j+3`$), and the census is complete for $`n\le 50`$; AXA-T15 is proved with the elimination step made explicit (states with at most two continuations).
- Dependence on inherited results is explicit: AXA-T11 (locality theorem) and AXA-T15, AXA-T16 (relation $`U`$, AXA-L01).
- Verifier: 17/17 PASS (scripts/verify_axa2.py, about 4 minutes); generator about 30 seconds. v001 is unchanged; corrections to it are in CORRECTIONS.md.
