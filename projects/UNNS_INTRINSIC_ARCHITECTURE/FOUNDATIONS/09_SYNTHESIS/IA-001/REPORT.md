# IA-001 — Intrinsic Structure versus Generative Access: report

UNNS Research Collective. 2026-11-29. Primary source: Intrinsic-Selected Hierarchy v1.4 (SRC-03; DOC-00405 to DOC-00407; commit 7924109bb51c5d5b54c04fad12bbf84ebfc6fb4a).

## 1. Question and answer

Which properties belong to the structure, to the access mechanism, to the representation, or to the selection process?

For the arithmetic law the investigation separates four dependencies, with "access" resolving into two distinct parts.

| Layer | What it consists of | What it determines (established here) |
|---|---|---|
| Multiplier relations | the branch family S and the relations among the numbers r_N | girth, odd girth, bipartiteness, all connected finite patterns, finite-subgraph entropy, the stable (deep) distance (P1, P2, P4, P5) |
| Integrality placement | the requirement that vertices be positive integers | where patterns occur: degrees at given integers, distances between given integers, components in restricted grammars, fixed vertices (P1, P3, P6, C12) |
| Representation | a finite prime projection | legality and distance are lost in precisely described ways (P8) |
| Selection | a rule choosing one branch per state | itinerary, entropy, frequency, growth (P9, P10) |

The central finding is P1 with P2. Multiplying any finite configuration of positive rationals by a suitable integer places it in the arithmetic graph unchanged. **The integrality condition creates no finite pattern and removes none; it decides where each pattern sits.** Among its finite patterns and at sufficiently divisible integers, the graph of a branch family behaves as the Cayley graph of a multiplicative abelian group. What is specific to the integer graph is placement: which patterns occur at which integers, and the boundary where divisibility is scarce.

The transfer argument uses only that a move is legal exactly when its result is an integer. It holds for any family of positive rational multipliers with that rule, so it is a property of this type of access and does not by itself single out the UNNS family.

## 2. What follows for the project

**Static graph versus architecture (RQ-06).** Invariants read from finite subgraphs cannot distinguish the integer graph from the Cayley graph of its multipliers, which is homogeneous and carries no divisibility. P5 sharpens this: the finite-subgraph entropy of a finite grammar depends only on the number of branches. A characterisation of an architecture specific to UNNS therefore has to use the relation lattice, which depends on the branch family, or placement data, which depend on the integer domain.

**Access is not one thing.** The initial dependency table assigns adjacency and ambient distance to relational structure. Both change with the branch family: the odd girth is 5 with all branches and 13 with branches {1} and the primes (P4); the doubling supremum is 5 and 7 respectively. The proposed refinement is to record the generating family and the realisation domain separately. This is a working framework, not a definition of the Substrate.

**Boundary cost.** The doubling constant 5 is a boundary value. Away from the boundary the distance from n to 2n is 3, and the set where it equals 3 is exactly the multiples of 4, 18 or 81, of density 23/81 (P3). The earlier five-edge certificate consists of the three essential edges and two further edges whose product is 1.

## 3. Invariance results

| Property | Transformation | Behaviour | Record |
|---|---|---|---|
| Connected finite induced subgraphs | integers to positive rationals (same S) | invariant | P1 |
| Girth 4 | any S to any S' with at least two branches | invariant, from commutativity | P1 |
| Triangle-freeness | every S | invariant | Lemma T |
| Odd girth | all branches to {1} and primes | 5 to 13; primes alone bipartite | P4 |
| Doubling supremum | same | 5 to 7; stable value 3 to 6 | P3, P4 |
| Finite-subgraph entropy | replace branches, keeping their number s | invariant, log(2s-1) | P5 |
| Connectivity | restriction to primes | 7 classes on integers >= 2; vertex 1 isolated | P6 |
| Number of classes | law exponent e (change of transition law) | 2e^2 - 1 | P6 |
| Distance | finite prime projection | collapses to at most 2 | P8 |
| Legality | finite prime projection | determined iff supp N lies in P | source Prop. 5.7 |
| Itinerary entropy | change of selector | not invariant: 0 and log 2 inside the prime-fire class | P9 |
| Frequency and growth interval | all prime-fire selectors | invariant bounds, sharp | P10 |

Changes of the realisation domain beyond the two compared (integers, positive rationals), and comparison with independently specified grammars, were not examined. No cross-domain invariant is established.

