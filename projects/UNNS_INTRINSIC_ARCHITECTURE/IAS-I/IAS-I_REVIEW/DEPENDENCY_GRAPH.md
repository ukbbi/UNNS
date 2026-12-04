# IAS-I — Dependency graph

UNNS Research Collective. Generated from the citations and textual references in the proof files; every state is **PENDING**.

Two kinds of edge are recorded. **Cites**: the proof of a statement names a statement of an earlier release in square brackets. **Refers to**: the proof of a statement mentions another statement of the same release. Both are read from the text of the proofs. They give the dependencies the proofs declare, not a minimal set; the reviewer of each release confirms or corrects them. A citation that names a release without a statement identifier is listed at the level of the release.

## Release order

R01 v001 → R02 v002 → R03 v003 → R04 v004 → R05 v005 → R06 v006 → R07 synthesis. Each release depends only on earlier ones (checked below).

## Between releases

| Release | Cites release | Cited statements |
|---|---|---|
| R02 v002 | R01 v001 | O6, T3 and C3.1, T6 and the release as a whole |
| R03 v003 | R01 v001 | T3, T7 and the release as a whole |
| R03 v003 | R02 v002 | P10, T1, T9 and the release as a whole |
| R04 v004 | R01 v001 | the release as a whole |
| R04 v004 | R02 v002 | the release as a whole |
| R04 v004 | R03 v003 | the release as a whole |
| R05 v005 | R01 v001 | C3.1, T3 and the release as a whole |
| R05 v005 | R02 v002 | C9.3, T1, T9 |
| R05 v005 | R03 v003 | C9.5, G0, T6 |
| R05 v005 | R04 v004 | C2.1, C9.1, P8, T1, T2, T2(e), T5, §4, §6 and the release as a whole |
| R06 v006 | R01 v001 | C3.1, T3 and the release as a whole |
| R06 v006 | R02 v002 | L2, L6–T9, T4, T9 and the release as a whole |
| R06 v006 | R05 v005 | L1, P6, T2 and the release as a whole |

## Statement by statement

### R01 — v001

| Statement | Cites earlier releases | Refers to, within the release |
|---|---|---|
| T1 | - | - |
| C1.1 | - | v001 T1 |
| C1.2 | - | - |
| T2 | - | v001 C1.1 |
| C2.1 | - | v001 T4 |
| T3 | - | - |
| C3.1 | - | - |
| C3.2 | - | v001 C2.1, v001 T1, v001 T3 |
| Lemma 4.1 | - | - |
| T4 | - | v001 T3 |
| C4.1 | - | v001 C3.2, v001 T1, v001 T3, v001 T4 |
| T5 | - | v001 T3 |
| C5.1 | - | - |
| T6 | - | - |
| C6.1 | - | - |
| T7 | - | v001 C3.1, v001 T3 |
| C7.1 | - | - |
| C7.2 | - | - |
| C7.3 | - | v001 C7.2 |
| C7.4 | - | v001 C3.2, v001 T1, v001 T3, v001 T7 |
| T8 | - | - |
| C8.1 | - | v001 C3.2, v001 C7.2, v001 C7.3, v001 T1, v001 T2, v001 T4, v001 T8 |
| T9 | - | - |

### R02 — v002

| Statement | Cites earlier releases | Refers to, within the release |
|---|---|---|
| T1 | v001 T6, v001 O6 | - |
| L2 | - | - |
| L3 | - | - |
| T4 | - | v002 L2, v002 L3 |
| C4.1 | - | - |
| C4.2 | - | v002 C4.1 |
| T5 | - | v002 C4.1 |
| L6 | - | - |
| L7 | - | v002 C4.1, v002 L6, v002 T1 |
| L8 | - | v002 C4.1, v002 L7 |
| T9 | - | v002 C4.2, v002 L7, v002 L8 |
| C9.1 | - | v002 T5 |
| C9.2 | - | v002 T9 |
| C9.3 | - | v002 T1, v002 T9 |
| C9.4 | - | v002 T9 |
| P10 | - | - |
| P11 | - | - |
| P12 | - | - |
| Conj. C | - | - |
| P13 | - | v002 P12 |

