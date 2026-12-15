# AXA-I v007 — Corrections and clarifications to AXA-I v006

v006 is frozen and unchanged (its MANIFEST.json is not rewritten). The entries below record where its statements are superseded or sharpened.

| v006 location | Clarification |
|---|---|
| T43 part (3); AXA-O28 ("open for $`k>20`$") | Superseded by AXA-T45: the complete fibre of $`\rho_k(4,14,15)`$ is $`\{(4,14,15),(5,7,24)\}`$ for every $`k\ge2`$, so the separation holds in all degrees. The v006 computation for $`k\le20`$ is consistent with this. |
| T43, "Observation (not a theorem)" on $`(\prod N,\prod(N+1))`$-collisions | Explained for $`k>h(\prod N)`$ and $`1<Q_0<2`$ by AXA-T44 (fibres are product fibres). The observation remains a statement about the census data for the other cases. |
| Open problem AXA-O26 | Partly resolved by AXA-T46 (cancellative targets); the associative-only case is recorded as AXA-O32. |
| AXA-O29, O30 | Unchanged; AXA-T44 and AXA-O33 mark the part reducible to product fibres. |

No numerical result of v006 was found to be wrong. The input review's statement of T44 (case $`1<Q_0<2`$), T45 and T46 was re-derived: T44 and T45 hold as stated; for T46 the proof was rewritten, with the left-cancellation steps and the extension of the multiplier homomorphism to $`\mathbb Q^\times_{>0}`$ written out and the cancellative target stated explicitly. The review's remark that torsion-freeness gives the trivial representation is T48 in the sharper form "no element $`x\ne1`$ with $`x^k=1`$".

The unmodified v006 verifier was not rerun by the input review within its execution limit; here it is rerun as part of V0 only for the manifests of the frozen releases (byte identity), and the v006 results used (T39, T43 spectra) were left as published.
