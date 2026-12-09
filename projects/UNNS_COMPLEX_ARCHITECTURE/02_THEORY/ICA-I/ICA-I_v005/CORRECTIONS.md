# Corrections to inherited statements (frozen v001–v004 left unchanged)

Each item was checked against the sources before entry. K1–K8 are recorded in v003 and v004.

**K9 — v004 P13, remark after T48.** The text says the proof "uses only that [conjugation] fixes the ball around $x$ pointwise". Conjugation fixes the positive integer $x$ but need not fix every vertex of its neighbourhood. The proof requires only that it restricts to an isomorphism of the pointed neighbourhoods of $(x,ix)$ and $(x,-ix)$; the theorem is unaffected.

**K10 — numbering and scope relative to the supplied proposal.** (a) The proposal's T64 ("arithmetic reconstruction from quotient neighbourhoods", investigate) is not resolved; the proved content of that investigation is the edge-signature classification, registered here as T64, and the reconstruction question is OP25. (b) The proposal bounds the connection of terminal states by twelve steps; the exact diameter is 3 (T62, C12); twelve remains a valid upper bound. (c) The proposal's T61 sketch needs the pigeonhole step applied to *edges of pairwise distinct multipliers that are far from the parameters and from each other* before the third edge is chosen; this is written out in P20.

**K11 — v004 OPEN_PROBLEMS, OP19 and OP23.** Resolved only in their component-relative form (T62). Global relative orientation (OP23) and the oriented quarter-turn with parameters $1,i$ (OP19) in FO+DTC remain open; see T67.

**K12 — rendering of v003 P10 (typographical).** In `ICA-I_v003/proofs/P10_locality_obstruction.md` (the proofs of T40 and E01, lines 29 and 56) the closing math delimiter is missing after $\gamma(n)$ and $\gamma(a)$, so the paragraphs do not render on GitHub. The GitHub edition of the folder carries the two delimiters; the mathematical content is unchanged, and the manifest entry of that file in `ICA-I_v003/CHECKSUMS.sha256` is updated accordingly.

**K13 — rendering of v004 P14 and of the root README (typographical).** GitHub math rendering does not accept the operatorname macro. In `ICA-I_v004/proofs/P14_orientation.md` (line 15) it is replaced by the roman-font form of the same symbol in the GitHub edition of the folder; the mathematical content is unchanged and the manifest entry of that file in `ICA-I_v004/CHECKSUMS.sha256` is updated accordingly. The root README uses fenced math blocks and the same roman-font form.
