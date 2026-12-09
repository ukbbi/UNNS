# ICA-I v001 — Theorem register

UNNS Research Collective. Status classes: PROVED, CONDITIONAL, COMPUTED, CONJECTURE, OPEN, REFUTED. "PROVED (computer-assisted)" marks a proof that uses an exact finite computation.

| ID | Statement | Status | Proof | Checks |
|---|---|---|---|---|
| T01 | $z\perp_k N$ is Gaussian iff $N^{k-1}$ divides $z$ | PROVED | P01 | V01 |
| T02 | Histories scale; $D_4$ embeds in the automorphism group for every $k$ | PROVED | P01 | tests |
| T03 | Complex states, positive labels: phase preserved, radial partial order, incomparable pairs on every ray | PROVED | P01 | — |
| T04 | Gaussian states, positive labels: one copy of the arithmetic architecture per primitive direction; the copies are the weak components | PROVED (uses IAS-I connectivity) | P01 | — |
| T05 | Automorphism group of T04 is the symmetric group on primitive directions | PROVED (uses IAS-I rigidity) | P01 | — |
| T06 | Complex states and labels: every state reaches every state in one step, every $k$ | PROVED | P01 | — |
| T07 | Universal Gaussian accessibility for **every** $k\ge2$ | PROVED | P02 | V04, tests |
| T08 | $k=2$: histories of length linear in the norm; intermediate-norm bound for the descent | PROVED | P02 | tests |
| T09 | $k=2$: shortest closed history has length exactly 3 at every state | PROVED (computer-assisted) | P02 | V05, V13 |
| T10 | In- and out-degree formulas for every $k$; classification of coincident labels | PROVED | P03 | V03, tests |
| T11 | First-order recognition of units, primes, prime squares, squarefree states, unit negation | PROVED | P03 | V03, V06 |
| T12 | Degrees alone do not determine the exponent pattern | PROVED | P03 | — |
| T13 | Reachability retains no predicate; the elementary graph is not definable from it | PROVED | P03 | — |
| T14 | $(1+i)w$ is the only common predecessor of $w$ and $iw$ | PROVED | P04 | V07 |
| T15 | Common predecessor theorem: four neighbouring squares determine $w$ | PROVED (computer-assisted) | P04 | V09, V11, V12 |
| T16 | Common successor theorem: four neighbouring states determine $w^2$ | PROVED (computer-assisted) | P04 | V10, V11, V12 |
| T17 | $\mathrm{Aut}\,G_2(\mathbb Z[i])\cong D_4$ | PROVED (computer-assisted) | P04 | V06–V10 |
| T18 | Every symmetry orbit is first-order definable; with parameters $1,i$ every state is; invariant relations are infinitary definable | PROVED (rests on T17) | P04 | — |
| T19 | Labels divisible by a prime: strict partial order, bounded histories | PROVED | P05 | tests |
| T20 | Right half-plane labels: strict partial order, unbounded histories | PROVED | P05 | tests |
| T21 | Dyadic labels: recurrence classes indexed by odd parts, unordered | PROVED | P05 | tests |
| T22 | Two-power labels: strictly ordered recurrence classes | PROVED | P05 | tests |
| C01 | Shortest history lengths for small states | COMPUTED | outputs/history_lengths.csv | — |
| C02 | For $k=3,4$, fixing the units forces part of the ball of norm 100; the part grows with the working set | COMPUTED | outputs/forced_closure.csv | — |
| R01 | The illustrative value $(3+4i)\perp(2+i)=12+16i$ | REFUTED: the value is $10+20i$ | — | V02 |
