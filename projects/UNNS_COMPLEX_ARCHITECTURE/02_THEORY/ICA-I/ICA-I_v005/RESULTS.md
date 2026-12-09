# Results (ICA-I v005)

1. **Recurrence isolates one prime.** An elementary edge lies on a directed 3-cycle exactly when it preserves every non-dyadic prime valuation; the six labels $1,\pm i,-2,-1\pm i$ are the only ones (T57). The architecture therefore splits, by a graph-only predicate, into internal (dyadic) and between-component (non-dyadic) mechanisms.
2. **The odd-core quotient.** Components form a strongly connected quotient $Q$ with the exact transition law $[a]\to[ac^2/d]$ (T58), a one-gcd, at-most-eight-candidate decision of adjacency (T59), and an exact activation threshold $h(a,b)$ in the dyadic valuation of the source (T63). Odd prime content is removed only by raising the dyadic valuation and created only by lowering it (T64).
3. **Synchronisation equals multiplication.** Identity of edge multipliers (Sync) is equivalent, with the parameter 1, to Gaussian multiplication in FO+TC (T60); Sync is not first-order definable even with finitely many parameters (T61). Its triangular part is FO+TC-definable (T65(a)); the non-triangular part is the remaining open problem (T65(b), T66).
4. **Orientation inside a component is deterministic.** Comparing the orientation of two pairs on one component is FO+DTC-definable, with terminal states at triangular distance at most 3, and not first-order (T62); transport between distinct cores is open (T67).

Accessibility table: `outputs/accessibility_table_v005.csv`. Verification: `outputs/verify_full.json`.
