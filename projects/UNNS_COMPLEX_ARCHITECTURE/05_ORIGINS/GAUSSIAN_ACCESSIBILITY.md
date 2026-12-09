# Second note: universal Gaussian accessibility

UNNS Research Collective. Source: `Intrinsic Complex Ordering.pdf`, second part; `Universal Gaussian nesting accessibility.pdf` (see `SOURCE_PROVENANCE.md`).

## Theorem as first stated

For $D=\mathbb Z[i]\setminus\{0\}$ and $z\perp N=z(N+1)^2/N$: for all $z,w\in D$, $z\rightsquigarrow w$. Hence $D/{\sim}=\{[1]\}$.

## Proof as first given

- **A. Units.** $1\xrightarrow{i}2\xrightarrow{-1+i}1+i\xrightarrow{-1+i}i$. Scaling by units gives a closed history of twelve steps through the four units.
- **B. Descent.** Induction on $N(z)$, using an associate $a$ with $\mathrm{Re}\,a\ge1$, $N(a-1)<N(a)$, and the identity $(-a)\perp(-a)=(a-1)^2$.
- **C. Reconstruction.** The identity $(a-1)\perp(a-1)=a^2$ and scaling give $1\rightsquigarrow a$.

## What v001 did with it

- The three stages were checked; each identity holds. The proof is T07, now for every exponent $k\ge2$ ($b^{k-1}\perp b=a^k$ with $b=a-1$).
- The note's descent doubles a history at each step of the induction. v001 gives a construction through prime factors whose length is at most $N(z)-1$ (T08).
- The unit history is $1\to2\to1+i\to i$ in three steps; for $-1$ two steps suffice ($1\to2\to-1$), a fact the note did not state.
- The note asked for no cycle length. The shortest closed history has length exactly $3$ (T09).

## Further statements of the second note

| Statement | v001 |
|---|---|
| Degree theorem, out-degree | T10 |
| Degree theorem, in-degree (new in the note) | T10 |
| Units and primes recognisable | T11 |
| Squarefree iff $d^-=3$ | T11 |
| $2\mid z$ iff $d^-\equiv2\pmod4$ | T10 as a degree invariant; first-order definability OPEN (OP5) |
| Three levels of access | T13 |
| $D_4\hookrightarrow\mathrm{Aut}$ | T02; equality T17 |
| No individual state is definable without parameters | consequence of T17 and T18 |
| Table of identity regimes | T17, T18 for the Gaussian column |
| Reconstruction of Gaussian arithmetic | OPEN (OP1); infinitary definability T18 |

## Correction of emphasis

The second note states that the degree theorem "establishes first-order definability of Gaussian units and primes". The definability follows from the degree formula; it is recorded as T11.
