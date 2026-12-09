# ICA-I v002 — Theorem register

UNNS Research Collective. Status classes: PROVED, CONDITIONAL, COMPUTED, CONJECTURE, OPEN, REFUTED. Release v001 (T01–T22, R01, C01, C02) is preserved unchanged; its register is `../ICA-I_v001/THEOREMS.md`. Numbering continues.

| ID | Statement | Status | Proof | Checks |
|---|---|---|---|---|
| T23 | The directed 3-cycles are exactly $\{x,2x,(1\pm i)x\}$ and $\{x,4x,-2x\}$ (nine ordered ratio sequences) | PROVED (computer-assisted finite search) | P06 | W01, W05 |
| T24 | The number of 3-cycles through $x$ is 3, 5, 8, 9 according as $v_{1+i}(x)=0,1,\{2,3\},\ge4$ | PROVED | P06 | W02, tests |
| T25 | $1+i\mid x$, $2\mid x$, $4\mid x$ are first-order definable in the unlabelled graph (cycle counts $\ge5,\ge8,=9$) | PROVED | P06 | W03, tests |
| T26 | $x\mapsto2x$ is first-order definable on $\{v\le3\}$; $4x$, $-2x$, $\{(1\pm i)x\}$ on $\{v=0\}$ | PROVED | P06 | W04, tests |
| T27 | Exact rational form of the analytic estimates of T15 and T16 | PROVED | P07 | W06, W07 |
| T28 | Precise form of T13: unary definable sets $\emptyset$, domain; tuples by equality pattern | PROVED | P07 | — |
| C03 | Ratio-2 edges are not separated from other edges by four common-neighbour counts (norm $\le300$) | COMPUTED | `outputs/edge_invariants.csv` | — |
| R02 | v001 OP5 ("is divisibility by 2 first-order definable?") | RESOLVED by T25: yes | — | W03 |

Inherited results T01–T22 are not re-verified in this release (`NOT_RERUN`; see `VERIFY_REPORT.md` for the baseline digests).
