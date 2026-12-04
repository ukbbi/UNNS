# IAS-I v001 — Revision record

UNNS Research Collective.

## Revision 1 — 29 November 2026

Source: UNNS Research Collective review of IAS-I v001. Four statements are made more precise before v001 is frozen. No proof argument of a theorem is replaced. Review states remain **PENDING**.

| # | Item | Review point | Change |
|---|---|---|---|
| 1 | T4 | exclude existing generators when a new ratio is added to a set-valued grammar | T4 is stated for composites of $G_2$ (not generators by T3); a remark treats $R=r_N$; C4.1 takes $R\notin G_2$ |
| 2 | T8 | distinguish transported history systems from integral-image grammars when ratios fall below one | labelled history system defined; example $\pi=(2\,5)$, $r_4\mapsto4/25$; the transport statement is one about history systems |
| 3 | C7.4 | grammar recovery from reachability uses the arithmetic coordinates of the states | stated as a hypothesis, with the short proof |
| 4 | C8.1 | separate quantities fixed by the arithmetic placement from those depending also on the grammar presentation | split into placement, presentation and consequence for $\sigma_c$; consistent with T4 |

The same wording is carried into the report, statement index, README, crosswalk and register (ISR-004, 005, 007, 008).

## Review record as received

The review reports: the check suite reproduced (18/18), checksums matched (17/17), and the central proofs of the interval theorem, the atom theorem and the arithmetic reconstruction appearing sound. Not re-audited there: the inherited analytic theorems, the pinned source hashes against the repository, and priority. The conditional results and PENDING classifications are retained.

## Files

| File | SHA-256 before | SHA-256 after |
|---|---|---|
| `PROOFS.md` | `110ecb3214f986766eeb9ecc634da29240119923f9ead21abeb882a18a4a83cf` | `5aff50dff2dcf1f2f516ae680e420d4281d3c03195cf4c903ad8263f73c84644` |
| `IAS-I_REPORT.md` | `3e52a7dba4cac203944f7420df852fcee6108ed831f24fa5e9fc33fe2bb48f19` | `758d396c4a793ad6d2d1c7f6f697043caaf001c23f86ab31fe4a49145657667f` |
| `THEOREMS.md` | `b0b8a878e9e95136d2b32869b07dc8ae6e634a7e93a7c0d8d9f44f2675fef154` | `b189d57951211bb0137f9957aeeb982558b40035b985b35cbfe154bfcf593117` |
| `README.md` | `438bdbb240ab600964cb75f3649282b33a5c9ecb383f9963cc9139154dfcb531` | `faf6f01510f28a5a2a6c8e1aa178b42af4e3c4966c78ef5aa51847b393c0f73d` |
| `CROSSWALK.md` | `4fd66782097e33627703f55f469096550f59a74c147632aaa2094400c61c7136` | `11b75123fe2117aa7f34ed5a7f5fd36e4bf3d308947e531768a3c0bd2a8d6ff1` |
| `src/build_register.py` | `b2335756e367664760618feae387995f79cf24b4bd4d2e7b043145abed5ef607` | `a2ac57c6fba5a336ebb7ae7e60b3d05aa4a03cc6ceb952affde5072642aa78ff` |
| `src/build_pdf.py` | `4763362735991516c52321cde08cb0bab1397175480de7d8235d2d2854520786` | `e6c8eb3047d4981486bf3ecc22d15c49a5bfdbc7ad2af908b714520cd24e3683` |
| `GENERAL_STRUCTURAL_REGISTER.md` | `79e9fe84644e5a669a1ac18a2ec507b60b4f51c1439d9f81c441fd53dd494ca4` | `8b103a19bab9e23cd6672aaf2a25754531dd58a7a1f289d529532c2c96b718ed` |
| `GENERAL_STRUCTURAL_REGISTER.csv` | `6622b4dec457a329ed04d6abe1a89c091dedc5fc003ddf7d8d9b70afb982fab5` | `f3c52a3e93a64206ce99a51ce7fb619f2c0b84b3b1aec7876a39304d4b1110d9` |
| `IAS-I_v001.pdf` | `c3d94e03006fb343fab5583c4b3418070f902d5c401742b5e20cbe33483e4a41` | `0b72df5664f976c092b6e13db96f29c2951a4b30af8fd921e10e474f25a51611` |

`src/build_pdf.py` was changed so that table column widths follow the number of columns of each table. Mathematical check code (`tests/checks.py`, `src/core.py`) is unchanged; the suite was rerun after the revision (18/18 PASS).

## Revision 2 — 4 December 2026

Source: preparation of the folder for placement on GitHub. Display of mathematics only; no statement, proof or check is changed. Review states remain **PENDING**.

| # | Item | Reason | Change |
|---|---|---|---|
| 1 | `CROSSWALK.md`, section 1 | a vertical bar inside mathematics in a table cell splits the cell when the file is displayed on GitHub | the word-length bars in the series entry are written with `\lvert` and `\rvert`; same meaning |

### Files

| File | SHA-256 before | SHA-256 after |
|---|---|---|
| `CROSSWALK.md` | `11b75123fe2117aa7f34ed5a7f5fd36e4bf3d308947e531768a3c0bd2a8d6ff1` | `b03ae628a84ecfbbbd65c381c0fba091cff669c1cef8ec457c4f47ac95e7dd38` |

Files not listed are unchanged.
