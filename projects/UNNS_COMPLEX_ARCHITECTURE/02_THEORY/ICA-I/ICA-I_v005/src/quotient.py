"""Odd-core quotient engine (ICA-I v005): labels, signatures, transition law, finite certificate, thresholds.

Conventions: pi = 1+i; the odd part of z is z / pi^{v(z)}; the core class of an odd z is its associate class,
represented by the associate with re > 0, im >= 0.  Labels N range over Z[i] \\ {0, -1}; the edge x -> y with
y = x (N+1)^2 / N requires N | x.
"""
from fractions import Fraction as F
from gaussian import UNITS, PI, ONE, add, sub, mul, div, norm, divisors, ball

TRI_LABELS = ((1, 0), (0, 1), (0, -1), (-2, 0), (-1, 1), (-1, -1))

def v_pi(z):
    n = 0
    while True:
        t = div(z, PI)
        if t is None: return n
        z, n = t, n + 1

def odd_part(z):
    n = v_pi(z)
    for _ in range(n): z = div(z, PI)
    return z

def canon(z):
    """Associate class representative: re > 0, im >= 0."""
    for u in UNITS:
        w = mul(z, u)
        if w[0] > 0 and w[1] >= 0: return w
    raise ValueError(z)

def core(z):
    return canon(odd_part(z))

def ggcd(a, b):
    while b != (0, 0):
        n = norm(b); t = mul(a, (b[0], -b[1]))
        q = (_rnd(t[0], n), _rnd(t[1], n))
        a, b = b, sub(a, mul(q, b))
    return a

def _rnd(p, n):
    return (2 * p + n) // (2 * n)

def label_data(N):
    """(k, l, d, c): k = v_pi(N), l = v_pi(N+1), d, c the core classes of N and N+1."""
    M = add(N, ONE)
    return v_pi(N), v_pi(M), core(N), core(M)

def multiplier(N):
    M = add(N, ONE); n = norm(N); t = mul(mul(M, M), (N[0], -N[1]))
    return (F(t[0], n), F(t[1], n))

def edges(x):
    """All (N, y) with N | x, N not in {0,-1}."""
    out = []
    for N in divisors(x):
        if N in ((0, 0), (-1, 0)): continue
        M = add(N, ONE)
        y = mul(div(x, N), mul(M, M))
        out.append((N, y))
    return out

def reduced_ratio(a, b):
    """(P, Q) coprime with b/a = P/Q."""
    g = ggcd(a, b)
    return div(b, g), div(a, g)

def is_unit_square(P):
    """True when P = unit * c^2; returns c (class representative) or None."""
    from gaussian import factor
    c = ONE
    for q, e in factor(P):
        if e % 2: return None
        for _ in range(e // 2): c = mul(c, q)
    return c

def candidates(a, b):
    """T59: the (at most eight) candidate labels for the quotient transition [a] -> [b], a, b odd."""
    P, Q = reduced_ratio(a, b)
    c = is_unit_square(P)
    if c is None: return []
    d = Q
    out = []
    for u in UNITS:
        out.append(mul(u, d))
        out.append(sub(mul(u, c), ONE))
    return sorted({N for N in out if N not in ((0, 0), (-1, 0))})

def valid(a, b, N):
    """N realises [a] -> [b]: N | x is satisfiable for some x in C_a, and the new core is [b]."""
    if N in ((0, 0), (-1, 0)): return False
    k, l, d, c = label_data(N)
    q = div(a, d)
    if q is None: return False
    new = mul(q, mul(c, c))
    return core(new) == canon(b)

def labels(a, b):
    """L(a,b), by the certificate."""
    return [N for N in candidates(a, b) if valid(a, b, N)]

def threshold(a, b):
    """h(a,b) = min v_pi(N) over L(a,b); None when [a] -/-> [b]."""
    L = labels(a, b)
    return min(v_pi(N) for N in L) if L else None

def odd_cores(max_norm):
    return [z for z in ball(max_norm) if z[0] > 0 and z[1] >= 0 and v_pi(z) == 0]
