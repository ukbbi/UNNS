# ICA-I v003 — Uniform Intrinsic Gaussian Arithmetic

UNNS Research Collective. Part of the ICA-I programme (Intrinsic Complex Architecture of the UNNS Substrate, Gaussian-integer nesting). Releases ICA-I v001 and ICA-I v002 are **Frozen** and unchanged (checksums verified by X10); corrections to them are recorded in CORRECTIONS.md.

## Headline
The nesting graph $G_2$ of $\mathbb Z[i]\setminus\{0\}$ determines, by first-order formulas that read the graph only, the maps $x\mapsto4x,2x,-x,-2x$, the pair $\{(1\pm i)x\}$, the pair $\{\pm ix\}$, the associates, and each fixed valuation class $v_{1+i}=n$ (T29–T35). The triangular subgraph splits into isomorphic dyadic components, one per odd core (T36–T37). First-order logic cannot express divisibility, multiplication, addition, uniform valuation comparison or same-component membership (T38–T42, E01); transitive closure recovers the last (T43) and deterministic transitive closure the valuation comparison (T44).

## Layout
| path | content |
|---|---|
| `THEOREMS.md` | register T29–T44, E01–E02, C04–C06 |
| `RESULTS.md`, `OPEN_PROBLEMS.md`, `DEPENDENCIES.md`, `CORRECTIONS.md` | release documents |
| `proofs/P08–P11` | proofs |
| `src/relational.py` | graph-only formulas (successor/predecessor lookups only) |
| `src/dyadic.py`, `src/translate.py`, `src/make_outputs.py` | components, distance evidence, tables |
| `src/verify.py` | independent verifier (X01–X10); no shared code with the engine |
| `tests/test_relational.py` | unit tests |
| `outputs/`, `figures/` | tables and the component diagram (F6) |
| `review/` | referee notes |
| `VERIFY_REPORT.md`, `CHECKSUMS.sha256`, `RUN_VERIFY.bat` | verification |

## Run
`python src/verify.py` (full, about 25 s) or `python src/verify.py --quick`; on Windows `RUN_VERIFY.bat`. Reference baseline: all 3,148 nonzero Gaussian integers of norm $\le1000$.
