"""Exact arithmetic in Z[i]. A Gaussian integer is a tuple (a, b) = a + b i."""
from functools import lru_cache

UNITS = ((1, 0), (0, 1), (-1, 0), (0, -1))
ONE = (1, 0)
PI = (1, 1)

def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def mul(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def conj(a): return (a[0], -a[1])
def norm(a): return a[0]*a[0] + a[1]*a[1]

def power(a, n):
    r = ONE
    for _ in range(n):
        r = mul(r, a)
    return r

def div(a, b):
    """Exact quotient a/b in Z[i], or None."""
    n = norm(b)
    x = a[0]*b[0] + a[1]*b[1]
    y = a[1]*b[0] - a[0]*b[1]
    if x % n or y % n:
        return None
    return (x // n, y // n)

def _factor_int(n):
    f, d = {}, 2
    while d*d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

@lru_cache(maxsize=None)
def _two_squares(p):
    x = 1
    while True:
        y = int(round((p - x*x) ** 0.5))
        if x*x + y*y == p:
            return (x, y)
        x += 1

@lru_cache(maxsize=200000)
def factor(z):
    """Prime factorisation up to a unit: tuple of (prime, exponent)."""
    res = {}
    for p in _factor_int(norm(z)):
        if p == 2:
            cands = [PI]
        elif p % 4 == 3:
            cands = [(p, 0)]
        else:
            a, b = _two_squares(p)
            cands = [(a, b), (a, -b)]
        for q in cands:
            t = div(z, q)
            while t is not None:
                z = t
                res[q] = res.get(q, 0) + 1
                t = div(z, q)
    return tuple(res.items())

@lru_cache(maxsize=200000)
def divisors(z):
    """All divisors of z != 0, associates counted separately."""
    ds = [ONE]
    for q, e in factor(z):
        ds = [mul(d, power(q, k)) for d in ds for k in range(e + 1)]
    return tuple(mul(u, d) for u in UNITS for d in ds)

def ball(max_norm):
    r = int(max_norm ** 0.5) + 1
    pts = [(a, b) for a in range(-r, r + 1) for b in range(-r, r + 1)
           if 0 < a*a + b*b <= max_norm]
    return sorted(pts, key=lambda z: (norm(z), z))
