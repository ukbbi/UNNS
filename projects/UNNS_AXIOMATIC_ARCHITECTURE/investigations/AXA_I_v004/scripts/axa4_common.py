"""Shared code for AXA-I v004 (standard library only).

Generalized nesting of degree k >= 2:   x |_k N = x * r_N,   r_N = (N+1)^k / N^(k-1),   admissible iff N^(k-1) | x.
"""
import math
from fractions import Fraction


def val(n, p):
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


def divisors(n):
    ds = [1]
    for p in sorted(primes_of(n)):
        e = val(n, p)
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    return sorted(ds)


def r(N, k=2):
    return Fraction((N + 1) ** k, N ** (k - 1))


def admissible(x, N, k=2):
    return x % (N ** (k - 1)) == 0


def perp(x, N, k=2):
    return x * (N + 1) ** k // N ** (k - 1) if admissible(x, N, k) else None


def run_word(x, w, k=2):
    for N in w:
        x = perp(x, N, k)
        if x is None:
            return None
    return x


def rounds_sim(x, w, k, cap):
    n = 0
    while n < cap:
        y = run_word(x, w, k)
        if y is None:
            break
        x, n = y, n + 1
    return n


def vfrac(q, p):
    return val(q.numerator, p) - val(q.denominator, p)


def word_data(w, k):
    """Prefix multipliers, domain invariant D_w = lcm of prefix denominators, final multiplier rho."""
    P, D = Fraction(1), 1
    for N in w:
        P *= r(N, k)
        D = D * P.denominator // math.gcd(D, P.denominator)
    return D, P


def rounds_formula(x, w, k):
    """Number of complete rounds of the word w from x; None means infinitely many."""
    D, rho = word_data(w, k)
    if x % D:
        return 0
    if rho.denominator == 1:
        return None
    best = None
    for p in primes_of(rho.denominator):
        mu = vfrac(rho, p)
        if mu < 0:
            R = 1 + (val(x, p) - val(D, p)) // (-mu)
            best = R if best is None else min(best, R)
    return best


def K_value(N, M):
    return Fraction(N * N + M * M + 2 * N + 2 * M + 1, N * M)


def integral_pair(N, M, k=2):
    return ((N + 1) * (M + 1)) ** k % (N * M) ** (k - 1) == 0


def vieta_chain(root, bound):
    a, b = root
    out = []
    while b < bound:
        out.append((a, b))
        a, b = b, (b + 1) ** 2 // a
    return out
