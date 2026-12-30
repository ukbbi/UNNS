# Verification, MICS-I version 011

Run `python3 code/verify_v011.py` (dependencies in README.md). Fail-closed (52 checks, all pass in the delivered package, about 45 seconds); each check prints PASS or FAIL; the run ends with `PASSED n FAILED m` and a nonzero exit code on any failure.

Not rerun (stored data, read by the verifier): the rank-three data `data/rank3_basis_plus.json` (except d = (1,1,1)); the long first-layer series `data/layer_scaling.json`; `data/comp_checks.json` (square convolutions and dichotomy are recomputed; the file stores the results). The A1 x A2 rank-four product is not run (status NOT_RERUN, not used). Frozen earlier computations (versions 001-010) are not rerun; their archive hashes are in PROVENANCE.md.
