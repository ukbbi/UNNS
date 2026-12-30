# Changes from version 008

Version 008 stays as released (zip sha-256 e69b6c4a86684eba6a0b26e9eac8f948d5ce2c347d8f9d03cf7ffdcbc3e641c2). Corrections required by its review:

1. Rational labels: new exact code `ratexact.py` (exact label order, exact rank, both orientations, exact global inverse for the missing labels of any height). Counts to m <= 70 agree with version 008; the symmetric exclusion is extended from m <= 70 to m <= 160.
2. Verifier: the full set of 416 search keys is generated from the 135 pairs; all 46 completions are rebuilt from the labels in both orientations with the label test applied to C and to D; the number of coprime normal-form trials is reported (311, not 400).
3. Conjecture 8.14 reworded as an implication, restricted to convex six-vertex faces.
4. `oddpairs.cpp` rejects N >= 2^29.
5. Combinatorial existence of type (3^6, 7^6) distinguished from regular realization.

Additions: Theorem 8.17, Corollary 8.18, Propositions 8.13a, 8.19-8.22 (see THEOREM_REGISTER.md). Theorem numbers 8.1-8.16 are unchanged.
