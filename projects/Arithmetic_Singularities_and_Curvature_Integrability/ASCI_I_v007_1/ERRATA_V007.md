# Errata to ASCI-I v007 (applied in this folder, ASCI_I_v007_1)

Only text was changed. The scripts, logs and data of ASCI_I_v007 are unchanged and are not copied here.

1. T40 (finite optimisation): the finite box exists for every B0, but B<sub>min</sub> is attained only if the set of pairs with B(a,b) <= B0 is non-empty. The search starts from a B0 for which one pair is known to exist, or doubles B0 until one does.
2. Register, T43: all minimisers have |det(a,b)| = 1 (v007 wrote "det = ±1").
3. The shape of index 840 has twelve minimum-length alphabets (v007 table: "12 alphabets, 11 distinct values"); this is now stated plainly in the register and in v008.
4. Enrichment of the Jeffreys grammar at B = 46: 7.4871 against the distinct uniform sets (7.49, not 7.4), 7.6281 against seven independent uniform draws. v008 uses the first normalisation.
5. Torsion argument: the absolute value |det NS| is the quantity in the determinant formula.
6. Harel and Rabin, Amer. Math. Monthly 110(7), 2003, pages 606-619 (DOI 10.1080/00029890.2003.11920000; found by web search of the publisher's record, not by opening the paper).
7. The remark that the words model overtakes the uniform-set model only for "B in the thousands" was a guess and is wrong for the class of index 120: the crossover is B = 232 (v008, Y5). The absolute probability stays below about 3.6e-17 there.
8. The upper bound A<sub>B</sub> <= C B<sup>6</sup> (log B)<sup>2</sup>, which v007 called open, is proved in v008 (Theorem 2).
