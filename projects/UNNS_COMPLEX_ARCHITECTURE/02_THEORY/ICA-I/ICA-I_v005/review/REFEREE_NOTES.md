# Referee notes — ICA-I v005 proofs P17–P21

Independent read of the five proofs and THEOREMS.md, a run of the verifier and tests, a separate script re-checking T57 over all labels $|\mathrm{re}|,|\mathrm{im}|\le30$ and the terminal-state diameter, and brute-force checks of sample quotient adjacencies.

**Verdicts.** T60, T64, T66: accepted. T57, T58, T59, T61, T62, T63, T65: accepted with minor repair. T67: accepted as open. No theorem rejected.

**Repairs applied.**
1. T59: the sentence equating adjacency with the parity of the $\delta_p$ was false as a criterion ($[1]\to[121]$ is not an edge); rewritten, the counterexample recorded. Gaussian square root noted.
2. T57: edge count corrected (893 at norm $\le120$); label uniqueness up to $\pm i$ stated; Comp identified with same odd core.
3. T58, T63: degree argument restricted to non-triangular labels; empty label set gives $h=\infty$.
4. T65: non-multiplier checks added for the ratio classes; the remark on necessary conditions rephrased (they follow from Sync).
5. T61: the remark on non-definability of addition and divisibility restricted to Mult; the conjugation remark completed.
6. T62: transfer of the diameter from the core 1 to a general core cites scalar invariance; heuristic wording in T67 softened.

**Remaining remarks.** Quick-mode runs show smaller counts than the proofs quote; full-mode counts match.
