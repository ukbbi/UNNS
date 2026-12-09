"""Checks the numerical examples stated in the explanatory text of version 0.10.
Usage: python3 src/check_examples.py"""
import math, pathlib, sys
from fractions import Fraction as F
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
from sympy import divisors
from obs import up, down, same, radius
from figures import preds, C, r, bookmatrix

def reach(a, b):
    todo, seen = [b], set()
    while todo:
        y = todo.pop()
        for x, _ in preds(y):
            if x == a:
                return True
            if x not in seen:
                seen.add(x); todo.append(x)
    return False

# Ch 4
assert len(up(12, 2)) == 6 and len(up(12, 3)) == 2
# Ch 11: terms
s, t, h = lambda x: 4 * x, lambda x: (x + 1) ** 2, lambda x: 2 * x + 1
assert (h(1), s(1), h(3), h(4), h(7), s(4), t(4)) == (3, 4, 7, 9, 15, 16, 25)
# Ch 16, 18: first separating radius of 1 and primes for k=2
assert all(radius(1, p, 2, 3) == 1 for p in (2, 3, 5, 7, 11, 13))
# Ch 20: scaling does not reflect reachability
assert reach(2, 48) and not reach(1, 24)
# Ch 22, 24
assert 5 * r(5) == 36 and F(4 * 9 * 5, 36) == 5
# Ch 26: common values of labels 1 and 2
assert 9 * r(1) == 36 and 8 * r(2) == 36
# Ch 10
H = lambda n: n == 0 or n >= 2
assert [n for n in (4 - 2, 4 - 3) if H(n)] == [2] and [n for n in (6 - 2, 6 - 3) if H(n)] == [4, 3]
# Ch 27: F(8)
Bm = bookmatrix(3)
lam = max(np.linalg.eigvals(Bm).real)
assert abs(lam ** 3 - lam ** 2 + lam - 3) < 1e-8 and len(divisors(8)) - 1 == 3
print("lambda_3 =", lam, "h =", math.log(lam))
# Ch 28
orb = [4]
for _ in range(6):
    orb.append(C(orb[-1]))
assert orb == [4, 8, 12, 16, 32, 48, 64]
# Ch 29
assert sorted(N for _, N in preds(72)) == [1, 2, 5]
assert [d for d in divisors(72) if math.isqrt(d) ** 2 == d and d >= 4] == [4, 9, 36]
assert (2 * 3, 2 * 5, 2 * 2, 3 * 5) == (6, 10, 4, 15)
print("all examples hold")
