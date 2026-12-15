"""Shared code for AXA-I v005 (standard library only).

Generalized nesting of degree k >= 2:  x |_k N = x r_N,  r_N = (N+1)^k / N^(k-1),  admissible iff N^(k-1) | x.
A word w = (N_1,...,N_l) is applied left to right (execution order).
Its partial map F_w : x -> rho x is defined exactly on the multiples of D_w (AXA-T28).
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


def r(N, k):
    return Fraction((N + 1) ** k, N ** (k - 1))


def lcm(a, b):
    return a * b // math.gcd(a, b)


def run_word(x, w, k):
    for N in w:
        if x % N ** (k - 1):
            return None
        x = x * (N + 1) ** k // N ** (k - 1)
    return x


def key(w, k):
    """(D_w, rho_w): D_w = lcm of the denominators of the prefix multipliers, rho_w the final multiplier."""
    P, D = Fraction(1), 1
    for N in w:
        P *= r(N, k)
        D = lcm(D, P.denominator)
    return D, P


def compose(k2, k1):
    """Key of 'apply k1, then k2' (function composition F2 o F1):
    (D2, rho2) o (D1, rho1) = (lcm(D1, den(rho1 / D2)), rho2 rho1)."""
    D2, rho2 = k2
    D1, rho1 = k1
    return lcm(D1, (rho1 / D2).denominator), rho2 * rho1


def ident():
    return 1, Fraction(1)


def A_content(w):
    a = 1
    for N in w:
        a *= N
    return a


def Q_ratio(w):
    q = Fraction(1)
    for N in w:
        q *= Fraction(N + 1, N)
    return q


def kmax(w):
    """Largest k with rho_k(w) integral (arithmetic extension to every k >= 1); None if infinite."""
    A, Q = A_content(w), Q_ratio(w)
    d = Q.denominator
    if d == 1:
        return None
    k = 0
    while A % d == 0:
        A //= d
        k += 1
    return k


def integral_at(w, k):
    return key(w, k)[1].denominator == 1


def C_ell(l):
    c = 1
    for j in range(l):
        c *= (2 ** l - 2 ** j) ** (2 ** (l - 1 - j))
    return c


def bound_A(l):
    return l * 2 ** l - 1


def bound_B(l):
    return 2 ** l - 1 + (C_ell(l).bit_length() - 1)


def bound_K(l):
    return min(bound_A(l), bound_B(l))


def _nmax(T, m, lo):
    """Largest N >= lo with (1 + 1/N)^m >= T (T > 1); None if even N = lo fails."""
    p, q = T.numerator, T.denominator
    ok = lambda N: q * (N + 1) ** m >= p * N ** m
    if not ok(lo):
        return None
    hi = lo
    while ok(hi * 2):
        hi *= 2
    a, b = hi, hi * 2          # ok(a) true, ok(b) false
    while b - a > 1:
        mid = (a + b) // 2
        if ok(mid):
            a = mid
        else:
            b = mid
    return a


def stable_words(l):
    """All sorted words (N_1 <= ... <= N_l) with prod(1 + 1/N_i) an integer; exact recursion on the integer target."""
    out = []

    def rec(prefix, P, m):
        lo = prefix[-1] if prefix else 1
        if m == 1:
            q = P.numerator // P.denominator + 1
            top = P * Fraction(lo + 1, lo)
            while q <= top:
                T = Fraction(q) / P
                N = 1 / (T - 1)
                if N.denominator == 1 and N >= lo:
                    out.append(tuple(prefix) + (int(N),))
                q += 1
            return
        cands = set()
        qmax = math.floor(P * Fraction(lo + 1, lo) ** m)
        for q in range(math.floor(P) + 1, qmax + 1):
            T = Fraction(q) / P
            hi = _nmax(T, m, lo)
            if hi is None:
                continue
            low = max(lo, math.floor(1 / (T - 1)) + 1)
            cands.update(range(low, hi + 1))
        for N in sorted(cands):
            rec(prefix + [N], P * Fraction(N + 1, N), m - 1)

    rec([], Fraction(1), l)
    return sorted(set(out))
