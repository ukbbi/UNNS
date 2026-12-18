# Stage 4 record: Chapters 9 and 10 (version 0.7.0)

**UNNS Research Collective.** Supporting research record; it may use the research identifiers that the manuscript does not. It describes the writing of Chapters 9 and 10 (Part III), approved as one unit by the review of version 0.6.0, together with the correction pass of that review on Chapters 7 and 8 (section 6 of `stage4/STAGE4_CH07_CH08_RECORD.md`).

## 1. Sources

Written from the registers of the eighth and ninth releases (T57 to T66) and their correction records, with the connectivity theorem of Chapter 8 as the integer input.

| Chapter | Manuscript content | Register results |
|---|---|---|
| 9 | Gaussian carrier; raw-state recurrence; common source over an integral domain; Gaussian connectivity; universal representation; power-class group; integer sector; abstract isomorphism; classes along histories | T57, T58, T59, T60 |
| 10 | dyadic carrier; multiplier surjectivity; dyadic connectivity (two proofs); universal representation without continuity; finite group; integer sector; completed relation and collapse at zero; comparison at degree 2 | T61, T62, T63, T64, T65, T66 |

## 2. Decisions

- **Common source.** The review required a common-source argument that is valid in a new carrier without a least-source convention. Chapter 9 gives the product source x = prod N_j^(k-1) prod N'_j^(k-1), valid in every integral domain (refinement of the common-source wording, C-v009-02), and uses it for Z[i] and Z_2.
- **The state -1 in Z[i] and Z_2.** The state -1 is not a label; f(-1) = f(2^(k-1)) f(-2) because 2^(k-1) perp (-2) = -1.
- **Gaussian constancy of H = kg.** Not by telescoping: H(N+1) = H(N) for all labels (after c = 0 from N = 1, 2, 3); horizontal edges from labels z, vertical edges from z + i = i(1 - iz) with -iz a label; the punctured lattice is connected.
- **Dyadic constancy of H.** Units: H(u+1) = H(u) and H(1+u^(-1)) = -H(u) with u + 1 = u(1+u^(-1)); H(-1) = H(-3) - H(3); H(2) = H(1). Continuity is a consequence ((Q_2^x)^k is open), not an assumption.
- **Two connectivity proofs in Chapter 10.** The proof from the integer case (relation among unit classes giving alpha^(2k-1) = 1, and bijectivity of w -> w^(2k-1) on Z_2^x) and a constructive proof through the Hensel bijection of multipliers, independent of the inherited integer theorem.
- **Theorem 9.10 versus Theorem 9.11.** The integer-sector map is injective iff 8 does not divide k (kernel {0, (k/2) e_2} for 8 | k); the groups are abstractly isomorphic iff 8 does not divide k. Same boundary, different proofs, stated as different results. The reading of T59 in the frozen eighth release ("abstractly all these groups are sums of Z/k") is withdrawn in the ninth release (C-v009-01) and replaced by T60; the text contains only T60.
- **Raw-state recurrence (new, not in the register).** In Z[i] the label -2 has multiplier -2^(-(k-1)), so a history of multiplier 1 exists for every k (Proposition 9.3), and at k = 2 the cycle 4, -2, 1, 4. The register records original-state recurrence in the Gaussian architecture as not verified; the example is elementary and was checked by exact computation. It is stated so that the growth argument of Chapters 5 to 8 is not claimed outside the positive integers.
- **Collapse at zero.** The theorem uses the single family (0, N, 0): f(0) = f(0) f(N), and left cancellation. No limit statement is made. The quadratic provenance (binary-architecture monograph, sections "Collapse vertex and the loss of finite ancestry", blob 9a30c27ec1436d4e07b1605701cef9160122b92d, and "Universal accessibility without the collapse vertex", blob d10e906b8d8786358110466046c795775a0cf1ba, commit 3a56310c76259ad6238a6b7dc52d05c22c772d57) is inherited, degree 2 only.

## 3. Reviewed versus inherited

| Item | Status |
|---|---|
| integer connectivity (Theorem 8.1), used in Theorem 9.6 and in the first proof of Theorem 10.3 | inherited (second release of the intrinsic-architecture investigation); NOT_RERUN |
| quadratic collapse vertex and directed diameter 2 (Remark 10.9) | inherited from the binary-architecture investigation; NOT_RERUN; quadratic only |
| window and lattice presentations of the registers (T57 to T66), the 33,792 Hensel evaluations of the register | inherited supporting records; NOT_RERUN |
| the proofs of Chapters 9 and 10 | written afresh from the statements; no independent proof review is claimed |

## 4. Finite checks (scripts/chapters_9_10_checks.py; stage4/evidence/chapters_9_10_checks.json)

Exact integer and rational arithmetic; the checks test statements, they do not prove them. Full run:

- raw-state recurrence: the history of Proposition 9.3 returns to x for k = 2 to 12; cycle 4, -2, 1 at k = 2;
- common source: 4000 random pairs of Gaussian histories (k = 2 to 5) and 9000 pairs with signed integer labels, both admissible at the product source;
- Gaussian connectivity: norm-induction bookkeeping (associate with Re >= 1, label w - 1 of smaller norm, label -w) for all 9420 non-units of norm <= 3000; unit relations (gcd(4, k-2, k-3) = 1) and 2^(k-1) perp (-2) = -1 for k <= 40; the identity z + i = i(1 - iz); connectivity of the punctured lattice window of radius 30;
- Gaussian orders: the order of the class of i is gcd(4, k) and the order of the class of 2 is lcm(gcd(4,k), k/gcd(2,k)) for k = 2 to 64, with order k iff 8 does not divide k;
- abstract isomorphism: property (P) (every element killed by 4 is divisible by 2) holds for (Z/k)^2 and fails after adjoining Z/4, for k = 8, 16, 24, 32, 40; for 8 not dividing k, 2^a = gcd(4, k);
- integer-sector kernel: for k <= 24 and n < 3000, n is a k-th power in Q(i) iff the stated criterion holds (57477 tests; 102 members);
- dyadic multipliers: the Hensel map beta_t is a bijection on units mod 2^10 for k = 2 to 12, t = 1 to 6 (33792 evaluations); 1500 random targets lifted mod 2^30; 5400 constructive routes between states of equal valuation (precision 2^40); the valuation ladder a -> a + k -> a + 1;
- 2-adic units: v_2(5^(2^j) - 1) = j + 2 for j < 60; the k-th powers of units equal 1 + 2^(a+2) Z_2 for even k and the group orders k gcd(2,k) 2^a, k = 2 to 64 (orders 8, 3, 32, 24, 128, 512 at k = 2, 3, 4, 6, 8, 16);
- dyadic kernel criterion: 68977 tests, 19974 members;
- collapse at zero: on the window 0..16, k = 2 to 4, the presented group with the zero state is trivial. The control without zero is a presentation on a window only; its free rank reflects the window and is not a statement about the full relation.

## 5. Open problems stated beside the theorems

- Gaussian: raw-state cycles and the structure of the multiplier monoid; the associative-only monoid; other number fields and the general characterization (register O37, O38).
- Dyadic and completed: right cancellation (O35); other completions (O39); partial actions of the completed relation and the general associative-only completed-relation theorem (O40; not treated here).

## 6. Not claimed

No independent proof review of Chapters 3 to 10; no assessment of novelty; no claim that the collapse is a limit of the nonzero representation; Schanuel's conjecture is not used.
