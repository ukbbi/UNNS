# Corrections to inherited statements (frozen v002 left unchanged)

Each item was checked against the v002 sources before entry.

**K1 — P06 / T26, onset of ambiguity of the filtered rule.** v002 P06 closes with: for $v\ge4$ the rule "$n_x(y)=2$ and $c(y)=9$" gives four candidates $2x,\pi x/2,\bar\pi x/2,-x/2$. Computed (verify X05, exact) and re-derived from the multiplicity table (P08): the number of candidates is $0,0,1,1,1$ for $v=0..4$, **three** at $v=5$, and **four** only from $v\ge6$. The filtered rule is therefore unambiguous through $v=4$ and first ambiguous at $v=5$; the four-candidate description is correct from $v\ge6$. The statement of T26 itself ($2x$ definable on $\{v\le3\}$) is correct and conservative. T29–T30 remove the restriction.

**K2 — P06, computed evidence.** The paragraph on edge invariants states a norm bound of $500$. The data in `outputs/edge_invariants.csv` and the register entry C03 use norm $\le300$. The correct bound is $300$.

**K3 — P07 / T16 step 5.** The text says the inequality is "equivalent to" $u^4\ge7.13u^2+2.83$. The derivation (using $2\cdot5.04^2\le7.13^2$ and $8\le2.83^2$) shows it is *implied by* that sufficient inequality. Replace "equivalent to" by "implied by the sufficient inequality". The exact check W07 is unaffected.
