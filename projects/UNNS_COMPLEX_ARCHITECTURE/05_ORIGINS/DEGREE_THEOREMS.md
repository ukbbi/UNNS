# The degree theorems

UNNS Research Collective

Write $z=\varepsilon\prod\pi_j^{e_j}$.

| | Statement in the notes | Treatment in v001 |
|---|---|---|
| Out-degree | $d^+(z)=4\prod(e_j+1)-2$ | T10, proved for every $k$: $d^+_k=\tau_{k-1}(z)-1-c^+_k(z)$ |
| In-degree | $d^-(z)=4\prod(\lfloor e_j/2\rfloor+1)-1-\mathbf 1_{2\mid z}$ | T10, proved for every $k$ |
| Coincident labels | only $i,-i$ for $k=2$ | T10: pairs exist for $k\equiv2,3\pmod4$ only |
| Unit | $d^+=2$ | T11 |
| Prime | $d^+=6$ | T11 |
| Squarefree | $d^-=3$ | T11 |
| Divisible by 2 | $d^-\equiv2\pmod4$ | invariant of T10; definability OPEN |
| Degrees determine the factorisation | implicit | T12: they do not; e.g. $\rho\sigma^7$ and $\rho^3\sigma^3$ |

Local finiteness follows from the in-degree formula.

Verification: the formulas were compared with direct enumeration for $k=2,\dots,7$ (engine tests) and independently for $k=2$ up to norm $300$ (`verify.py`, V03). Tables: `ICA-I_v001/outputs/degrees.csv`.