## 4. Source examination (IA-001.4)

**Source scripts.** `check_examples.py`, `check_projection.py` and `verify_figures.py` were run on copies and pass (`outputs/SOURCE_SCRIPTS.txt`). They cover the doubling route and balls, scaling for n <= 200, the structure of F(8), the cubic for F(64), projection examples, a root-system figure computation and figure vectors. They do not cover the successor and square sharpness certificates, the entropy bounds, the determinant formula or any selected dynamics.

**Independent checks.** S-01 to S-17 were written from the definitions (`tests/check_source.py`) and pass.

**Not re-run.** The ADJ4 return certificate (only the factorisation 2869/49 was recomputed) and the global successor and consecutive-square upper bounds (nine parametric families and the square identities of the geometry release). Both remain PENDING here, with baseline file hashes in `outputs/NOT_RERUN.txt`.

**Two statements requiring correction.**
1. Section on edge ratios: the label is said to be recoverable from endpoint values "but not from the abstract isomorphism class of the graph alone". As a universal statement this does not hold: vertex 1 is the only leaf, so the label of its edge is determined abstractly, and C12 extends this to all vertices within distance 5. Whether every label is determined is Question G1. Suggested reading: the formula reads the label from the endpoint values.
2. Section on relations to established theories: "the prime-fire itinerary is Sturmian with zero entropy". This holds for MAXPP; P9 gives a prime-fire selector of entropy log 2.

## 5. Progress on the source's open questions

| Question | Status after IA-001 |
|---|---|
| G1 automorphisms | Partial: ball of radius 5 about vertex 1 is fixed pointwise (C12). Full group open. |
| G2 higher powers | Open. P2 identifies the stable value as the word length of ((n+1)/n)^k. |
| G3 strictness of scaling | Characterised by word length (P2). |
| H1 window entropy | Order determined: log X / loglog X (P11). Constant open. |
| H2 solvable families | Not addressed; the book family is now known to be induced for every x (P7). |
| H3 history constraints | Not examined. |
| S1 to S3 | Open; P9 shows that a classification needs a restricted selector class; P10 gives class invariants. |
| S4 observable complexity | Treated earlier (Prime-Valuation, counter selector); not re-examined. |

## 6. Classification of findings (IA-001.6)

* **Class I, specific to an access mechanism:** odd girth value 13 and doubling value 7 of restricted grammars (P4); component counts (P6); projection collapse (P8); selector universality and class bounds (P9, P10); MAXPP and ADJ4 constants.
* **Class II, intrinsic to a declared domain:** transfer and stable distance (P1, P2); doubling classification (P3); finite-grammar entropy (P5); inducedness of books (P7); window entropy order (P11); fixed vertices (C12).
* **Class III, cross-domain:** none established. All comparisons stay within one multiplier family.
* **Class IV, candidate foundational:** none established. Candidates are recorded as hypotheses H-05 to H-07. The hypothesis of one intrinsic architecture across access mechanisms remains open.

## 7. Novelty and limits

"New" means not found by keyword search of the pinned repository snapshot and the local project folder, followed by reading of the passages located. This is not an exhaustive review, and external literature was not assessed. Several arguments use standard tools (translation in a Cayley graph, polynomial growth, nonbacktracking entropy, Chinese remainders, Wigert's theorem). Related earlier records are credited at each proposition in `PROOFS.md`.

The proofs of P1 to P11 await Collective review; the finite checks corroborate them on stated ranges. C12 is a computer-assisted finite certificate.

## 8. Open problems raised

1. Which n with d(n,2n) > 3 have value 4 and which 5?
2. Is the word length in the generators r_N bounded on the positive rationals?
3. For which S is the set of integers in each coset of L_S connected in G_S?
4. The exact constant in the window entropy.
5. Is Aut(G) trivial?

## 9. Proposed use in later investigations

IA-002 (ambient and restricted accessibility) can start from P1 to P3 and problem 3. IA-004 (cross-grammar invariance) should test invariants that are not functions of finite patterns, or compare relation lattices of independently specified multiplier families. IA-005 (reconstruction) can start from C12 and problem 5. These are proposals.

## 10. Verification

`RUN_VERIFY.bat` (or `python src/run_all.py`) runs 31 checks using the Python standard library; the recorded run is in `outputs/CHECKS.txt`.
