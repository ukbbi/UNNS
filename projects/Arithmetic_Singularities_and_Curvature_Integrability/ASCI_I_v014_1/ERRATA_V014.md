# Errata for ASCI-I v014 (issued with v014.1; this folder `ASCI_I_v014_1` is both the errata folder of v014 and the v014.1 release)
v014 files are unchanged.
1. **T88 is false as stated.** "Q<sup>2</sup> G<sub>a</sub>(Q) -> C<sub>inf</sub>(a) < inf for every a>0" fails for a<=1/8 (two-vertex mechanism; v014.1 Prop. on the two-vertex lower bound, and numerics). The v014 table values of C<sub>inf</sub> for a<=1/8 are not asymptotic limits. v014's scale analysis considered only configurations at one side or corner.
2. **T86c (a<1 upper bound)** was supported only numerically in v014; it is now proved (v014.1, Theorem on T86).
3. **T90** B<sup>-min(2,3a)</sup> lacks the logarithm for a>=2/3; correct: B<sup>-2</sup> ln B (a>=2/3), with sharp constant (144/pi<sup>2</sup>) for a=1 (derivation [P\*]).
4. **T89**: 11/105 and c1(1)=7 are now theorems for bounded densities (v014 called 11/105 conditional); the values of C<sub>inf</sub>(a) for a=10,30 are above 3/(8 pi) by about 2e-4, so "monotone approach" statements in v014 should be read with that caveat.
5. The T87 (a=1/3) coefficient 4.44 is unchanged; v014's 1.7% tension with data is within the statistical error (4.5±0.2 in the last decade).
