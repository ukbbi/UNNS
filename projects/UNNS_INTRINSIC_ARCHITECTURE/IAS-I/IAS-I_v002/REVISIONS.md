# IAS-I v002 — Revision record

UNNS Research Collective.

## Revision 1 — 29 November 2026

Source: UNNS Research Collective review of IAS-I v002. Two verification refinements are made before v002 is frozen. No statement or proof is changed. Review states remain **PENDING**.

| # | Item | Review point | Change |
|---|---|---|---|
| 1 | K13 | the count of individually distinguished vertices should be asserted, not only printed | K13 now asserts 1,448 states in the ball, 1,306 individually distinguished, 64 of them at most 100, including 1–10 |
| 2 | K13 | boundary vertices carry degree information from outside the radius-five induced neighbourhood | the certificate is described as rigidity under refinement using ambient degrees (check, report, statement index, OP4, crosswalk, register ISR-011 and ISR-015) |

The refinements do not affect T9, whose proof does not use K13.

## Review record as received

The review reports: the central rigidity argument of T9 coherent, with no fatal gap found in L2, L3, L7, L8 and T9; T9 independent of Conjecture C; v001 T1, T3 and T4 sound; checksums matched (34/34) and both check suites reproduced (18/18 and 15/15). Not rerun there: the compiled search for Conjecture C to 3,000,000, the inherited analytic theorems and a priority search.

The corollary proposed in the review (pointwise first-order definability) is treated in IAS-I v003. The statements of v002 about Conjecture C record the state of knowledge of v002 and are left unchanged.

## Files

| File | SHA-256 before | SHA-256 after |
|---|---|---|
| `tests/checks.py` | `c927fbcae22833c055ec9c64e7982be216eea0911c2dee73bb0c6b97bcc48bee` | `00910fe69bb8285830e7ddebade5606fd7c952c4ac7667fed6d2d956703082c3` |
| `IAS-I_REPORT.md` | `cce2e7163a5e82146d9e9faa130cdd7b91df4e3f2d2bb9d0a15b04b5b2c7d318` | `d82c31d9b519eb212edafbed4bd0535e43298e30c6afb51130a55b4617375e8f` |
| `THEOREMS.md` | `632acb0920bcd0efdcf515b774181d673e59409f26337da4563777ea19f1dd41` | `a9d4a303316f538deb0c55ca3ef6114cd0e905f756dcdd9e90f38ae96b6c069d` |
| `OPEN_PROBLEMS.md` | `75dd8a9ddcad7d02847eb79d34daa1ee51cd6a215fedc45a39cbdb1a49a9ca42` | `99a2410144f83684b7ab39dd303b005bde7d5dfb61d65ea014ba552c23ea8d2e` |
| `CROSSWALK.md` | `49760ea94f8f462aa92aca71f48569ed7b7999f663371e05679c1aba67f8f9ce` | `f2c1495dddc40fd6a26a2350f384e794d57e7d70ed9e9b91363108228e0525ae` |
| `README.md` | `1d56607a5b7fef20474eb5a218d0bd59fd9e23b399e42434fcc868565295b3c8` | `a23a17ca4bc11efddfbd5acc396753fd97326df4c6b8b02ad261c7cfa575de9c` |
| `src/build_register.py` | `962fe0adf318f06f647ccb5440c89146f3769086324564017117d31607987539` | `e2b2479224aac5335b064da66078ff0f2d8d0bc7fb032f64d9cb01941d125288` |
| `GENERAL_STRUCTURAL_REGISTER.md` | `1d1ee8524e257b4b20bf4127a65d4c3f1267d3a3276c3fb33d2ee22c3b092724` | `6252ad2cc7532586ac35ef8688374fc9645e985da02dbbd11e10b708bb9f174c` |
| `GENERAL_STRUCTURAL_REGISTER.csv` | `d82f98050173edeed470d4b75508992f7b0378b1d2aae9a875be688a107b0836` | `ab2837277d8fa0033d4db0e801c1b37b8e7d77b83e6e9db1b80f5d776886a33c` |
| `IAS-I_v002.pdf` | `3d0226dc290ffe12eb95850a0c65174785d968becd62241e26fcf203b8e0ee0a` | `c532e1559b68b4b221dedcc710019ceac31244ba0f680131559c7d155f0bd47c` |

Files not listed are unchanged, except for the regenerated `outputs/CHECKS.json` and `outputs/CHECKS.txt`. The suite was rerun after the revision (15/15 PASS).

## Revision 2 — 4 December 2026

Source: preparation of the folder for placement on GitHub. Display of mathematics only; no statement, proof or check is changed. Review states remain **PENDING**.

| # | Item | Reason | Change |
|---|---|---|---|
| 1 | `PROOFS.md`, degrees | the symbol `\#` inside mathematics is not accepted by the GitHub renderer (error: macro parameter character #) | the count of labels in the degree formula is written with `\operatorname{card}`; same meaning |

### Files

| File | SHA-256 before | SHA-256 after |
|---|---|---|
| `PROOFS.md` | `208ece823513e866b588b485e34a5085ee73fe2ad1df4f33363fc8788035c995` | `8d2a8e190e7707d8caa48e81770d41776eeafb126fe43d6990c035d03c1c81e1` |
| `IAS-I_v002.pdf` | `c532e1559b68b4b221dedcc710019ceac31244ba0f680131559c7d155f0bd47c` | `5c1e48467375ad3f5a163f38371ab7aba9aee16225f0efad9a63aaa25d8ee6e2` |

Files not listed are unchanged.
