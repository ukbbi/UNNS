# Independent review of proofs P08–P11

An independent pass was made over P08–P11 by a reviewer with no access to the construction history. It re-derived the cycle table by brute force on the box $\lvert a\rvert,\lvert b\rvert\le14$ (no loops, no 2-cycles; multiplicity multisets $[1,2]$, $[1,1,1,2]$, $[1,1,2,2,2]$ with $c=3,5,8$ at $v=0,1,\{2,3\}$), checked every estimate of the T42 counting argument, and ran the quick verifier.

**Verdicts.** T29–T35, T38–T41, E01, T43, T44: accepted. T36, T37, T42: accepted with minor repairs. No theorem rejected.

**Repairs applied in this release.**
1. P08: the remark on the v002 filtered rule now reads "no vertex for $v\le1$, exactly one for $2\le v\le4$, three at $v=5$, four for $v\ge6$"; notation $P(x,y)$ renamed $\Pi_1$ to avoid the clash with predecessors.
2. P09: added the sentence $T=$ admissible edges with ratio in $R$; odd core defined by lexicographic maximum; wreath product stated as unrestricted; degree-recognition claim limited to the classes $\{0\},\{1\},\{2,3\},\{\ge4\}$.
3. P10 T42: pairs with $x+y=0$ excluded (the sum must lie in $D$) and counted in the estimate; class letter renamed $\gamma$ in T40/E01; both $y_1,y_2$ stated outside the ball in E01; the remark on $d(y,y+1)\le3$ labelled empirical and unused; the scope paragraph corrected (recovered: component membership and valuation comparison, not divisibility or multiplication).
4. P11: garbled sentence removed; $\mathrm{cl}_1$ notation cleaned.

Items noted but not needed: local finiteness is not used by T38 itself (only for finite balls in T39–T42); "quantifier depth of $V_n$ grows linearly" in P08 is unproved and unused.
