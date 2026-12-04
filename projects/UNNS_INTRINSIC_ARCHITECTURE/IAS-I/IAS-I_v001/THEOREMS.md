# IAS-I v001 — Statement index

UNNS Research Collective. Proofs: `PROOFS.md`. Checks: `outputs/CHECKS.txt` (finite computations; they test statements and do not replace proofs).

| ID | Statement | Domain | Evidence | Check | Review |
|---|---|---|---|---|---|
| T1 | Same reachability order iff the grammar lies between Prim and Cl | integral-image grammars | exact proof | K03 | PENDING |
| C1.1 | A composite R may be adjoined iff a word with product R is legal from den R | integral-image grammars | exact proof | K05, K06 | PENDING |
| C1.2 | Restricted domain $D\mathbb Z$: iff such a word is legal from D | integral-image grammars | exact proof | K04, K06 | PENDING |
| T2 | step ⇒ reach ⇒ core, value; no reversal; core and value independent | integral-image grammars | exact proof | K07, K18 | PENDING |
| C2.1 | Prim, Cl, value monoid and cores are invariants of the order | integral-image grammars | exact proof | K07 | PENDING |
| T3 | No ratio of $G_k$ is a product of others | $G_k$, $k\ge2$ | exact proof | K01 | PENDING |
| C3.1 | One history only from h $N^{k-1}$ to $h(N+1)^k$ | $G_k$, $k\ge2$ | exact proof | K02 | PENDING |
| C3.2 | atoms ⊆ Prim ⊆ P ⊆ Cl ⊆ M; $G_k$ is its own least presentation | general; $G_k$ | exact proof | K17 | PENDING |
| Lemma 4.1 | Every composite of $G_2$ has positive drift at every a > 1 | $G_2$ | exact proof | K08 | PENDING |
| T4 | Adjoining a composite, not already a generator, strictly raises the critical exponent | $G_2$ | conditional on ANS-I T14b and ANS-II T02 | K08 (floating point) | PENDING |
| C4.1 | $G_2$ is the unique minimiser of the exponent in its reachability class | $G_2$ | conditional, as T4 | - | PENDING |
| T5 | Common refinement iff same content; no refinement property | $G_k$, $k\ge2$ | exact proof | K10, K11 | PENDING |
| C5.1 | GIG pieces are refinement classes | $G_2$ | exact proof | K10 | PENDING |
| T6 | The two-sided closure relates all integers | $G_2$ | exact proof (connectivity recorded earlier) | K09 | PENDING |
| C6.1 | That closure adds nothing to multiplication | $G_2$ | exact proof | - | PENDING |
| T7 | Multiplication with reachability, value, step or undirected step defines addition | $G_k$, $k\ge2$ | exact proof with cited identity | K12, K13, K14 | PENDING |
| C7.1 | Undecidability, against decidability of multiplication alone | $G_k$, $k\ge2$ | corollary of T7 and cited results | - | PENDING |
| C7.2 | No non-identity automorphism, also with divisibility | $G_k$, $k\ge2$ | exact proof | - | PENDING |
| C7.3 | Orientation definable from the undirected relation and multiplication | $G_k$, $k\ge2$ | exact proof | - | PENDING |
| C7.4 | With integer states, grammar, order and value monoid determine one another | $G_k$, $k\ge2$ | exact proof | - | PENDING |
| T8 | Prime permutations preserve history systems (not necessarily grammars), not abscissae | history systems of integral-image grammars | exact proof | K15 | PENDING |
| C8.1 | The abstract structure fixes the placement of states; grammar-dependent quantities need the presentation | $G_k$, $k\ge2$ | exact proof | - | PENDING |
| T9 | $k=1$: proper divisibility; least grammar is the primes | $G_1$ | exact proof | K16 | PENDING |
