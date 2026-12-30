# Changes from version 007.1

Version 007.1 stays as released (zip sha-256 5e17cb2c28a6063f8bdf659d7eaf5d27e8756049961dd471a2e1942dcee09b11). Corrections requested by its review, made in version 008 (record, Section 9):

1. The remark that s/(s-1) is an integer only for s = 2 was false; it is an integer iff s = M/(M-1), M >= 2 an integer. It was not used in a proof.
2. "Attained exactly by W_{3,s}" is replaced by: the family W_{3,s} attains the general geometric bound r+9 in rank three; no classification and no integer-label realization is implied.
3. The determinant fingerprint is not an affine invariant and not complete; Table 8.3 does not use it.
4. Table 8.3 has origin code GEN. The geometric conjecture "bounded in rank three implies simple" is separated from its restriction to integer labels.
5. The verifier is fail-closed (required inputs asserted, exit status 1 on any failure).

Additions: see README.md and THEOREM_REGISTER.md.
