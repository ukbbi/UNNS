# IAS-I v001 — Structural Identity and Access Independence

UNNS Research Collective. Review state: PENDING.

When do different access mechanisms reveal the same structure, and which properties belong to the mechanism? IAS-I treats the question exactly for integral-image grammars, with the nesting law as representative case.

## Main results

- The grammars generating one reachability order are exactly those between a least grammar and a greatest one.
- For G_k with k >= 2 no ratio is a product of others: on the integer states, the order determines the least grammar generating it.
- Adjoining a composite operation (not already a generator) to the nesting law keeps reachability (when admissible) and strictly raises the critical exponent (using the recorded analytic results of ANS-I and ANS-II).
- With multiplication on the states, reachability, the value relation, or the directed or undirected one-step relation of G_k (k >= 2) determines all of arithmetic.

## Reading order

1. `IAS-I_REPORT.md` — question, results, significance
2. `CROSSWALK.md` — the five branches and the links between them
3. `THEOREMS.md` and `PROOFS.md`
4. `GENERAL_STRUCTURAL_REGISTER.md` (`.csv`)
5. `OPEN_PROBLEMS.md`
6. `REVISIONS.md`

`IAS-I_v001.pdf` collects 1, 3 and 5 for reading (`src/build_pdf.py` rebuilds it).

## Verification

Python 3.9 or later, standard library only.

    python run_all.py          all checks (under a minute on a desktop machine)
    python run_all.py K08      checks whose identifier starts with K08

On Windows, `RUN_VERIFY.bat`. Results are written to `outputs/`. The checks are finite computations; K08 and the exponents in K15 use floating point.
