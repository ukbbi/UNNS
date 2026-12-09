# ICA-I v005 — Intrinsic Arithmetic Synchronization and Odd-Core Architecture

UNNS Research Collective. Concluding release of the quadratic Gaussian investigation of ICA-I. Releases v001–v004 are **Frozen** and unchanged (checksums verified by X01); corrections to them are in CORRECTIONS.md.

## Headline
Elementary recurrence isolates the dyadic prime: a nesting edge lies on a 3-cycle exactly when it preserves the odd core (T57). Components assemble into an odd-core quotient with an exact transition law, a finite adjacency certificate and activation thresholds (T58, T59, T63, T64). General Gaussian multiplication is equivalent to recognising when two edges carry the same transformation (T60); that recognition is impossible in first-order logic (T61), available for the triangular edges in FO+TC (T65(a)), and open for the rest. Orientation comparison inside a component is FO+DTC-definable (T62).

## Layout
| path | content |
|---|---|
| `THEOREMS.md`, `RESULTS.md`, `OPEN_PROBLEMS.md`, `DEPENDENCIES.md`, `CORRECTIONS.md` | release documents |
| `proofs/P17–P21` | recurrence and the odd core; quotient; synchronisation; first-order obstruction; component-relative orientation |
| `src/quotient.py` | odd-core quotient engine (labels, certificate, thresholds) |
| `src/verify.py` | independent verifier X01–X11 (no shared code with the engine) |
| `src/make_outputs.py` | tables and figure F8 |
| `tests/test_v005.py` | unit tests |
| `outputs/`, `figures/`, `review/` | tables, quotient figure, referee notes |
| `VERIFY_REPORT.md`, `CHECKSUMS.sha256`, `RUN_VERIFY.bat` | verification |

## Run
`python src/verify.py` (full, about 20 s) or `python src/verify.py --quick`; on Windows `RUN_VERIFY.bat`.
