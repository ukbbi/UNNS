"""Intrinsic UNNS labels: r_n = (n+1)^2/n, displacement w_n = (2 v_p(n+1) - v_p(n))_p.   Standard library + numpy."""
import itertools
from fractions import Fraction as F
from math import gcd

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)


def smooth_numbers(primes, bound):
    nums = [1]
    for p in primes:
        out = []
        for x in nums:
            while x <= bound:
                out.append(x)
                x *= p
        nums = out
    return nums


def storm_labels(primes, bound=10 ** 13):
    """all labels n <= bound with n(n+1) composed of the given primes (consecutive smooth pairs)."""
    nums = smooth_numbers(primes, bound)
    s = set(nums)
    return sorted(n for n in nums if n + 1 in s)


def val(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def displacement(n, primes=PRIMES):
    return tuple(2 * val(n + 1, p) - val(n, p) for p in primes)


def in_image(w, primes=PRIMES):
    """exact inverse criterion: returns the label n with w_n = w, or None."""
    A = B = 1
    for p, x in zip(primes, w):
        if x < 0:
            A *= p ** (-x)
        elif x > 0:
            if x % 2:
                return None
            B *= p ** (x // 2)
    return A if B == A + 1 else None


def affine_rank(points):
    M = [[F(a - b) for a, b in zip(p, points[0])] for p in points[1:]]
    r, rows = 0, len(M)
    cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(r + 1, rows):
            if M[i][c]:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
