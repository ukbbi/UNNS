"""Shared code for AXA-I v003 (standard library only).

The quadratic nesting operation  x |_ N = x (N+1)^2 / N  (defined when N divides x); r_N = (N+1)^2 / N.
A route is a finite sequence of labels read left to right; it is admissible at x when every label divides the
current state.  Everything here is deliberately elementary: valuations are computed by repeated division.
"""
import math
from fractions import Fraction


def val(n, p):
    """p-adic valuation of a positive integer (0 for n = 0 is never needed here)."""
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def primes_of(n):
    ps, p = set(), 2
    while p * p <= n:
        if n % p == 0:
            ps.add(p)
            while n % p == 0:
                n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        ps.add(n)
    return ps


def factor(n):
    return {p: val(n, p) for p in primes_of(n)}


def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    return sorted(ds)


def r(N):
    return Fraction((N + 1) ** 2, N)


def perp(x, N):
    """x |_ N, or None when N does not divide x."""
    return x * (N + 1) ** 2 // N if x % N == 0 else None


def run_route(x, route):
    for N in route:
        x = perp(x, N)
        if x is None:
            return None
    return x


def rounds(x, N, M, cap):
    """Number of complete rounds (N, M) that can be iterated from x, at most cap."""
    n = 0
    while n < cap:
        y = run_route(x, (N, M))
        if y is None:
            break
        x = y
        n += 1
    return n


def diamond(x, N, M):
    """Both orders (N, M) and (M, N) admissible at x (direct definition)."""
    return run_route(x, (N, M)) is not None and run_route(x, (M, N)) is not None


def diamond_criterion(x, N, M):
    """N | x, M | x and v_p(N) + v_p(M) <= v_p(x) for every prime p dividing gcd(N, M)."""
    if x % N or x % M:
        return False
    return all(val(N, p) + val(M, p) <= val(x, p) for p in primes_of(math.gcd(N, M)))


def commuting_pair_count(x):
    t = 1
    for e in factor(x).values():
        t *= (e + 1) * (e + 2) // 2
    return t


def rounds_formula(x, N, M):
    """Exact number of complete rounds, or None for infinitely many."""
    ps = primes_of(x) | primes_of(N) | primes_of(M) | primes_of(N + 1) | primes_of(M + 1)
    best = None
    for p in ps:
        e, a, b, c, d = val(x, p), val(N, p), val(M, p), val(N + 1, p), val(M + 1, p)
        m1, m2 = e - a, e + 2 * c - a - b
        if m1 < 0 or m2 < 0:
            return 0
        mu = 2 * c + 2 * d - a - b
        if mu < 0:
            R = 1 + min(m1, m2) // (-mu)
            best = R if best is None else min(best, R)
    return best


def integral_pair(N, M):
    return ((N + 1) * (M + 1)) ** 2 % (N * M) == 0
