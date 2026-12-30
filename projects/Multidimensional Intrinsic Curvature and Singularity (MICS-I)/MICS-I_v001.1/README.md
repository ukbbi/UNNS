# Multidimensional Intrinsic Curvature and Singularity (MICS-I), version 001.1

UNNS Research Collective, 28 December 2026.

Curvature of the Fisher-Rao manifolds of finite step laws in rank three and higher.

## Contents
- `mics_i_v001_1.pdf`, `mics_i_v001_1.tex`: the research record.
- `figures/`: the eight figures of the record.
- `REVIEW_v001.md`: the review of version 001 and what was changed.
- `THEOREM_REGISTER.md`: the statements, their hypotheses and their basis.
- `code/`: the check script, a separate cross-check, their results, the run log and the figure generator.
- `SHA256SUMS.txt`: checksums.

## Reproducing
From `code/`:

    python3 verify_mics_i_v001_1.py     # about five minutes on two cores
    python3 crosscheck_mics_i_v001_1.py # under a minute
    python3 make_figures.py

Python 3 with numpy, scipy, mpmath and matplotlib. The record compiles with `latexmk -pdf mics_i_v001_1.tex`.

## Sources
Monographs "Generative Connection and Curvature" 1.0 and "The Arithmetic of Singularity" 1.0, and the records
ASCI-I 001-015.1, repository `ukbbi/UNNS`, commit `6881a402caceb170ca6578a401e658daf713c755`.
The frozen releases were read only; their own checks were NOT_RERUN.