### R03 — v003

| Statement | Cites earlier releases | Refers to, within the release |
|---|---|---|
| T1 | v002 | - |
| L1 | - | - |
| T2 | - | v003 L1, v003 T1 |
| C2.1 | - | - |
| T3 | - | v003 T2 |
| T4 | - | - |
| C4.1 | - | - |
| G0 | - | - |
| C9.5 | v002 T1, v001 T3, v002 T9 | - |
| C9.6 | - | - |
| T6 | - | - |
| T7 | v001 T7 | v003 T2 |
| P8 | v001 T7 | v003 T7 |
| P9 | - | v003 T1 |
| $C_k$ | - | - |
| B1 | - | - |
| B2 | - | - |
| B3 | - | - |
| B4 | - | - |

### R04 — v004

| Statement | Cites earlier releases | Refers to, within the release |
|---|---|---|
| L0 | - | - |
| T1 | - | - |
| T2 | - | v004 L0, v004 T1 |
| C2.1 | - | - |
| C2.2 | - | v004 T1 |
| C2.3 | - | v004 C2.1, v004 T1, v004 T6, v004 T9 |
| P2.4 | - | - |
| P2.5 | - | v004 C2.3, v004 T2 |
| T3 | - | - |
| C3.1 | - | v004 T9 |
| L4 | - | - |
| T5 | - | v004 L4 |
| C5.1 | - | v004 T5, v004 T7 |
| R5.2 | - | v004 T5 |
| T6 | - | v004 C3.1, v004 T1, v004 T5 |
| T7 | - | - |
| P8 | - | v004 T2 |
| T9 | - | v004 T2 |
| C9.1 | - | - |
| P10 | - | v004 C9.1, v004 T1, v004 T2 |

### R05 — v005

| Statement | Cites earlier releases | Refers to, within the release |
|---|---|---|
| L1 | - | - |
| T2 | - | v005 L1 |
| T3 | v004 T1, v002 C9.3, v004 T2(e) | - |
| T4 | - | v005 T3 |
| T5 | - | v005 L1, v005 T2, v005 T3, v005 T4 |
| P6 | v001 T3, v001 C3.1 | - |
| T7 | v002 T1, v002 T9 | v005 P6, v005 T3, v005 T5 |
| C7.1 | v003 C9.5, v003 T6, v003 G0 | v005 T3, v005 T7 |
| T8 | - | v005 P6 |
| P9 | - | - |
| P10 | v002 T1, v003 G0, v004 T2 | v005 C7.1, v005 T3, v005 T5, v005 T7 |
| T11 | - | - |
| C11.1 | - | v005 T11 |
| T12 | v004 C2.1 | - |
| P13 | v004 T1, v004 T2, v004 C2.1 | - |
| T14 | v004 T5 | - |
| C14.1 | v004 §6, v004 T5 | v005 P15 |
| T15 | v004 C9.1 | v005 T14 |
| P15 | v004 P8 | v005 T3, v005 T5 |
| P16 | v004 C9.1 | v005 T3, v005 T4 |

### R06 — v006

| Statement | Cites earlier releases | Refers to, within the release |
|---|---|---|
| P1 | v005 L1 | - |
| T2 | - | - |
| T3 | - | - |
| T4 | - | v006 P1, v006 T2, v006 T3 |
| C2.1 | - | v006 C11.2, v006 T2 |
| C3.1 | v005 L1 | v006 T3 |
| L5 | v002 L2 | - |
| L6 | - | - |
| T7 | - | v006 L5, v006 L6 |
| T8 | - | - |
| L9 | - | v006 L5 |
| T10 | - | v006 L9, v006 T7, v006 T8 |
| C10.1 | - | v006 T10 |
| T11 | - | v006 T10 |
| C11.1 | - | v006 T11 |
| C11.2 | - | v006 T11 |
| C11.3 | - | - |
| C11.4 | v002 T4, v002 L6–T9 | v006 T10 |
| F12 | - | - |
