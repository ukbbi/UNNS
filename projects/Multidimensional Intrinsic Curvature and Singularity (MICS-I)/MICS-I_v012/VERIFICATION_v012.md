# Verification, version 012

Command: `cd code && python3 verify_v012.py`; result: PASSED 66 FAILED 0. Check identifiers (D0, G1, P1, R1, T1, PR1, B1, EX1, PD1, F1, MB1, FL1, RP1, TS1, CP1, S1, RG1, H1, PV1, EV1) are those of the register's checks field. The full log is VERIFICATION_v012.log.

Recomputed: Gauss formula (exact rational, 160 planes), principal curvatures (15 points), real-d tube, integer tube and pair-tube asymptotics, combined bound against sixteen stored exact values, five integer productions with certified minimum starting states, generated families ranks 2-5, block-length searches, repetition, three-segment checks, composition certificates, source-one, register structure and dependency resolution, hygiene scan, hashes.

NOT_RERUN (stored): the ten exact evaluator runs of this version and six of version 011 (data/), and all long computations of versions 001-011; hashes of their archives are in PROVENANCE.md. The only exact rank-three evaluator run repeated is (1,1,1).

Fail-closed: a missing dependency, a failing check or an unresolved register dependency makes the verifier exit with status 1.
