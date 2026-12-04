# IAS-I — Preparation of the synthesis

UNNS Research Collective. 30 November 2026. Planning record; it proves nothing new. Every result named here is **PENDING** review in its own version.

Working title: **Intrinsic Architecture of the UNNS Substrate — Structural Identity, Logical Accessibility, Information and Self-Similarity**

The six-part architecture was proposed in the UNNS Research Collective review of IAS-I v005. References are written v00X ID.

## 1. The six parts

| Part | Question it answers | Principal statements | Open within the part |
|---|---|---|---|
| I Intrinsic structure | What does the architecture retain when the presentation changes? | v001 T1, C2.1, T3, C3.2; v002 T1, T4, T5, C9.1 | OP8 |
| II Structural identity | Is every element determined by its relations, and are the coordinates recoverable? | v002 T9, C9.2; v004 T1; v006 C11.4 | OP6 |
| III Logical accessibility | Which means of access identify elements and recover arithmetic? | v003 T1, T2, C9.5, T6; v004 T2, T5; v005 T14, T15 | OP1, OP9, OP11–OP13, OP17, OP28 |
| IV Identity complexity | How complex is the identity of an element? | v005 T3, T4, T5, T7, C7.1 | OP26, OP27, OP34 |
| V Observation and information | What does finite observation preserve? | v004 C2.2; v005 T11, C11.1, T12, P13 | OP22, OP29, OP30 |
| VI Structural self-similarity | In which ways does the architecture sit inside itself? | v005 P6, T8; v006 P1, T2, T3, T4, T10, T11 | OP31–OP33 |

Central statements proposed for emphasis: in rigid, locally finite structures the order of self-embeddings governs universal definability, an element being $\Pi_1$-definable exactly when it is minimal (v005 T3); and for the nesting laws that order is strictly larger than divisibility when $k\ge3$ (v006 T4). Parts IV and VI meet here.

## 2. Placement of all statements

| Part | Main line | Supporting statements | Controls, consequences and side results |
|---|---|---|---|
| I | v001 T1, T2, T3; v002 T1, T4, T5 | v001 C1.1, C1.2, C2.1, C3.1, C3.2, Lemma 4.1; v002 L2, L3, C4.1 | v001 T4, C4.1 (conditional on ANS-I and ANS-II), T5, C5.1, T8, C8.1, T9 |
| II | v002 T9, C9.1; v004 T1 | v002 C4.2, L6, L7, L8, C9.3; v004 L0 | v002 C9.2, C9.4, P10; v004 P10; v006 C11.4 |
| III | v003 T1, T2, C9.5, T6; v004 T2, T5; v005 T14, T15 | v003 L1, C2.1, T3, T4, C4.1, G0, C9.6, T7; v004 C2.1, C2.3, L4, C5.1, T6 | v001 T6, C6.1, T7, C7.1–C7.4; v002 P11, P12, Conj. C, P13; v003 P8, P9, B1–B4; v004 P2.4, P2.5, T3, C3.1, R5.2, T7, P8, T9, C9.1; v005 C14.1 |
| IV | v005 L1, T2–T5, T7, C7.1 | v005 P6 | v005 P15, P16 |
| V | v004 C2.2; v005 T11, T12, P13 | v005 C11.1 | v005 P10 |
| VI | v006 P1, T2, T3, T4, T7, T8, T10, T11 | v006 L5, L6, L9, C10.1 | v005 T8, P9; v006 C11.1–C11.4, F12 |

Superseded within the sequence: v002 Conj. C is proved as v003 T1, so the conditional statement v002 P13 is covered by v003 T2. The hypothesis $C_k$ of v003 for $k\ge3$ belongs to Part III and stays open (OP11).

## 3. Main dependency line

| Step | Statement | Rests on |
|---|---|---|
| 1 | covers are single steps (v001 T3) | the grammar |
| 2 | no short coincidences; the translation is intrinsic (v002 L2, L3, T4) | 1 |
| 3 | rigidity (v002 T9) | 1, 2, v002 T1, C4.2, L6–L8 |
| 4 | coincidence at the largest label; definability of $4x$ for $k=2$ (v003 T1, T2) | 1 |
| 5 | every integer definable for $k=2$ (v003 C9.5) | 3, 4, v003 G0 |
| 6 | arithmetic with paired closure (v004 T5) | 1, 4, v003 T3 |
| 7 | distributed regime for $k\ge3$ (v003 T6) | 1, cited theorem |
| 8 | identity profile (v005 T7, C7.1) | 3, 5, 7, v005 L1, T3–T5, P6 |
| 9 | self-embeddings leaving the scale copy (v006 T2–T4) | 1, v005 P6 |
| 10 | core rigidity and classification for $k=2$ (v006 T10, T11) | 1, v002 L2, v006 L5–L9; not step 3 |

Step 3 carries the largest weight: identity in Parts II and IV rests on it, as do v003 C9.5 in Part III and the reduction v006 P1 in Part VI. For $k=2$, step 10 with step 2 gives a second proof of rigidity (v006 C11.4), which offers an independent test of that case.

## 4. Notation to unify

| Present use | Where | Proposed in the synthesis |
|---|---|---|
| $\Gamma_k$: undirected step graph on $\mathbb Z_{>0}$ | v002 C9.4 | $\mathcal U_k$ |
| $\Gamma_k$: directed scaling-limit graph on $\mathbb Q_{>0}$ | v005 T8; OP29 | $\mathcal G_k^{\mathbb Q}$ |
| $G$: the undirected arithmetic graph | v005 P10; U4 | $\mathcal U_2$, with $G$ named once |
| $G_k$ grammar, $\mathcal R_k$ order, $\mathcal G_k$ cover graph | all | unchanged |
| statement numbers T, L, P, C restart in each version | all | numbering by part, with a table back to v00X ID |
| $f$ as a label (v002 L2) and as a self-embedding (v005, v006) | v002, v005, v006 | $f$ for maps only |

## 5. Wording to keep

- Non-standard twins live in an elementary extension. Distinct states of the rigid graph have distinct complete first-order types (v004 T1; `../IAS-I_v005/REVISIONS.md`).
- The information-geometric content is an observation metric and an entropy profile. No metric of Fisher type is claimed (OP22).
- Whether $x\sqsubseteq y$ is divisibility is open for $k=2$ (OP33); it is false for $k\ge3$ (v006 T4).
- The candidate characteristics of the connection records are descriptions, not axioms.

## 6. Before consolidation

1. Coordinated review of v001–v006. First: v002 T9; v003 T1; v004 T5; v005 T3 and T7; v006 T8 and T10.
2. Check each cited classical theorem against its source in the form used.
3. Decide whether v001 T4, C4.1, which depend on ANS-I and ANS-II, enter the synthesis or remain a reference.
4. A priority review of the statements listed as specific in each report; none has been made.
5. Fix the notation of §4 and write the common setting once.
6. Assemble the finite checks of the six versions under one runner.

Resolution of OP31–OP33 would complete Part VI for $k=2$ and is not a precondition: the part can state the classification of translation-preserving maps and leave the remaining case open. A general nesting principle is reserved for a separate investigation.
