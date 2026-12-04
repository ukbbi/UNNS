# IAS-I v002 — Intrinsic Reconstruction of Arithmetic

UNNS Research Collective. Review state: PENDING.

Arithmetic identity without arithmetic coordinates: how much of the integers is fixed by the bare reachability order of the nesting law and its relatives G_k?

## Main results

- For every k >= 2 the bare reachability order has no non-identity automorphism: it fixes each state's integer, the grammar and the arithmetic.
- The orders for different k are non-isomorphic; for k = 1 the automorphisms are all permutations of the primes.
- The two-sided closure of the single steps relates all integers for every k >= 2.
- Addition and multiplication are definable in second-order logic over the order; first-order definability is open.

## Reading order

1. `IAS-I_REPORT.md` — question, results, significance
2. `THEOREMS.md` and `PROOFS.md`
3. `CROSSWALK.md`
4. `GENERAL_STRUCTURAL_REGISTER.md` (`.csv`)
5. `OPEN_PROBLEMS.md`
6. `REVISIONS.md` — revision record

`IAS-I_v002.pdf` collects 1, 2 and 5 for reading (`src/build_pdf.py` rebuilds it).

## Verification

Python 3.9 or later, standard library only.

    python run_all.py          all checks (about a minute on a desktop machine)
    python run_all.py K10      checks whose identifier starts with K10

On Windows, `RUN_VERIFY.bat`. Results are written to `outputs/`. The checks are finite computations.

The compiled search recorded in `outputs/CONJECTURE_C.txt` is optional:

    g++ -O2 -std=c++17 src/conjecture_c.cpp -o conjecture_c
    ./conjecture_c 3000000

The only inherited mathematical input is the atom theorem of v001 (T3, C3.1). The frozen repository releases are not used by the proofs.
