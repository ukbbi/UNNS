# AXA-I v005 — Release notes

Fifth research release of UNNS_AXIOMATIC_ARCHITECTURE: axiomatic abstraction, stability and structural decomposition.

- Starting point: an independent review of AXA-I v004 and a consolidated working specification proposing nine results (T30 to T38). All nine were re-derived by hand and recomputed before registration; proofs are in REGISTER.md.
- Primary block (abstraction): T36 monoid of partial actions with an explicit composition law and failure of both cancellations; T37 the multiplier monoid as the universal left-, right- and two-sided cancellative quotient; T38 equalization by a single prefix or suffix label.
- Secondary block (stability): T30 explicit uniform degree thresholds $`K_\ell`$ (two independent proofs); T31 finite stable population; T32 permanent stabilization; T33 the twelve stable triples; T34 the 2, 4, 5 decomposition count; T35 lower bounds ($`T_\ell\ge\ell`$, $`5\le T_3\le23`$).
- Open: universal commutative quotient (O25) with exploratory data, associative quotients (O26), cross-architecture comparison (O27), sharp thresholds. The freeze does not depend on any of them.
- CORRECTIONS.md records four qualifications of v004 (k=1 caveat for T29, general-degree domain of an integral pair, carrier of the cancellation atlas cell, composition convention). v004 itself is not modified.
- Verification: 20/20 independent checks PASS (about 40 seconds); generator about 10 seconds; standard library only.
- Not done: Gaussian and dyadic atlases; source-level novelty assessment (GitHub pages not reachable from the build environment); exact value of $`T_3`$; an unbounded triple census.
