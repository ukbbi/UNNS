# ICA-I v003 — Uniform Intrinsic Gaussian Arithmetic: theorem register

UNNS Research Collective. Inherited results T01–T28 are in the frozen releases v001 and v002 and are used here unchanged (see DEPENDENCIES.md). Status vocabulary: **PROVED** (written proof, machine-checked on the stated domains, referee notes in `review/`), **PROOF CANDIDATE** (argument written, not yet independently confirmed), **COMPUTED** (finite verification only), **OPEN**.

| ID | Statement | Status | Proof | Checks |
|---|---|---|---|---|
| T29 | $y=4x\iff n_x(y)=1\wedge c(y)=9$ | PROVED | P08 | X03, tests |
| T30 | $y=2x\iff E_3(x,y)\wedge E_3(y,4x)$ | PROVED | P08 | X03, tests |
| T31 | $-x$ and $-2x$ are first-order definable from the graph | PROVED | P08 | X03 |
| T32 | $\{(1\pm i)x\}=P(x)\cap S(2x)$ | PROVED | P08 | X03 |
| T33 | $\{\pm ix\}$ is first-order definable | PROVED | P08 | X03 |
| T34 | For each fixed $n$, $v_{1+i}(x)=n$ is first-order definable | PROVED | P08 | X03, X04 |
| T35 | Associates: $A(x,y)\iff y\in\{x,-x,ix,-ix\}$ | PROVED | P09 | X03 |
| T36 | Strongly connected components of $G_\triangle$ are $C_a=\{i^k\pi^na\}$, one per odd core up to units | PROVED | P09 | X06 |
| T37 | $C_a\cong C_b$ via $i^k\pi^na\mapsto i^k\pi^nb$; coordinate law in $(k,n)$ | PROVED | P09 | X06, X07 |
| T38 | Far-tuple lemma: finite partition and class-pattern set for pairwise-far tuples | PROVED (relative to Gaifman and Feferman–Vaught) | P10 | — |
| T39 | Gaussian divisibility is not first-order definable | PROVED | P10 | — |
| T40 | Uniform valuation comparison $v(x)\le v(y)$ is not first-order definable | PROVED | P10 | — |
| T41 | Multiplication is not first-order definable | PROVED (corollary of T39) | P10 | — |
| T42 | Addition is not first-order definable | PROVED (counting argument) | P10 | — |
| T43 | Same-component membership is FO+TC-definable | PROVED | P11 | tests |
| T44 | Uniform valuation comparison is FO+DTC-definable | PROVED | P11 | X09 |

Extras produced during the work:

| ID | Statement | Status | Proof | Checks |
|---|---|---|---|---|
| E01 | Same-component membership is not first-order definable | PROVED | P10 | — |
| E02 | $\mathrm{Aut}(G_\triangle)\cong\mathrm{Aut}(C)^{\mathbb N}\rtimes\mathrm{Sym}(\mathbb N)$ | PROVED (from T37) | P09 | — |
| C04 | Level-preserving automorphisms of the truncated component: order 8 | COMPUTED | P09 | X08 |
| C05 | Valuation stress: T29, T30, T34 hold on $\pi^na$ for $n\le14$, five cores | COMPUTED | — | X04, `outputs/valuation_stress.csv` |
| C06 | $d(y,y+1)\le3$ for all tested $y$ | COMPUTED | — | `src/translate.py` |
| R03 | Reconstruction map (what is first-order, what needs TC/DTC, what is excluded) | SUMMARY | — | — |

The "status follows review" rule: the PROVED statuses of T38–T42, E01, T43, T44 are those of the written proofs; the referee notes are in `review/`.
