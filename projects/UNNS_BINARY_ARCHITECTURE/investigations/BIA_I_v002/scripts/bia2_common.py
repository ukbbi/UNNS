"""Shared exact arithmetic for BIA-I v002 (Python 3.10+, numpy for residue images).

Phi(m, N) = (mN, m(N+1)^2) on O x O, O the ring of integers of a local field.
Finite quotients are realised as Z[alpha]/(B^k) with alpha a root of a monic
polynomial f, B = p (B^k = p^k).  Elements are coefficient vectors mod B^k.
"""
from fractions import Fraction

# name: (p, f coefficients [f_0, ..., f_{d-1}] of the monic f, q, e, description)
RINGS = {
    "Z_3":        (3, [0], 3, 1, "3-adic integers"),
    "Z_5":        (5, [0], 5, 1, "5-adic integers"),
    "Z_7":        (7, [0], 7, 1, "7-adic integers"),
    "Z_2":        (2, [0], 2, 1, "2-adic integers"),
    "Z_2[i]":     (2, [1, 0], 2, 2, "Gaussian dyadic integers, alpha^2 = -1"),
    "Z_2[sqrt2]": (2, [-2, 0], 2, 2, "alpha^2 = 2"),
    "Z_2[omega]": (2, [1, 1], 4, 1, "alpha^2 + alpha + 1 = 0 (unramified, q = 4)"),
    "Z_2[cbrt2]": (2, [-2, 0, 0], 2, 3, "alpha^3 = 2"),
}


# ---------------------------------------------------------------------------
# Closed-form measures (register BIA-12, BIA-13)
# ---------------------------------------------------------------------------
def mu_odd(q):
    q = Fraction(q)
    return (q * q + 1) / (2 * (q + 1) ** 2)


def mu_dyadic(q, e):
    q = Fraction(q)
    Es = (1 - q ** (3 - 3 * e)) / (q * q + q + 1) + q ** (1 - 3 * e) * (q - 1) / (q + 1)
    return (q + Es) / (2 * (q + 1))


def mu_dyadic_limit(q):
    q = Fraction(q)
    return (q * q + 1) / (2 * (q * q + q + 1))


def predicted(name):
    p, f, q, e, _ = RINGS[name]
    return mu_odd(q) if p % 2 else mu_dyadic(q, e)


# ---------------------------------------------------------------------------
# p-adic helpers on rational integers
# ---------------------------------------------------------------------------
def vp(n, p):
    if n == 0:
        raise ValueError
    n = abs(n)
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def unit_part(n, p):
    return n // p ** vp(n, p)


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def is_square_Qp(num, den, p):
    """Odd p: is num/den (nonzero) a square in Q_p?"""
    a = vp(num, p) - vp(den, p)
    if a % 2:
        return False
    return legendre(unit_part(num, p) * unit_part(den, p), p) == 1


def in_closure_odd(x, y, p):
    """Register BIA-12: membership of (x, y) in the closure, p odd."""
    if x == 0 or y == 0:
        return True
    a, b = vp(x, p), vp(y, p)
    if a > b:
        return True
    if a == b:
        s = y - 4 * x                      # 1 - 4t = (y - 4x)/y
        if s == 0:
            return True
        return is_square_Qp(s, y, p)
    k = b - a
    if k % 2:
        return False
    return legendre(-unit_part(x, p) * unit_part(y, p), p) == 1
