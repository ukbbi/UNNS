# ICA-I v004 — Intrinsic Symmetry, Complex Orientation and Logical Accessibility

UNNS Research Collective. Part of the ICA-I programme. Releases ICA-I v001, v002 and v003 are **Frozen** and unchanged (checksums verified by X01); corrections to them are in CORRECTIONS.md.

## Headline
The triangular component has exactly eight symmetries (T46) and the triangular graph an unrestricted wreath product (T47). Paired nesting histories separate two intrinsic orientations that no local step connects (T51, T52); a named reference pair selects one and recovers oriented multiplication by $i$ and by $1\pm i$ in transitive-closure logic (T53, T54), while first-order logic cannot, even with finitely many parameters (T48, T49). Same-component membership is deterministic-transitive-closure definable (T55); fixed valuation classes have formulas of logarithmic quantifier rank (T56).

## Layout
| path | content |
|---|---|
| `THEOREMS.md`, `RESULTS.md`, `OPEN_PROBLEMS.md`, `DEPENDENCIES.md`, `CORRECTIONS.md` | release documents |
| `proofs/P12–P16` | component symmetry; parameter locality; orientation; deterministic recovery; formula complexity |
| `src/component.py`, `orientation.py`, `formulas.py` | component model, pair architecture, formula syntax and rank |
| `src/verify.py` | independent verifier X01–X13 (no shared code with the engine) |
| `src/make_outputs.py` | tables and figure F7 |
| `tests/test_v004.py` | unit tests |
| `outputs/`, `figures/`, `review/` | tables, orientation figure, referee notes |
| `VERIFY_REPORT.md`, `CHECKSUMS.sha256`, `RUN_VERIFY.bat` | verification |

## Run
`python src/verify.py` (full, about one minute) or `python src/verify.py --quick`; on Windows `RUN_VERIFY.bat`. Reference domains: nonzero Gaussian integers of norm $\le1000$ (3,148 states) as in v003; pair architecture bounded by norm $10^5$.
