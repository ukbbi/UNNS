# IAS-I v006 — Intrinsic Self-Embeddings and Structural Scale

UNNS Research Collective. Review state: PENDING.

Are the scale copies $x\mapsto cx$ the only ways in which the architecture sits inside itself?

## Main results

- A self-embedding f is the scaling by f(1) exactly when its image lies in f(1)Z.
- Not every self-embedding is a scaling, for any k >= 2. For k = 2 an example is 1 -> 5, x -> 9x.
- In G_2 a self-embedding that preserves one step x -> 4x (x >= 2) is a scaling on all states x >= 2; these maps are classified exactly.
- For k >= 3 there are continuum many self-embeddings, and the embedding order is not divisibility: 3 is taken to 25 in G_3.
- The monoid of all self-embeddings is left cancellative, not right cancellative and not commutative (every k >= 2); for k >= 3 the images of 1 and of all non-leaf states do not determine the map.
- Open for k = 2: whether some self-embedding preserves no step x -> 4x.

## Reading order

1. `IAS-I_REPORT.md` — question, results, significance
2. `THEOREMS.md` and `PROOFS.md`
3. `CONNECTIONS.md` — relations to the rest of the programme
4. `CROSSWALK.md`
5. `GENERAL_STRUCTURAL_REGISTER.md` (`.csv`)
6. `OPEN_PROBLEMS.md`

`IAS-I_v006.pdf` collects 1, 2, 3 and 6 for reading (`src/build_pdf.py` rebuilds it).

## Verification

Python 3.9 or later, standard library only.

    python run_all.py          all checks (one to two minutes on a desktop machine)
    python run_all.py K05      checks whose identifier starts with K05

On Windows, `RUN_VERIFY.bat`. Results are written to `outputs/`; the table of finite exclusions is `outputs/EXCLUSIONS.json`. The checks are finite computations.

## Inputs

Inherited results of IAS-I v001, v002 and v005 are listed in `PROOFS.md`, §0. The scale-copy theorem of UNNS-SCALE is pinned in `../SOURCES.md`; it was read and its inherited verification not re-run.
