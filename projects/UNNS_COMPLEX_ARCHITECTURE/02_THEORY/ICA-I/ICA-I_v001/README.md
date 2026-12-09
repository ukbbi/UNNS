# ICA-I v001 — Complex Nesting and the Emergence of Intrinsic Order

Research programme: Intrinsic Complex Architecture of the UNNS Substrate
UNNS Research Collective

Elementary nesting $z \perp_k N = z (N+1)^k / N^{k-1}$ on integer, Gaussian and complex states.

- `RESULTS.md` — principal results and acceptance checklist
- `THEOREMS.md` — theorem register with status classes
- `OPEN_PROBLEMS.md`
- `VERIFY_REPORT.md`
- `proofs/` — P01 foundations, P02 accessibility, P03 degrees and information, P04 rigidity and definability, P05 regimes
- `src/` — exact-arithmetic engine (integer pairs only) and the independent verifier `verify.py`
- `tests/`, `outputs/`, `figures/`

## Reproduce

Python 3.8 or later, standard library only (`src/make_figures.py` additionally needs matplotlib).

```
python tests/test_engine.py
python src/verify.py            # full ranges
python src/make_outputs.py      # regenerate tables
```

On Windows: `RUN_VERIFY.bat`.

Floating point never decides admissibility. It appears only in the evaluation of the size inequalities (check V12) and in one test of the intermediate-norm bound.
