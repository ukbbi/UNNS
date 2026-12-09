# First note: the ordering of complex numbers by nesting

UNNS Research Collective. Source: `Intrinsic Complex Ordering.pdf`, first part (see `SOURCE_PROVENANCE.md`).

## Contents

1. **The ordering principle exists in the monograph.** Reachability along admissible histories is an order that does not depend on the presentation of the grammar.
2. **Complex nesting.** $z\perp w = z(w+1)^2/w$ with $z,w$ complex, $w\ne0,-1$.
3. **Unrestricted labels give one-step accessibility.** With $q=u/z$ the equation $w^2+(2-q)w+1=0$ always has a root; neither root is $0$ or $-1$ when $q\ne0$. (T06)
4. **Gaussian integers.** For nonzero $w\ne-1$: $z\perp w\in\mathbb Z[i]$ iff $w\mid z$, because $w$ and $w+1$ are coprime. (T01) The cycle $1\to2\to1+i\to1$ makes reachability a preorder. (T09)
5. **A valuation-induced order.** With labels divisible by $\pi=1+i$, $v_\pi$ strictly decreases, so reachability is a strict partial order. The example $2\to1+i\to3+4i$ has valuations $2,1,0$ and moduli $2,\sqrt2,5$. (T19)
6. **An expanding grammar.** With labels of non-negative real part the multiplier has modulus at least $2$. The states $7+i$ and $1+7i$ have equal modulus; $7+i=2\perp(1+i)$ is accessible from $2$, $1+7i$ is not. (T20)
7. **Summary table** of five induced architectures.
8. **Proposed programme** ICA-I, with ten themes: accessibility, Gaussian admissibility, cycles, ordering, prime coordinates, common ancestry, presentation independence, rigidity, reconstruction, generalisation.
9. **The identity of a number** as its relational environment $(\mathrm{Anc},\mathrm{Desc},\mathrm{Hist},\mathrm{Nbr})$, and the question whether arithmetic can be reconstructed from it.

## Standing in v001

| Statement | v001 |
|---|---|
| One-step complex accessibility | T06, PROVED |
| Gaussian admissibility | T01, PROVED |
| Cycle $1\to2\to1+i\to1$ | T09, PROVED |
| Valuation descent | T19, PROVED |
| Right half-plane order | T20, PROVED (the proof uses modulus at least $\sqrt2$; the note's bound $2$ is also correct) |
| Example $2\perp(1+i)=7+i$ and the inaccessibility of $1+7i$ | not part of the v001 computations; the argument is elementary and was rechecked by hand: a single step needs real part of the multiplier equal to $1/2$, which is below $2$; two steps need modulus at least $4$, while $\lvert1+7i\rvert/2<4$ |
| Table entry $(3+4i)\perp(2+i)=12+16i$ | REFUTED; the value is $10+20i$ (R01) |
| Proposed grammars | exploratory in the note; classified in T19–T22 |
| Identity as relational environment | developed in T17, T18 |

## Superseded view

The note's summary placed unrestricted Gaussian nesting among "preorders with cyclic classes". The second note proved that there is one class (T07).
