"""Graph-only reconstruction of Gaussian arithmetic (ICA-I v003, k = 2).

Every function below reads the nesting graph through two lookups only,
successors and predecessors. No arithmetic on states is used. Quantifiers
range over finite neighbourhoods, which is exactly what the corresponding
first-order formulas allow: each witness is adjacent to a variable already
bound. Sets returned are the complete extensions of the formulas.
"""
from collections import Counter
from functools import lru_cache
from nesting import successors as _S, predecessors as _P

class Graph:
    def __init__(self, succ=_S, pred=_P):
        self._s, self._p = succ, pred
        self._cache = {}
    def S(self, x): return self._s(x)
    def P(self, x): return self._p(x)

G = Graph()

def cycles(x, g=G):
    """C(x, y, z): x -> y -> z -> x, as pairs (y, z)."""
    Px = g.P(x)
    return [(y, z) for y in g.S(x) for z in Px if y in g.P(z)]

def c(x, g=G):
    return len(cycles(x, g))

def n2(x, y, g=G):
    """Number of 3-cycles through x whose second vertex is y."""
    return sum(1 for yy, _ in cycles(x, g) if yy == y)

def E3(a, b, g=G):
    """The edge a -> b lies on a directed 3-cycle."""
    return b in g.S(a) and any(t in g.P(a) for t in g.S(b))

def F4(x, g=G):
    """T29: {y : y = 4x}."""
    cs = Counter(y for y, _ in cycles(x, g))
    return {y for y, k in cs.items() if k == 1 and c(y, g) == 9}

def F2(x, g=G):
    """T30: {y : y = 2x}."""
    four = F4(x, g)
    return {y for y in g.S(x) if E3(x, y, g) and any(E3(y, w, g) for w in four)}

def Fm2(x, g=G):
    """T31: {y : y = -2x}."""
    out = set()
    for w in F4(x, g):
        out |= {z for z in g.P(x) if z in g.S(w)}
    return out

def pre2(x, g=G):
    """{y : x = 2y}."""
    return {y for y in g.P(x) if x in F2(y, g)}

def Fneg(x, g=G):
    """T31: {u : u = -x}, as the u with -2x = 2u."""
    out = set()
    for t in Fm2(x, g):
        out |= pre2(t, g)
    return out

def Ppair(x, g=G):
    """T32: {(1+i)x, (1-i)x}."""
    out = set()
    for w in F2(x, g):
        out |= {y for y in g.P(x) if y in g.S(w)}
    return out

def J(x, g=G):
    """T33: {ix, -ix}."""
    twice = set()
    for z in Ppair(x, g):
        twice |= Ppair(z, g)
    twice -= F2(x, g)
    out = set()
    for t in twice:
        out |= pre2(t, g)
    return out

def assoc(x, g=G):
    """T35: {y : y associate of x}."""
    return {x} | Fneg(x, g) | J(x, g)

def at_least(x, k, g=G):
    """v_{1+i}(x) >= k, for a fixed k (T34)."""
    m, odd = divmod(k, 2)
    layer = {x}
    for _ in range(m):
        nxt = set()
        for u in layer:
            nxt |= pre2(u, g)
        layer = nxt
        if not layer:
            return False
    return any(c(y, g) >= 5 for y in layer) if odd else True

def exactly(x, n, g=G):
    return at_least(x, n, g) and not at_least(x, n + 1, g)

def valuation(x, g=G, cap=400):
    """The unique n with exactly(x, n). Equivalent to testing the fixed formulas V_0, V_1, ...
    but walks the halving chain once: n = 2m + (1 if c >= 5 at the end of the chain)."""
    m = 0
    while True:
        h = pre2(x, g)
        if not h:
            break
        assert len(h) == 1
        x = next(iter(h)); m += 1
        if m > cap: raise ValueError("valuation above cap")
    cx = c(x, g)
    assert cx in (3, 5)  # end of chain: v in {0, 1}
    return 2 * m + (1 if cx >= 5 else 0)

# ---- triangular subgraph --------------------------------------------------
def T(x, g=G):
    """Out-neighbours of x in the triangular subgraph: edges on a 3-cycle."""
    return {y for y in g.S(x) if E3(x, y, g)}

def Tin(x, g=G):
    return {y for y in g.P(x) if E3(y, x, g)}

# ---- deterministic descent on pairs (T44) ----------------------------------
def _half(x, g):
    h = pre2(x, g)
    assert len(h) <= 1
    return next(iter(h)) if h else None

def compare_valuations(x, y, g=G):
    """Return -1, 0, 1 for v(x) <, =, > v(y), using only the deterministic
    partial map (x, y) -> (x/2, y/2) and the classes of T25."""
    while True:
        hx, hy = _half(x, g), _half(y, g)
        if hx is None or hy is None:
            break
        x, y = hx, hy
    # now at least one of x, y is not divisible by 2 (v <= 1)
    vx = 0 if c(x, g) < 5 else 1 if c(x, g) < 8 else 2     # 2 means "at least 2"
    vy = 0 if c(y, g) < 5 else 1 if c(y, g) < 8 else 2
    return (vx > vy) - (vx < vy)
