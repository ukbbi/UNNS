# IAS-I v005 — Structural Identity and Information Geometry

UNNS Research Collective. Review state: PENDING.

Observation, reconstruction and representation independence: how complex is the identity of an element, what does finite observation preserve, and which resources reconstruct it?

## Main results

- In every G_k the state 1 is defined by a universal infinitary formula and every other state at level Sigma_2 and Pi_2, and no lower; Scott complexity exactly d-Sigma_2.
- G_2 attains these levels by finite formulas; G_k, k >= 3, by none.
- In rigid locally finite structures the minimal elements of the self-embedding order are exactly those with a universal infinitary definition.
- Observationally null rescalings of G_k are characterised; definable maps in distributed structures are Lipschitz.
- A definable origin and step give arithmetic through transitive closure on pairs; one two-sided Fibonacci word has no first-order definable position and every position definable with that closure.

## Reading order

1. `IAS-I_REPORT.md` — question, results, significance
2. `THEOREMS.md` and `PROOFS.md`
3. `CONNECTIONS.md` — relations to the rest of the programme
4. `CROSSWALK.md`
5. `GENERAL_STRUCTURAL_REGISTER.md` (`.csv`)
6. `OPEN_PROBLEMS.md`

`IAS-I_v005.pdf` collects 1, 2, 3 and 6 for reading (`src/build_pdf.py` rebuilds it).

## Verification

Python 3.9 or later, standard library only.

    python run_all.py          all checks (under a minute on a desktop machine)
    python run_all.py K05      checks whose identifier starts with K05

On Windows, `RUN_VERIFY.bat`. Results are written to `outputs/`. The checks are finite computations.

## Inputs

Inherited results of IAS-I v001–v004 are listed in `PROOFS.md`, §0. Cited files of other investigations (UNNS-SCALE, Intrinsic–Selected Hierarchy, U4, Generative Information Geometry) are pinned in `../SOURCES.md`; they were read and their inherited verification not re-run.
