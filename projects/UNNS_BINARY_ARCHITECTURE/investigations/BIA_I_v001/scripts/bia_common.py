"""Shared exact arithmetic for BIA-I v001 (standard library only).

Nesting map: T_N(s) = s (N+1)^2 / N, defined when N divides s.
Parametric form: s = mN, T_N(s) = m (N+1)^2, so the edge relation is
E = {(mN, m(N+1)^2) : m, N >= 1} and Phi(m, N) = (mN, m(N+1)^2).
"""
import math
import random


def v2(n):
    """2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError("v2(0) is infinite")
    n = abs(n)
    return (n & -n).bit_length() - 1


def odd_part(n):
    return n // (1 << v2(n))


def phi(m, N):
    return m * N, m * (N + 1) ** 2


def popcount(n):
    return bin(n).count("1")


# ---------------------------------------------------------------------------
# Closure criterion (register BIA-05).  x, y are integers regarded as 2-adic
# integers.  Returns True iff (x, y) lies in the 2-adic closure of E.
# ---------------------------------------------------------------------------
def is_2adic_square(num, den):
    """Is the nonzero rational num/den a square in Q_2?"""
    a = v2(num) - v2(den)
    if a % 2:
        return False
    return (odd_part(num) * odd_part(den)) % 8 == 1


def in_closure(x, y):
    if x == 0 or y == 0:
        return True
    a, b = v2(x), v2(y)
    if a > b:
        return True
    if a == b:
        return False
    k = b - a
    if k % 2:
        return False
    c = k // 2
    xo, yo = odd_part(x), odd_part(y)
    tau8 = (xo * yo) % 8          # yo^{-1} == yo mod 8
    if c >= 3:
        return tau8 == 7
    if c == 2:
        return tau8 == 3
    # c == 1: 1 - tau = (yo - xo)/yo must be a square in Q_2 (0 allowed)
    if yo == xo:
        return True
    return is_2adic_square(yo - xo, yo)


# ---------------------------------------------------------------------------
# Factorisation (trial division + Pollard rho), for exact history counts.
# ---------------------------------------------------------------------------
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
    for a in small:          # deterministic for n < 3.3e24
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
        f = lambda z: (z * z + c) % n
        x = y = rng.randrange(2, n)
        d = 1
        while d == 1:
            x = f(x)
            y = f(f(y))
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def factorize(n, _rng=random.Random(20261211)):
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


def square_divisor_roots(n):
    """All d >= 2 with d^2 | n."""
    roots = [1]
    for p, e in factorize(n).items():
        roots = [r * p ** f for r in roots for f in range(e // 2 + 1)]
    return sorted(r for r in roots if r >= 2)
