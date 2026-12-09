# ICA-I v004 — Intrinsic Symmetry, Complex Orientation and Logical Accessibility: theorem register

UNNS Research Collective. Inherited results T01–T44, E01–E02, C04–C06 are in the frozen releases v001, v002 and v003 and are used unchanged (see DEPENDENCIES.md). Numbering follows the coordinated specification: T45–T50 as proposed, T51–T56 as the constructive extension. Status vocabulary: **PROVED** (written proof, machine-checked where stated, referee notes in `review/`), **COMPUTED** (finite verification only), **OPEN**.

| ID | Statement | Status | Proof | Checks |
|---|---|---|---|---|
| T45 | Every automorphism of a dyadic component preserves the valuation levels | PROVED | P12 | X02 |
| T46 | $\mathrm{Aut}(C)\cong D_4$ for the infinite component | PROVED | P12 | X03, X04 |
| T47 | $\mathrm{Aut}(G_\triangle)\cong D_4^{\,I}\rtimes\mathrm{Sym}(I)$ (unrestricted wreath product) | PROVED | P12 | — |
| T48 | Oriented quarter-turn $y=ix$ is not first-order definable, even with finitely many parameters | PROVED (relative to Gaifman and Feferman–Vaught) | P13 | X13 |
| T49 | Divisibility, multiplication, addition, valuation comparison, same-component and oriented quarter-turn are not first-order definable with finite parameters (common block lemma T49a) | PROVED (same dependency) | P13 | — |
| T50 | $\mathrm{Aut}(G_2)\subsetneq\mathrm{Aut}(G_\triangle)\subsetneq\mathrm{Sym}(D)$ | PROVED (uses T17) | P12 | — |
| T51 | No multiplier has its negative among the multipliers: $r_N+r_M\ne0$ | PROVED | P14 | X05 |
| T52 | The pair architecture $(O,L)$ splits into two orientation sheets, each isomorphic to $G_2$; $\lvert\mathrm{Aut}(O,L)\rvert=128$ | PROVED (uses T07, T17) | P14 | X06, X07 |
| T53 | Oriented quarter-turn is FO+TC-definable with parameters $1,i$; relative orientation is FO+TC-definable without parameters and not first-order definable | PROVED | P14 | X08 |
| T54 | Oriented $(1+i)x$ and $(1-i)x$ are FO+TC-definable with $1,i$; not definable without parameters or in first-order logic with parameters | PROVED | P14 | X09 |
| T55 | Same dyadic component is FO+DTC-definable | PROVED | P15 | X10 |
| T56 | Quantifier rank of the fixed-valuation formulas: $\mathrm{qr}(V_n)=O(\log(n+1))$ (upper bound; sizes remain linear) | PROVED | P16 | X11 |

Computed items and registry notes:

| ID | Statement | Status |
|---|---|---|
| C07 | Within the component built from the coordinate law alone: $c=3,5,8,8,9,\dots$ and the T29–T34 formulas give the right sets (levels $\le12$) | COMPUTED (X02, tests) |
| C08 | The pair architecture over norm $\le10^5$: 23,636 pairs reachable from $(1,i)$, all of orientation $+$ | COMPUTED (X07) |
| R04 | Accessibility table (outputs/accessibility_table.csv): what is FO, FO+DTC, FO+TC | SUMMARY |

Closed problems: OP12 (T45, T46), OP13 in first-order logic and FO+TC (T48, T53, T54). Statuses of T48–T49 inherit the dependence on Gaifman's locality theorem and the Feferman–Vaught theorem.
