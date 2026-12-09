# ICA-I v002 — Intrinsic reconstruction of Gaussian arithmetic

Research programme: Intrinsic Complex Architecture of the UNNS Substrate
UNNS Research Collective

Release v001 is preserved unchanged. This release studies which parts of Gaussian arithmetic are recovered by finite relational formulas.

- `RESULTS.md`, `THEOREMS.md`, `OPEN_PROBLEMS.md`, `VERIFY_REPORT.md`
- `proofs/` — P06 3-cycles and reconstruction; P07 exact inequalities and the precise T13
- `src/` — engine (`gaussian.py`, `nesting.py` as in v001; `cycles.py`) and the independent verifier `verify.py`
- `tests/`, `outputs/`, `figures/`

## Reproduce

Python 3.8 or later, standard library only (`src/make_figures.py` needs matplotlib).

```
python tests/test_cycles.py
python src/verify.py
```

On Windows: `RUN_VERIFY.bat`.
