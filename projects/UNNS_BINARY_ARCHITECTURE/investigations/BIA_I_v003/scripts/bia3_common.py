"""Shared exact arithmetic for BIA-I v003 (standard library only)."""
from fractions import Fraction


def T(j, q, e):
    """mu{N in O^x : v(N^2 - 1) >= j}; e = v(2) (e = 0 for odd q)."""
    q = Fraction(q)
    if j == 0:
        return 1 - 1 / q
    if j <= 2 * e:
        return q ** -((j + 1) // 2)
    return 2 * q ** -(j - e)


def S(l, q, e):
    """Number of residues r(N) = (N+1)^2/N mod pi^l over unit labels N."""
    h = (l + 1) // 2
    tot = Fraction(0)
    for d in range(h):
        tot += Fraction(q) ** l * (T(d, q, e) - T(d + 1, q, e)) / (2 * Fraction(q) ** d)
    tot += Fraction(q) ** h * T(h, q, e)
    assert tot.denominator == 1
    return int(tot)


def A(n, q, e):
    """|Phi((O/pi^n)^2)| (register BIA-18)."""
    tot = 1
    for l in range(1, n + 1):
        tot += (q - 1) * q ** (l - 1) * (q ** (l - 1) + S(l, q, e))
    return tot


def vp(n, p):
    n = abs(n)
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def square_class_Q2(a):
    """Square class of nonzero a in Q_2: (v mod 2, odd part mod 8)."""
    v = vp(a, 2)
    return (v % 2, (a >> v if a > 0 else -((-a) >> v)) % 8)


def is_square_Qp(a, p):
    """Nonzero integer a: square in Q_p?"""
    v = vp(a, p)
    if v % 2:
        return False
    u = a // p ** v
    if p == 2:
        return u % 8 == 1
    return pow(u % p, (p - 1) // 2, p) == 1


def in_closure_disc(x, y, p):
    """Register BIA-21 over Z_p: y(y - 4x) is a square in Q_p (0 allowed)."""
    D = y * (y - 4 * x)
    return D == 0 or is_square_Qp(D, p)
