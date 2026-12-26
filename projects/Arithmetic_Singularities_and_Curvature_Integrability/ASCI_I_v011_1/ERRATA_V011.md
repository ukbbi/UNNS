# Errata for ASCI-I v011 (found while checking the Collective review of v011; recorded in v012)

1. **T72 (theorem, part (c) and register).** The proof gives convergence of sum (H(p)H(q))<sup>-s</sup> for s > 3/2. Divergence for s <= 3/2 was not proved. Replace "iff"/"converges iff s>3/2" by "converges for s>3/2 (no divergence claim)".
2. **T74/T75 register.** Replace "P ~ B<sup>-14 alpha</sup>" etc. by "P ≍ B<sup>-14 alpha</sup>" (only two-sided bounds with constants are proved).
3. **T76A proof.** The remainder E(X)=O(sqrt X) for primitive lattice points in an ellipse is NOT obtained from an elementary boundary count plus Moebius inversion (that gives O(sqrt X log X)). Correct justification: classical O(X<sup>1/3</sup>) lattice-point discrepancy for smooth positively curved planar domains, followed by Moebius inversion. The conclusion O(sqrt X) and the remainder in T76A are unchanged.
4. **T76B display.** The expansion of ln P<sub>mult</sub> omits the term -ln B (pmf = density / B per free vertex). Correct: ln P(B/3,B/3,B/3) = -ln B + ln(3 sqrt3/(2 pi)) - 2/(3B) + ... The derivation of the second-order coefficient gamma<sub>c</sub>-hat is unaffected.
5. **T76B Edgeworth remainder.** A literal uniform O(B<sup>-3/2</sup>) Taylor remainder on a growing window is not sufficient; a polynomially weighted Gaussian envelope is needed. The step remains [P\*].
6. **T70 / T76.** With sigma = (kappa<sub>c</sub> log B - c<sub>0</sub>)/B the constant is c<sub>0</sub> = -beta<sub>c</sub> (v011 text "c<sub>0</sub> is now proved as beta<sub>c</sub>" has the wrong sign).

Nothing else in v011 was changed. v011 files are untouched; this folder only adds the errata. Corrections verified in ASCI_I_v012 (group W6).
