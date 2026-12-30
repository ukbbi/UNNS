# Verification, MICS-I version 009

`python3 code/verify_v009.py` (about four minutes) recomputes in exact arithmetic the checks listed in the record, Section "Provenance and verification", and prints PASSED/FAILED counts; the exit status is 1 unless every check passes. The log of the delivered run is `data/verify_v009.log`.

Not rerun by the verifier: the 300-start and 60-start searches for the twenty-vertex type (about 30 and 6 minutes; logs and residuals are stored), the 60 random pyramids (stored), the rank-four exponent runs of `run4.py` beyond the three small cases.
