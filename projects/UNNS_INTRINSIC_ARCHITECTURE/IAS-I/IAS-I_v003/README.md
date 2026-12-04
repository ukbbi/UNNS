# IAS-I v003 — Relational Definability and Arithmetic Reconstruction

UNNS Research Collective. Review state: PENDING.

From structural rigidity to formal expressibility: what can a first-order formula describe, when all it may use is the reachability order of the nesting law and its relatives G_k?

## Main results

- In G_2 the largest label never takes part in a coincidence with an intermediate label (the former Conjecture C).
- The maps x -> 4x, x -> (x+1)^2 and x -> 2x+1 are first-order definable from the covering relation of G_2.
- Every positive integer is first-order definable in the order of G_2, which is therefore the prime model of its theory.
- The covering relation of G_k cannot define multiplication; for k >= 3 it defines no state at all.

## Reading order

1. `IAS-I_REPORT.md` — question, results, significance
2. `THEOREMS.md` and `PROOFS.md`
3. `CROSSWALK.md`
4. `GENERAL_STRUCTURAL_REGISTER.md` (`.csv`)
5. `OPEN_PROBLEMS.md`

`IAS-I_v003.pdf` collects 1, 2 and 5 for reading (`src/build_pdf.py` rebuilds it).

## Verification

Python 3.9 or later, standard library only.

    python run_all.py          all checks (about a minute on a desktop machine)
    python run_all.py K03      checks whose identifier starts with K03

On Windows, `RUN_VERIFY.bat`. Results are written to `outputs/`. The checks are finite computations.

The larger search recorded in `outputs/TOPLABEL.txt` is optional:

    python src/top_label_search.py 3 10000000
    python src/top_label_search.py 4 100000000
    python src/top_label_search.py 5 100000000

## Inputs

The proof of the coincidence theorem is self-contained. Other results use, as stated in `PROOFS.md`, the atom and addition theorems of v001 and the connectivity and rigidity theorems of v002. The frozen repository releases are not used.
