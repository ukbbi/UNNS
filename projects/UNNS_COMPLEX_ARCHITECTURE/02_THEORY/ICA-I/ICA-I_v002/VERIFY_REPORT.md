# ICA-I v002 — Verification report

UNNS Research Collective

Mode: full. Python 3.10.12. 7 checks, 0 failed, 45.1 s.

`src/verify.py` shares no code with the research engine (`cycles.py`).

| Check | Status | Range or detail |
|---|---|---|
| W01 ratio triples | PASS | labels N with N(N+1)<=40 (norm of N+1): 3 multisets |
| W02 cycle counts 3,5,8,9 | PASS | N(x)<=400, 0 exceptions |
| W03 divisibility by 1+i, 2, 4 | PASS | N(x)<=400 |
| W04 recovery of 2x, 4x, -2x | PASS | 1176 states with v<=3, N(x)<=400 |
| W05 every cycle edge is one of five ratios | PASS | ratios 2, 4, -1/2, (1+-i)/2 |
| W06 T15 exact inequalities | PASS | kappa<=3s, K<=6.4s, 2K(K+1)<=94.72 s^2<R, s=(R/100)^(1/7) |
| W07 T16 exact inequalities | PASS | R>=300: five exact steps (see P07) |

Engine tests (`tests/test_cycles.py`): 5 run, 5 passed.

## Inherited verification (NOT_RERUN)

The expensive verification of release v001 (T01–T22; 13 checks, 0 failed in its recorded run) was not repeated. Baseline: SHA-256 of `ICA-I_v001/CHECKSUMS.sha256` = `6f206bf1b940ece9c9b03738c98d674c284c3ac6ca50570468a8b1a281df0613`; the v001 files were checked against that list before this run and match.

## Dependence on computation

T23 uses W01; T24 uses T23; T25 uses T24 (W02, W03); T26 uses T24 (W04); T27 uses W06, W07 and the structure of the proofs of T15, T16 in v001.

## Proof review

The new proofs (P06, P07) have not been reviewed by a separate referee in this release.
