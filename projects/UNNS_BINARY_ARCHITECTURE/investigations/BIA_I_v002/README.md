# BIA-I v002 — Local-field nesting, ramification and universal accessibility

Second research release of UNNS_BINARY_ARCHITECTURE. v001 completed the nesting
relation 2-adically. v002 completes it over the ring of integers O of every
non-archimedean local field of characteristic 0 and asks what the completed
architecture depends on.

Answer: the completed measure is (q^2+1)/(2(q+1)^2) when the residue field size q
is odd. In residue characteristic 2 it is an explicit function of q and of the
ramification index e of 2, increasing in e. Binary exceptionalism comes from the
coincidence of the critical labels +1 and -1 modulo π. In every O, any two nonzero
states are joined by a path of length 2 that avoids 0.

Run with Python 3.10+ from this folder (run_bia2.py needs numpy; the verifier uses
the standard library only and reads the sibling BIA_I_v001 folder):

    python scripts/run_bia2.py
    python scripts/verify_bia2.py

Or double-click RUN_BIA.bat on Windows.

## Fixed scope

- Map Phi(m, N) = (mN, m(N+1)^2) on O × O; Ē_O = Phi(O × O).
- Rings computed: Z_2, Z_3, Z_5, Z_7, Z_2[i], Z_2[√2], Z_2[ω] (q = 4, unramified),
  Z_2[∛2] (e = 3). Finite quotients Z[α]/(p^k), enumerated exhaustively.
- Measures are proved (BIA-11 to BIA-13). Residue images are exact upper bounds,
  not estimates.

## Files

- REGISTER.md — BIA-10 to BIA-15 with proofs; open problems.
- CORRECTIONS.md — wording correction to v001 BIA-06.
- scripts/bia2_common.py — closed forms, odd-p criterion, ring table.
- scripts/run_bia2.py — residue images, criterion soundness, accessibility paths.
- scripts/verify_bia2.py — V1–V8.
- results/residue_images_local_fields.csv, results/closed_form_measures.csv,
  results/summary.json, results/verification.json.
- reports/RESULTS.md — tables.
- MANIFEST.json — SHA-256 of every file.
