"""The dyadic components of the triangular subgraph (T36, T37, C04)."""
from itertools import product
from gaussian import UNITS, PI, ONE, mul, div, norm, factor, power

def decompose(x):
    """x = u * pi^n * a with a not divisible by pi, a normalised to the associate of
    largest (real, imag) among its four associates. Returns (k, n, a) with u = i^k."""
    n = 0
    while div(x, PI) is not None:
        x = div(x, PI); n += 1
    a = max(mul(u, x) for u in UNITS)
    return a, n

def coordinates(x):
    """(k, n, a) with x = i^k pi^n a, a the normalised core."""
    a, n = decompose(x)
    y = mul(power(PI, n), a)
    for k, u in enumerate(UNITS):
        if mul(u, y) == x:
            return k, n, a
    raise AssertionError

MODEL = {  # multiplier -> (change of k, change of n, minimal n)
    (2, 0):  (-1, 2, 0),
    (4, 0):  (2, 4, 0),
    "-1/2":  (-1, -2, 2),
    "pi/2":  (1, -1, 1),
    "pibar/2": (0, -1, 1),
}

def model_edges(k, n):
    """Out-edges of (k, n) in the abstract component, as (label, k', n')."""
    out = []
    for lab, (dk, dn, nmin) in MODEL.items():
        if n >= nmin:
            out.append((lab, (k + dk) % 4, n + dn))
    return out

def automorphisms_level_preserving(levels=9):
    """All level-preserving automorphisms of the component truncated to levels < `levels`,
    for the edges whose both ends lie inside. Backtracking over permutations of Z4 per level."""
    from itertools import permutations
    perms = list(permutations(range(4)))
    edges = {}
    for n in range(levels):
        for k in range(4):
            for lab, kk, nn in model_edges(k, n):
                if nn < levels:
                    edges.setdefault((n, nn), []).append((k, kk))
    sols = []
    def ok(psi, n):
        for (a, b), es in edges.items():
            if b == n or a == n:
                if a in psi and b in psi:
                    img = sorted((psi[a][k], psi[b][kk]) for k, kk in es)
                    if img != sorted(es):
                        return False
        return True
    def rec(n, psi):
        if n == levels:
            sols.append(dict(psi)); return
        for p in perms:
            psi[n] = p
            if ok(psi, n): rec(n + 1, psi)
            del psi[n]
    rec(0, {})
    return sols
