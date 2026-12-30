# Verification, MICS-I version 010

Run `python3 code/verify_v010.py` (dependencies in README.md). Fail-closed; each check prints PASS or FAIL; the run ends with `PASSED n FAILED m`.

Not rerun (stored data, read by the verifier): the ten-minute exact curvature runs of rank four in `data/gen_check_out.json`; the exhaustive block-length table `data/block_tables.json`; `data/firstlayer_r_out.json`. Frozen earlier computations (versions 001-009.1) are not rerun; their archive hashes are in PROVENANCE.md.
