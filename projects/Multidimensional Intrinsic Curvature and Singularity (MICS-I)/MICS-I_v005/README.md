# MICS-I v005 — Intrinsic regularity and critical multiplicity
UNNS Research Collective, 29 December 2026.

## Results
- Proved: the rational label grammar realizes a triangular prism and, in every rank r >= 2, a dependent simplex prism of 2r labels, all positive weights regular. Unit weights give the product metric. This is an all-rank construction within the existing rational extension.
- Proved: k=4 is impossible for six distinct rank-four points with one relation; a rank-four intrinsic counterexample requires >=7 labels.
- Proved: rank-three integer critical pair (2,3) requires an independent square-product quadruple.
- Exact certificates: all 671 stored-corpus rank-three subalphabets and seven new-prime non-pyramidal rank-three flats excluded for (2,3). Twelve of 64 generated non-pyramidal rank-four flats excluded for k=4; the remaining 52 were not classified.
- Exact integer screen: 345 smooth labels through prime 29 (smooth-pair bound 10^13), 59,340 ratios, none with three matching pairs. This is not a general impossibility proof.
- All 300 earlier rank-four sample cases reverified against the corrected one-relation method. 231/61/8 cases for k=1/2/3; q_min=91/90, q_max=7/4.

## Contents
- `mics_i_v005.pdf`, `.tex`, `.html` — record, generated from `record.txt`; TeX source is provided but not compiled locally. The PDF was rendered independently via PyMuPDF.
- `THEOREM_REGISTER.md` — statements, origin and scope.
- `ASSESSMENT_v005.md` — research decisions and next frontier.
- `code/` — exact routines, frozen input datasets, certificate output.
- `figures/` — vector PDF and PNG figures.
- `build_record.py` — shared source renderer (Python, PyMuPDF, matplotlib, numpy).
- `SHA256SUMS.txt` — all package files except manifest itself.

## Reproduction
Python 3, numpy, scipy; exact calculations use rational arithmetic. From package root:

    python code/rational_ladder.py
    python code/verify_v005.py
    python build_record.py

The fresh-prime ladder is checked through rank 6. In the script, `null` threshold means infinity (bounded). `verify_v005.py` includes exact direction certificates and a necessary-support filter. No candidate is excluded by timeout; the stored maximal-flat corpus is not independently regenerated. The finite search is not complete beyond the expressly enumerated sets. Older releases v001–v004.1 are unchanged; earlier full suites NOT_RERUN. Nothing was pushed to GitHub.
