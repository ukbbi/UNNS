# The initial investigation

UNNS Research Collective

The investigation began with a classical question and ended with a statement about the architecture of the Substrate. Seven stages can be distinguished.

## 1. The ordering problem

*Can nesting induce a meaningful ordering of the complex numbers, independent of numerical magnitude?* The ordered-field obstruction (no field order on the complex numbers) remains valid. The question was moved to another level: an order of structural accessibility, defined by admissible histories, not by size. See `COMPLEX_ORDERING.md`.

## 2. The nature of limitations

Which restrictions belong to the mathematical objects and which to the means of access? This is the question of the monograph, carried into a new domain. It fixed the method: keep the nesting expression, vary the domain and the admissible labels, and compare what each architecture retains.

## 3. Complex extension

Four architectures appeared at once.

| States | Labels | Reachability found |
|---|---|---|
| complex, nonzero | positive integers | phase preserved, radial partial order (T03) |
| Gaussian integers | positive integers | one copy of the arithmetic architecture per primitive direction (T04) |
| Gaussian integers | Gaussian integers | recurrence: $1\to2\to1+i\to1$ (T09) |
| complex, nonzero | complex | universal in one step (T06) |

Positive labels preserve phase. Gaussian labels introduce rotations, contractions and cycles.

## 4. Universal accessibility

The first note observed that the Gaussian architecture seemed to consist of several recurrence classes under a higher order. The second note proved the opposite: every nonzero Gaussian integer reaches every other (T07). The change of view is recorded in `GAUSSIAN_ACCESSIBILITY.md`.

## 5. Arithmetic differentiation

Reachability is universal, yet the elementary relation is locally finite and counts divisors. The out-degree is $4\prod(e_j+1)-2$; units and primes become recognisable from the graph (T10, T11). See `DEGREE_THEOREMS.md`.

## 6. Structural information loss

Three instruments on the same domain: the elementary graph, the reachability relation, the quotient. The graph distinguishes units, primes and divisor classes; reachability distinguishes nothing; the quotient is a single point (T13).

## 7. Intrinsic symmetry

Units and conjugation act as automorphisms, giving $D_4$ (T02). The notes left open whether this is all. v001 shows it is (T17), by proving that four neighbouring squares determine $w$ and four neighbouring states determine $w^2$ (T15, T16).

## Result

Order, recurrence, symmetry, accessibility and arithmetic differentiation are distinct properties. Which of them occurs depends on the label grammar; what remains visible depends on the level of access.
