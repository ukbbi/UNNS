# Theorem register, MICS-I version 011

Origin codes: INT arithmetic, TRF transferred from earlier versions, GEN general geometric, EXT extension (independent development, data-supported).
Layers: G pure geometry; L1 single integer labels; L2 single rational labels; L3 composite integer words; L4 new rule. No L1, L2 or L4 statement is made.
Weights: none (combinatorial); any positive; natural multiplicity (word counts); factorized; free endpoint weights; unit.

| Item | Origin | Layer | Weights | Statement (short) |
|---|---|---|---|---|
| Lemma 11.1 | INT/GEN | G, L3 | corresponding | Multiplicity lemma, scoped: count set determines the endpoint configuration; geometry transfers for corresponding weights only; natural weights depend on the grammar. |
| Theorem 11.2 | GEN/INT | L3 | none | Minimum block length of the equal-cut truncated simplex: min(a+b, 2b-a) in rank 2, a+b in rank >=3; hexagon H_{p/q}: min(p+2q, 2p+q). Full proof. |
| Theorem 11.3 | GEN | G | any | First layer in every rank (uniform proof): V = r delta/2; g, T, R expansions with error eps^gamma; F >= c e^{delta t} on a positive-measure set iff base excess nonzero; q* <= r/2. |
| Corollary 11.4 | GEN | G | any | Rank three: strictly convex polygonal first layer with >= 4 vertices gives q* <= 3/2; simplex layer excluded. |
| Proposition 11.5 | INT (TRF: forward divisibility, prime-block lemma) | L3 | natural | Source-one transfer by a fixed legal prefix; matched prism/pyramid pair over labels 1,2,4,6. Not new. |
| Theorem 11.6 | GEN/INT | G, L3 | natural convolution | Repetition: g_m = m g, T_m = m T, R_m = R/m; regularity, q*, k preserved; C_m = m^{r/2-q*} C. |
| Theorem 11.7 | GEN | G, L3 | factorized | Direct products: Riemannian product; F = max(F1, F2, 1/4); product tail law; q* = min. |
| Proposition 11.8 | GEN/INT | L3 | factorized natural | Non-pyramidal rank lifting by appending a choice of 1 or fresh letters; preserves regularity and q*. |
| Definition 11.9, Theorem 11.10 | GEN/INT | G, L3 | all positive factorized | Three-segment family: regular iff (a,b) in {(1,1),(1,2),(2,1)}; otherwise q* = min(Q(a,b),Q(b,a)), k = 1; integer production over labels 1,3,5 with block length a+b+2. |
| Observation 11.11 | EXT | G | natural versus unit | Support/weight dichotomy: three-segment (1,2) full support regular, its six hull vertices with unit weights q* = 2. |
| Proposition 11.12 | GEN | G | factorized | Basis plus a dependent direction with two nonzero entries (all ranks): three-segment times segments. |
| Observation 11.13 | EXT | G | natural unit | Rank three, basis plus d: six cases singular (exact evaluator); stored except (1,1,1). |
| Conjecture 11.14 | EXT | G | all positive | Basis plus a dependent direction with >= 3 nonzero entries is singular. Open. |
| Section 11 certificates | EXT | G | unit | Convolution with the unit square: A1 (3/2) regular; A2 (2) -> 5/4. Exact finite certificates, no theorem. |
| Computation 11.15 | GEN | G, L3 | mixed | Exact and multiprecision checks listed in the record. |
