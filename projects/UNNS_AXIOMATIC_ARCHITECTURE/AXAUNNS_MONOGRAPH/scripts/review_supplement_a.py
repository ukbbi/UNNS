#!/usr/bin/env python3
"""Instance checks for the review of Supplement A (universal image group).

The supplement is an algebraic argument; it is reviewed line by line in stage3/SUPPLEMENT_A_REVIEW.md.  The only
computation that is meaningful here is a check of the explicit inverse formula on the architectures where J_R is
known from the registers:

  R = Z      (T68): J = Q_{>0}^x, F^x/J = {+1,-1}; the inverse of [a] in F^x/J^k is [a^(k-1) b^k] with b = sign(a)
  R = Z[i]   (T67, deduced from T58): J = F^x; take b = 1, the inverse of [a] is [a^(k-1)]

For Z the class of a nonzero integer c in F^x/J^k = {+-1} x Q_{>0}/(Q_{>0})^k is (sign c, (v_p(|c|) mod k)_p).
For Z[i] the class of c in F^x/(F^x)^k is the vector of valuations at Gaussian primes modulo k together with
the unit class; here only the identity a * a^(k-1) = a^k, a k-th power, is used.
No such architecture (F^x/J non-torsion, A_k(R) weakly connected) is treated in the registers, so the new case of the supplement
cannot be exercised numerically.
"""
import json
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)


def vp(n, p):
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def cls_Z(c, k, primes):
    return (1 if c > 0 else -1, tuple(vp(abs(c), p) % k for p in primes))


def main():
    rnd = random.Random(20261216)
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    n = 0
    for k in range(2, 9):
        for _ in range(500):
            a = rnd.choice([-1, 1]) * rnd.randint(1, 3 * 10 ** 4)
            b = 1 if a > 0 else -1          # a*b = |a| in J = Q_{>0}
            inv = a ** (k - 1) * b ** k    # nonzero integer, element of R minus zero
            assert inv != 0
            c = cls_Z(a * inv, k, primes)
            # a*inv = a^k b^k = |a|^k : class (sign +, all valuations divisible by k) is the identity of F^x/J^k
            assert c == (1, tuple(0 for _ in primes)), (a, k, c)
            n += 1
    res = {"supplement": "A", "instances": {"Z": {"k": "2..8", "random_nonzero_integers": n, "inverse_formula_ok": True}},
           "Z[i]": "identity a*a^(k-1)=a^k only (J = F^x so J^k = (F^x)^k); no computation needed",
           "new_case_exercised": False,
           "reason": "no weakly connected architecture with non-torsion F^x/J is treated in the registers (v010 T67 scope paragraph)"}
    out = os.path.join(WS, "stage3", "evidence", "supplement_a_checks.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1, sort_keys=True)
        f.write("\n")
    print(json.dumps(res, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
