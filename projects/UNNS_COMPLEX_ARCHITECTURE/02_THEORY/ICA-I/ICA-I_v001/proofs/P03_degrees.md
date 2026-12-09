# P03 — Degrees, relational recognition, information loss

UNNS Research Collective · ICA-I v001 · WP04, WP06, WP08. Architecture D.

Write $z = \varepsilon \prod \pi_j^{e_j}$ and $\tau_m(z) = 4 \prod (\lfloor e_j/m \rfloor + 1)$, the number of Gaussian $d$ with $d^m \mid z$.

## T10. Degree formulas for every exponent

**Coincident labels.** *For $M \ne N$, $(M+1)^k/M^{k-1} = (N+1)^k/N^{k-1}$ happens only for $\lbrace i,-i \rbrace$ when $k \equiv 2 \pmod 4$ and for $\lbrace -1+i, -1-i \rbrace$ when $k \equiv 3 \pmod 4$.*

Proof. Coprimality of $M$ with $M+1$ gives $M^{k-1} \mid N^{k-1}$ and conversely, so $N = \epsilon M$ with $\epsilon$ a unit. Then $\left((\epsilon M+1)/(M+1)\right)^k = \epsilon^{k-1}$, so the quotient is a unit $\eta$ with $\eta^k=\epsilon^{k-1}$ and $M = (\eta-1)/(\epsilon-\eta)$. The sixteen pairs $(\eta,\epsilon)$ give the list. ∎

**Out-degree.** $d^+_k(z) = \tau_{k-1}(z) - 1 - c^+_k(z)$, where $c^+_k(z)=1$ when a coincident pair exists and both its members satisfy $N^{k-1}\mid z$, and $0$ otherwise.

**In-degree.** $d^-_k(z) = \tau_k(z) - 1 - c^-_k(z)$, where $c^-_k(z) = 1$ when both members of a coincident pair satisfy $(N+1)^k \mid z$.

Proof. Out-edges are the admissible labels $N^{k-1} \mid z$, $N \ne -1$, modulo coincidence. A predecessor is $y = z N^{k-1}/(N+1)^k$; it is Gaussian with $N^{k-1}\mid y$ exactly when $d=N+1$ satisfies $d^k \mid z$, and $d \ne 1$. Distinct labels give the same predecessor exactly when their multipliers coincide. ∎

For $k=2$: $d^+ = \tau_1 - 2$ and $d^- = \tau_2 - 1 - [2 \mid z]$.

## T11. First-order recognition ($k=2$)

In the unlabelled graph:

| Predicate | Defining condition |
|---|---|
| unit | $d^+ = 2$ |
| Gaussian prime | $d^+ = 6$ |
| square of a prime | $d^+ = 10$ |
| squarefree (units included) | $d^- = 3$ |
| $y = -x$, for units $x,y$ | $y$ is the unit successor of a successor of $x$ having $d^+=10$ |

Each is a first-order condition. The first four follow from T10: $d^+ = 6$ means $\prod(e_j+1)=2$; $d^+ = 10$ means $\prod(e_j+1)=3$; for squarefree $z$, $d^-=3$, and otherwise $d^- \ge 6$. For the last, the successors of a unit $u$ are $2u$ ($d^+=10$) and $4u$ ($d^+=18$), and the only unit successor of $2u$ is $-u$.

Cubes of primes are recognised by $d^+=14$ together with $d^- \ne 3$.

## T12. Degrees alone do not determine the exponent pattern

Let $\rho, \sigma$ be non-associated odd primes. The states $\rho\sigma^7$ and $\rho^3\sigma^3$ have $\tau_1 = 64$, $\tau_2 = 16$ and are not divisible by $2$; hence equal $(d^+, d^-) = (62, 15)$ with different exponent patterns. ∎

The full pattern is nevertheless determined by the whole graph (T18).

## T13. Information under reachability

*For every $k\ge2$ the reachability relation of architecture D is the universal relation. Its automorphism group is the full symmetric group of the domain. Consequently the elementary graph is not definable from reachability, in any logic invariant under isomorphism, and no predicate other than $\emptyset$ and the whole domain survives.*

Proof. T07 gives universality; every permutation preserves a universal relation but not the graph (units have $d^+_2=2$, primes $d^+_2=6$; for general $k$ the graph is locally finite and non-empty, hence not preserved by all permutations of an infinite set). ∎

**Comparison with architecture A.** There reachability is a partial order and the elementary steps are recovered from it under the conditions established in IAS-I. In D that mechanism has nothing to act on: a universal relation has no covers.

| Level | Automorphisms | Parameter-free definable sets of states |
|---|---|---|
| elementary graph ($k=2$) | $D_4$ (T17) | first-order: every orbit and finite union of orbits; $L_{\omega_1\omega}$: exactly the unions of orbits (T18) |
| reachability | all permutations | $\emptyset$, everything |
| quotient | trivial (one point) | one class |
