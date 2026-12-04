# IAS-I v004 — Crosswalk

UNNS Research Collective. Earlier versions are in `../IAS-I_v001/`, `../IAS-I_v002/` and `../IAS-I_v003/`.

## 1. Inherited inputs

| Source | Content | Used by |
|---|---|---|
| v001 T3, C3.1 | covers are single steps | C2.3, C3.1, T5, T6 |
| v002 T1, T9 | connectivity and rigidity | C2.3, C3.1(iii), P2.4, T6 |
| v002 C9.2, C9.3 | $L_{\omega_1\omega}$ definability; finite neighbourhoods | extended by T1, T6, P2.4 |
| v003 G0, C9.5 | one definable vertex gives all; every integer definable for $k=2$ | extended by T2, recovered by C2.3 |
| v003 T2, T3 | definitions of $4x$, $(x+1)^2$, $2x+1$ | T5, C5.1, T6 |
| v003 T4 | dyadic classes | P2.5 |
| v003 T6 | distributed neighbourhoods for $k\ge3$ | C2.3 |
| v003 T7 | locality limit | C5.1(iii) |

| [CR] route traceability | refinement, primality, freeness of affine monoids | T7 (classical core, proved again) |
| v001 T5 | refinement of histories in $G_k$ | not covered by T7; see OP23 |

## 2. From the proposal to the results

| Proposed | Result |
|---|---|
| distinct states have different complete types | T1, for all locally finite rigid structures |
| no state is finitely definable for $k\ge3$ | v003 T6; non-isolation of every type in C2.1, C2.3 |
| every state identified by countably many formulas | T1; computably, T6 |
| reachability not definable from covers | T3, C3.1, with parameters |
| equal automorphism groups | C3.1(iii) |
| interdefinability in $L_{\omega_1\omega}$ | T6: there every relation is definable |
| accessibility depends on structure, presentation and language | T6 (language); C3.1 (presentation) |
| arithmetic through unbounded reachability | T5 through paired iteration; the order itself open (OP1) |

## 3. Tracks

| Track | Item | v004 |
|---|---|---|
| A | uniform iteration | T5 |
| A | global valuations, divisibility, successor, multiplication | C5.1 (FO(DTC$^2$)); OP1, OP16 |
| A | interpretability | T5 |
| B | complete first-order types | T1, C2.1, P2.5 |
| B | pointwise versus uniform definability | T2(e), C5.1(iii) |
| B | non-isolated identities | C2.1, C2.3 |
| B | infinitary reconstruction | T6 |
| B | expressive equivalence and separation | C3.1, T6 |
| C | common refinement | T7, P8; OP23 |
| C | independently specified symbolic grammars | T9, C9.1 |
| C | information-geometric reconstruction | OP22 |
| C | general conditions for rigidity and definability | T2, T9; rigidity criterion open (OP6) |
| C | cross-domain counterexamples | P10, T7 examples |

## 4. Four questions

| Question | Where it is answered for the architectures studied |
|---|---|
| What exists? | given by the grammar |
| What determines its identity? | the relations (v002 T9), through finite neighbourhoods jointly (T1) |
| Through which relationships is it accessible? | a unique finite neighbourhood ($k=2$) or only the totality ($k\ge3$) (T2, C2.3) |
| What language expresses it? | T6 |
