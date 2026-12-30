# MICS-I v006 — Integer regularity and critical-cone obstruction
UNNS Research Collective | 29 December 2026

**Typesetting-corrected release.** The v006 mathematical results and computational inputs/outputs are unchanged. The original release PDF contained an encoding/rendering fault; use this corrected record.

A new research version of Multidimensional Intrinsic Curvature and Singularity. The integer label grammar remains the object of the realizability investigation; the rational extension of v005 is a comparison, not a replacement.

## Results
- All 64 non-pyramidal rank-four extensions from the selected v005 family are excluded from k=4 at all fixed positive weights. The 52 formerly unclassified members are completely resolved. Counts: 42 absent raw support; 22 unique-support direction certificates, of which 32 and 20 respectively are new members. These are the selected maximal extensions, not all rank-four alphabets or all their subalphabets.
- Global fixed-ratio finite-orbit theorem; exhaustive O(sqrt(a)) arithmetic enumeration for a reduced ratio a/b. Fixed-ratio integer simplex-prism rank capacity is finite. The 4/3 integer orbit is exactly (1,3), whereas v005 attains all finite ranks rationally with this ratio.
- Complete N=15000 exact integer parallelogram census: five solutions among 112,507,500 products. Their ten side ratios have exactly two integer pairs globally.
- Exact quotient-plane classification of all integer rank-three alphabets through N=15000 that contain any parallelogram: every one is singular for all positive weights. The unique non-pyramidal exception to single-label extension is {3,7,32,98,162,1792}, with positive curvature growth.
- Face-curvature inheritance in every codimension; consequently no quadrilateral two-face for regular integer rank>=3 with N<=15000, and no pentagonal two-face at any height. A dependent regular simple rank-r polytope in the stated height range must have at least r+9 labels. This is necessary, not a construction; the general non-simple and unbounded-height questions remain open.
- Finite smooth-pool ratio screen with primes <=47, both consecutive smooth integers <=10^13: 1502 labels, 1,127,251 pair ratios, four double groups, zero triple groups.

## Contents
- `mics_i_v006.pdf`, `.tex`, `.html` and `record.txt` — the shared-source research record. The corrected PDF uses STIX vector math via Matplotlib and PyMuPDF, not a LaTeX compilation. The HTML embeds vector formula images and needs no web connection. The LaTeX source is supplied for a local build.
- `THEOREM_REGISTER.md`, `ASSESSMENT_v006.md`, `VERIFICATION.md`, `PROVENANCE.md`.
- `code/` — frozen reference inputs, exact algorithms, candidate and certificate outputs, verification script. `figures/` — eight figures, vector PDF and PNG.
- `SHA256SUMS.txt` — hashes for every delivered file except the manifest itself.

## Reproduce
Python 3 with numpy, scipy (older reference modules), matplotlib, PyMuPDF. From package root:

    python code/verify_v006.py
    python code/ratio_orbits.py
    python code/regular_extensions.py
    python code/regular_rank3.py
    python code/ratio_pool47.py
    python code/face_limit.py
    python code/par_census.py 15000 --output code/par_census_15000.json
    python code/ray_screen.py
    python build_figures.py  # optional: regenerate the eight figures
    python build_record.py   # rebuild PDF, LaTeX and HTML

`verify_v006.py` regenerates the 64-extension universe, recomputes all raw candidate sets, independently verifies unique-support terms with rational cofactors, checks the exact quotient partition and runs the small census and ratio-orbit controls. The large-ray script is the discovery method for the three largest flats; the certificate replay is sufficient for their exclusion and does not require full ray enumeration. The big exact modulus census allocates about 900 MB of temporary packed storage; use the existing certificate JSON if repeating that census is unnecessary. Verification does not rerun the original full rank-two and rank-three corpora, nor the earlier full version suites. Source v005 extracted manifest was verified.

Frozen earlier releases are unchanged. The active work package is separate; nothing is pushed to the repository.
