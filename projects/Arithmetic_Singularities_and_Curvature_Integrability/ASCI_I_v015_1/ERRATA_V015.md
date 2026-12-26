# Errata to ASCI-I v015 (issued with v015.1; v015 files are unchanged)

Each item was checked in v015.1 (script asci_i_v015_1_verify.py, groups G1–G7).

1. **Remark "D = lcm den(a<sub>i</sub>) iff L/⟨e<sub>0</sub>,e<sub>1</sub>⟩ is cyclic" is false.** In 485 of the 5621 (class, i) pairs the edge pair e<sub>i</sub>, e<sub>i+1</sub> has content >1, yet D=lcm holds in all 803 classes. Correct statement (T96b, proved in v015.1): D = lcm iff gcd(D, δ<sub>0</sub>,…,δ<sub>6</sub>)=1, δ<sub>i</sub>=e<sub>i−1</sub>∧e<sub>i+1</sub>=D·a<sub>i</sub>, and this always holds.
2. **T97 (v015) hypothesis.** "Uniform o(B<sup>−14α</sup>) per-class remainder" cannot be summed over infinitely many classes and does not imply the global law. Replaced by the exact reduction T97b (global law ⇔ mixed part o(B<sup>−14α</sup>)) and Open problem OP1.
3. **Status changes.** T92 [P\*]→[P] (Hölder over vertex triples; divergence for α≥4/7 and n-gon threshold added). T94 [P\*]→[P] (new proof by restricted Hölder; the Collective review's "T74 chamber" sketch is not used). T95 [P\*]→[P] for a fixed class (two-sided ray bounds); asymptotic constants stay [N]. Observation "all vertex-triple determinants ≥ D" is now Theorem T96c; "D=lcm in 803/803" is now Theorem T96b.
4. **Collective review of v015, numerical statements.** The exponent R<sup>−1/4</sup> and the range α<29/56 of the Collective review are valid but weaker than the proved R<sup>−1/3</sup> and α<11/21 (T97a). The constant 5.09·10<sup>−5</sup> remains uncertified: no explicit truncation constants exist.
5. **Not changed.** The v015 numerical tables (S<sub>c</sub>, exact class-120 values, slope explanation) are unchanged and remain [N]/[X] as labelled in v015.
