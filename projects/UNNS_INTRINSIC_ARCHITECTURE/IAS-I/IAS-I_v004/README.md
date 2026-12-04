# IAS-I v004 — Global Structural Accessibility

UNNS Research Collective. Review state: PENDING.

Unbounded reachability, relational reconstruction and cross-domain invariance: where in an architecture is mathematical information held, and which resources recover it?

## Main results

- Over the covering relation of G_2, first-order logic with deterministic transitive closure on pairs defines exactly the arithmetical relations.
- A connected, locally finite, rigid structure has every element definable or none; in both cases distinct elements differ at a finite radius.
- G_2 is of the first kind, G_k for k >= 3 of the second.
- No first-order formula over covers orders an infinite set of states.
- Both kinds occur for symbolic words; common refinement in atomic commutative cancellative monoids without non-trivial units forces interchangeable atoms.

## Reading order

1. `IAS-I_REPORT.md` — question, results, significance
2. `THEOREMS.md` and `PROOFS.md`
3. `CROSSWALK.md`
4. `GENERAL_STRUCTURAL_REGISTER.md` (`.csv`)
5. `OPEN_PROBLEMS.md`

`IAS-I_v004.pdf` collects 1, 2 and 5 for reading (`src/build_pdf.py` rebuilds it).

## Verification

Python 3.9 or later, standard library only.

    python run_all.py          all checks (under a minute on a desktop machine)
    python run_all.py K05      checks whose identifier starts with K05

On Windows, `RUN_VERIFY.bat`. Results are written to `outputs/`. The checks are finite computations.

## Inputs

The general theorems on finite neighbourhoods, definable orders, monoids and words are self-contained apart from classical results. The statements on G_k use results of v001, v002 and v003, listed in `PROOFS.md`, §0. One file of the Common Refinement investigation is cited for the refinement property (`../SOURCES.md`, key CR); it was read and its inherited verification not re-run.
