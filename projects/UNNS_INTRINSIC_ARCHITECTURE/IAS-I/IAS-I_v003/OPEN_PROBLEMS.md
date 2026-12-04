# IAS-I v003 — Open problems

UNNS Research Collective.

| ID | Problem | Why it matters | Known |
|---|---|---|---|
| OP1 | Is multiplication first-order definable in $(\mathbb Z_{>0},\prec)$ for $G_2$? | The decisive form of arithmetic reconstruction. | Equivalent to definability of addition, and to full interdefinability with arithmetic (P8). Not definable from covers (T7). |
| OP8 | Describe the sets $\{y:x\prec y\}$ by first-order properties. Which relations between $x$ and $y$ does unbounded reachability express? | By T7, a definition for OP1 has to use it. | Not treated. |
| OP9 | Is the successor definable from the covering relation of $G_2$? Is the addition definable from it for $k\ge3$? | Completes the picture of what covers express. | Maps found so far: $4x$, $(x+1)^2$, $2x+1$ (T2, T3). |
| OP10 | Is divisibility definable? Is there one formula for $v_p(x)=y$, and for odd $p$ and fixed $j$ one for $v_p(x)=j$? | Successor with divisibility would give OP1 (P8). | Divisibility by each $2^j$ (C4.1). |
| OP11 | Prove $C_k$ for $k\ge3$ and treat states with one or two labels. | Defines $2^kx$ for $k\ge3$. | Conditional definition (P9); no exception in the searched ranges. |
| OP12 | For $k\ge3$, is any state definable in the reachability order? | Separates the order from the covering relation. | Impossible from covers (T6). |
| OP13 | Decide the first-order theories of $(\mathbb Z_{>0},\prec)$ and of the cover graph. | Calibrates expressive strength. | The order: prime model (C9.6). The cover graph: no multiplication (T7). |
| OP14 | A bound for the size of $\varphi_n$; explicit formulas from $x\mapsto4x$, $(x+1)^2$, $2x+1$ alone for every $n$. | Quantifies the cost of describing an integer. | Computable, no bound (C9.5); explicit for 1, 2, 3, 4, 6. |
| OP15 | Choose the relation of a common-refinement system and decide which of its states it determines and describes. | The remaining proposed control. | Not treated; v001 T5 describes common refinement of histories in $G_k$. |

## Status of earlier problems

| Problem | Status after v003 |
|---|---|
| v002 OP1 (definability of divisibility, multiplication; interpretability; decidability) | sharpened: OP1, OP8–OP10, OP13 |
| v002 OP2 (Conjecture C) | proved (T1) |
| v002 OP3 (rigidity of the undirected graph) | open, unchanged |
| v002 OP4 (explicit radius) | open, unchanged; see also OP14 |
| v002 OP5, OP6 (other access mechanisms; structural criterion for rigidity) | partly addressed by the controls B1–B4 and the principle G0; both open |
| v002 OP7 (induced orders on sub-domains) | open, unchanged |
