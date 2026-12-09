# ICA-I v001 — Verification report

UNNS Research Collective

Mode: full. Python 3.10.12. 13 checks, 0 failed, 32.5 s.

`src/verify.py` shares no code with the research engine.

| Check | Status | Range or detail |
|---|---|---|
| V01 admissibility | PASS | N(z)<=40, N(N)<=60 |
| V02 baseline examples | PASS | (3+4i) nest (2+i) = 10+20i |
| V03 degree formulas k=2 | PASS | N(z)<=300 |
| V04 unit history 1->i | PASS | k=2..20, length 2k-1 |
| V05 shortest recurrence = 3 | PASS | N(z)<=400 |
| V13 two-cycle finite case | PASS | only a=0 gives a square (no admissible labels) |
| V06 unit normalisation | PASS | all four units |
| V07 (1+i)w uniqueness | PASS | N(w)<=2000 |
| V08 norm-5 certificate | PASS | 64 forced vertices |
| V09 common predecessor | PASS | N(w)<10000, 4008 representatives, 0 exceptions |
| V10 common successor | PASS | N(w)<90000, 35589 representatives, 0 exceptions |
| V11 uniqueness, unreduced | PASS | all non-units N(w)<=2500 |
| V12 threshold inequalities | PASS | R0=100, R1=300 |

Engine tests (`tests/test_engine.py`): 9 run, 9 passed.

## Proof review

UNNS Research Collective review of T07, T08, T14–T18 and the verifier. Repairs incorporated before this release: the units are marked in the finite structures of the König argument (T18); the definable sets of the elementary graph are stated separately for first-order and infinitary logic (P03); the unit-rotation lengths are given explicitly (T08); the verifier guards the range of its divisor table and includes the finite case of T09.

## Dependence on computation

T09 uses V13; T15 uses V09; T16 uses V10; T17 uses V08–V10 through T15 and T16; T18 rests on T17. T04 and T05 use the IAS-I theorems cited in `SOURCES.md`, which are not re-verified here (NOT_RERUN).
