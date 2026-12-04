# IAS-I v002 — Crosswalk

UNNS Research Collective. v001 paths are relative to `../IAS-I_v001/`; repository sources are listed in `../SOURCES.md`.

## 1. From v001 to v002

| v001 | Content | v002 |
|---|---|---|
| T3, C3.1 | covers of $G_k$ are single steps | used as the only inherited input |
| T6 (k=2) | two-sided closure relates all integers | T1: every $k\ge2$, new short proof |
| T7 | multiplication + one relation defines addition | complemented: without multiplication the order still fixes $+,\cdot$ (C9.1, C9.2), not by a first-order formula |
| C7.2 | no automorphism preserving divisibility | T9: no automorphism preserving the order, divisibility not assumed |
| C7.3 | orientation definable with multiplication | C9.4: orientation invariance is equivalent to graph rigidity |
| C7.4, C8.1 | grammar and magnitudes determined (with the stated coordinates) | C9.1: determined by the abstract order alone, for $G_k$ |
| T9 | $k=1$ forgets the successor | P10, T5: automorphisms $\operatorname{Sym}$(primes); order not isomorphic to any $k\ge2$ |

## 2. Seven preliminary levels of organisation

The levels form a working scheme, not a strict hierarchy. The table records what the bare order of $G_k$, $k\ge2$ (level IV), determines about the others.

| Level | Content | Determined by the bare order? |
|---|---|---|
| I Arithmetic placement | which integer each state is | yes (T9) |
| II Elementary presentation | the grammar $G_k$ and its labels | yes (T5, T9; v001 T3) |
| III Compositional organisation | histories, mergers | those of $G_k$, yes; of a different presentation of the same order, only after the presentation is given |
| IV Relational architecture | the order itself | given |
| V Algebraic organisation | multiplication, value relation, cores | yes (C9.1) |
| VI Information and topology | history counts, complexes | for $G_k$, yes; presentation-dependent in general (v001 T2) |
| VII Analytical manifestation | series, exponents | for $G_k$, yes; presentation-dependent in general (v001 T4) |

The order is compatible with a whole interval of presentations (v001 T1); $G_k$ is its least member and is singled out by the order itself. Quantities of levels III, VI and VII belonging to another presentation need that presentation as additional data.

## 3. Registered questions

| Source | Item | v002 |
|---|---|---|
| U4 | U4.3-Cj2 $\operatorname{Aut}(G)$ trivial | equivalent to S2c (C9.4); open |
| U4 | U4.5-S2c orientation from $G$ | equivalent to Cj2 (C9.4); open |
| ISH | all-branch graph connected | T1 extends the statement to all $k\ge2$ |
| IA-001 | automorphisms fix the radius-5 ball of 1 (undirected $G$) | K13 gives a finite certificate for the directed graph under refinement with ambient degrees; T9 fixes everything |
