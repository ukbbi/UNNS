"""Shared code for AXA-I v001 (standard library only).

Nesting of degree k: x -> x (N+1)^k / N^(k-1), admissible when N^(k-1) divides x.
k = 2 is the quadratic UNNS nesting x -> x (N+1)^2 / N, admissible when N | x.
D_k(x) is the number of admissible labels N >= 1 (outgoing degree).
"""
import math
import random
import sys
from fractions import Fraction


# ------------------------------------------------------------ factorisation
def _is_probable_prime(n):
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n, rng):
    if n % 2 == 0:
        return 2
    while True:
        c = rng.randrange(1, n)
        x = y = rng.randrange(2, n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def factorize(n, _rng=random.Random(20261214)):
    out = {}
    for p in (2, 3, 5, 7, 11, 13):
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        q = stack.pop()
        if q == 1:
            continue
        if _is_probable_prime(q):
            out[q] = out.get(q, 0) + 1
            continue
        d = _rho(q, _rng)
        stack.extend([d, q // d])
    return out


# ------------------------------------------------------------ degrees
def tau(n):
    t = 1
    for e in factorize(n).values():
        t *= e + 1
    return t


def D_formula(x, k=2):
    """D_k(x) = prod_p (1 + floor(a_p / (k-1)))."""
    t = 1
    for e in factorize(x).values():
        t *= 1 + e // (k - 1)
    return t


def labels_bruteforce(x, k=2):
    """All admissible labels N >= 1: N^(k-1) | x (direct definition)."""
    out = []
    N = 1
    while N ** (k - 1) <= x:
        if x % (N ** (k - 1)) == 0:
            out.append(N)
        N += 1
    return out


def step(x, N, k=2):
    num = x * (N + 1) ** k
    den = N ** (k - 1)
    assert num % den == 0
    return num // den


def successors(x, k=2):
    return [(N, step(x, N, k)) for N in labels_bruteforce(x, k)]


def v2(n):
    return (n & -n).bit_length() - 1


# ------------------------------------------------------------ histories (k = 2)
_roots = {}


def odd_square_roots(a):
    r = _roots.get(a)
    if r is None:
        r = [1]
        for p, e in factorize(a).items():
            r = [x * p ** i for x in r for i in range(e // 2 + 1)]
        _roots[a] = r
    return r


def history_totals(kmax):
    """F(2^k) = number of histories of 2^k (including the empty one), k = 0..kmax.
    Backward steps x <- x (d-1)/d^2 (d >= 2, d^2 | x); odd-core recursion."""
    memo = {}
    sys.setrecursionlimit(1000000)

    def F(k, a):
        key = (a << 8) | k
        v = memo.get(key)
        if v is not None:
            return v
        tot = 1
        for t in odd_square_roots(a):
            c = a // (t * t)
            if t > 1:
                u = t - 1
                h = v2(u)
                tot += F(k + h, c * (u >> h))
            for j in range(1, k // 2 + 1):
                tot += F(k - 2 * j, c * ((t << j) - 1))
        memo[key] = tot
        return tot

    return [F(k, 1) for k in range(kmax + 1)]


def history_totals_bruteforce(x, limit=10 ** 7):
    """Independent count of histories of x by direct enumeration of predecessors."""
    from math import isqrt

    def F(y):
        tot = 1
        for d in range(2, isqrt(y) + 1):
            if y % (d * d) == 0:
                tot += F(y * (d - 1) // (d * d))
        return tot
    return F(x)
