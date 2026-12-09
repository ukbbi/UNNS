# ICA-I v005 — Intrinsic Arithmetic Synchronization and Odd-Core Architecture: theorem register

UNNS Research Collective. Inherited results T01–T56 are in the frozen releases v001–v004 and used unchanged (DEPENDENCIES.md). Numbering follows the proposal (provisional there); the one re-scoped item is T64. Status vocabulary: **PROVED** (written proof, machine-checked where stated, referee notes in `review/REFEREE_NOTES.md`), **PARTIAL**, **CONDITIONAL**, **OPEN**.

| ID | Statement | Status | Proof | Checks |
|---|---|---|---|---|
| T57 | An elementary edge lies on a directed 3-cycle iff it preserves the odd core iff its label is one of $1,\pm i,-2,-1\pm i$ | PROVED | P17 | X02 |
| T58 | Quotient transition law: $[a]\to[ac^2/d]$ with $d,c$ the odd parts of $N,N+1$; $Q=G_2/{\sim_\triangle}$ is strongly connected, of infinite degree, and an FO+DTC interpretation | PROVED | P18 | X03, X10 |
| T59 | Quotient adjacency $[a]\to[b]$ is decided by one gcd and at most eight candidate labels | PROVED | P18 | X04 |
| T60 | $\mathrm{Sync}\in\mathrm{FO}(\mathrm{Mult})$; $\mathrm{Mult}(a,b,c)\iff[\mathrm{tc}^*\mathrm{Sync}_{\mathrm{pair}}]((1,a),(b,c))$; Mult is FO+TC(1)-definable iff Sync is | PROVED | P19 | X06 |
| T61 | Sync is not first-order definable, even with finitely many parameters | PROVED (relative to Gaifman and Feferman–Vaught) | P20 | X07 |
| T62 | Component-relative orientation $R_\mathrm{comp}$ is FO+DTC-definable without parameters (terminal states at triangular distance $\le3$) and not first-order definable even with parameters | PROVED | P21 | X08 |
| T63 | $x\in C_a$ reaches $C_b$ in one step iff $v_\pi(x)\ge h(a,b)=\min_{N\in L(a,b)}v_\pi(N)$ | PROVED | P18 | X05 |
| T64 | Edge signatures: exactly one of $v_\pi(N),v_\pi(N+1)$ is positive; dyadic shift $+2\ell$ (N odd) or $-k$ (N even); erasure edges have N odd, creation edges N even | PROVED (re-scoped, see CORRECTIONS.md K10) | P17 | X03 |
| T65 | (a) Sync restricted to triangular edges is FO+TC-definable without parameters. (b) Sync on non-triangular edges | (a) PROVED; (b) OPEN | P19 | X09 |
| T66 | If Sync is FO+TC-definable then Mult and divisibility are, with parameter 1 (and conversely for Mult) | CONDITIONAL | P19 | — |
| T67 | Deterministic orientation transport between distinct odd cores | OPEN | P21 | — |

Computed items and registry notes:

| ID | Statement | Status |
|---|---|---|
| C09 | 1,669 edges (norm $\le200$, X03): odd-core law and dyadic-shift law hold without exception | COMPUTED (X03) |
| C10 | 400 core pairs (norm $\le50$): certificate equals exhaustive label search, at most 8 candidates | COMPUTED (X04) |
| C11 | Thresholds $h\in\{0,1,2\}$ observed; $[1]\to[9]$ has labels $2,-4$ and $h=2$ | COMPUTED (X05) |
| C12 | Terminal-state diameter within a component is 3 (proposal's bound: 12) | COMPUTED (X08, `outputs/terminal_distances.csv`) |
| R05 | Updated accessibility table (`outputs/accessibility_table_v005.csv`) | SUMMARY |

Statuses of T61 inherit the dependence on Gaifman's locality theorem and the Feferman–Vaught theorem; T62(b) inherits T49(e).
