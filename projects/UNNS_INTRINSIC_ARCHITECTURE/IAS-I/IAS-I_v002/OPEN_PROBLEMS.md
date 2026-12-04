# IAS-I v002 — Open problems

UNNS Research Collective.

| ID | Problem | Why it matters | Known |
|---|---|---|---|
| OP1 | Is divisibility, or multiplication, first-order definable in $(\mathbb Z_{>0},\prec)$ for $G_k$? Does its first-order theory interpret arithmetic? Is it decidable? | Turns invariance into a first-order reconstruction. | Invariant and second-order definable (C9.1, C9.2). |
| OP2 | Prove or refute Conjecture C. | Gives a first-order definition of $x\mapsto4x$ (P13). | Holds when $x+1$ is prime (P12); no exception for $x\le3\,000\,000$. |
| OP3 | Is the graph $G$, direction forgotten, rigid? Equivalently, is its orientation invariant? (U4.3-Cj2, U4.5-S2c) | Intrinsic status of direction. | The two are equivalent (C9.4). |
| OP4 | An explicit radius $R(n)$ in C9.3. | Quantifies the cost of naming an integer from the structure. | With the ambient numbers of upper and lower covers recorded at every vertex, radius 5 fixes 1–10 (K13); no radius is certified for the induced ball alone. |
| OP5 | Find an access mechanism of independent origin and decide which of its states its order fixes. | Tests whether reconstruction belongs to more than one law (v001, O8; R08). | See below. |
| OP6 | For which integral-image grammars is the reachability order rigid? | A structural criterion for "recording arithmetic" (v001, O7). | $G_k$, $k\ge2$: rigid. $G_1$: $\operatorname{Sym}$(primes). |
| OP7 | Rigidity of the induced order on natural sub-domains (for example one ascending cone, or the integers composed of given primes). | How much of the architecture is needed for identity. | Not treated. |

## What the present proof uses (for OP5 and OP6)

Another mechanism would have to be checked against each ingredient; none is automatic.

1. Covering pairs are single labelled steps (an atom property).
2. One label legal everywhere that takes part in no coincidence (L2).
3. A largest label whose squares are eventually unique (L3).
4. Connectivity of the steps under dilation (T1).
5. Arbitrarily large labels with commuting squares (L7).
6. A degree formula recording the exponents of the primes, and ratios that introduce each new prime from smaller ones (L8, T9).

## Status of v001 problems

| v001 | Status after v002 |
|---|---|
| O1 | automorphisms determined (T9); definability: second-order yes (C9.2), first-order open (OP1) |
| O2, O3 | open; linked: Cj2 ⇔ S2c (C9.4) |
| O4, O5 | unchanged (analytic) |
| O6 | answered (T1) |
| O7 | extended as OP6 |
| O8 | open (OP5) |
