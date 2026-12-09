"""Orientation architecture (T51-T54, T55): pairs (x, y) with y in {ix, -ix} and paired nesting steps."""
from collections import deque
from fractions import Fraction
from gaussian import ball, mul, norm, UNITS
from nesting import successors as S, predecessors as P
import relational as R

I = (0, 1)

def J_truth(x, y):
    return y == mul(I, x) or y == mul((0, -1), x)

def J_graph(x, g=R.G):
    """The graph-only quarter-turn pair of T33."""
    return R.J(x, g)

def orient(x, y):
    """+1 when y = i x, -1 when y = -i x."""
    if y == mul(I, x): return 1
    if y == mul((0, -1), x): return -1
    raise ValueError("not a J-pair")

_cacheJ = {}
def Jset(x):
    if x not in _cacheJ: _cacheJ[x] = frozenset(J_graph(x))
    return _cacheJ[x]

def L_succ(pair, relational=False):
    """Pairs (u, v) with L((x, y), (u, v)): J(x,y) and J(u,v) and E(x,u) and E(y,v)."""
    x, y = pair
    out = []
    Sy = S(y)
    for u in S(x):
        vs = Jset(u) if relational else (mul(I, u), mul((0, -1), u))
        for v in vs:
            if v in Sy: out.append((u, v))
    return out

def reach(base, bound):
    """Pairs reachable from `base` by L inside norm(x) <= bound (reflexive-transitive closure, truncated)."""
    seen = {base}; q = deque([base])
    while q:
        p = q.popleft()
        for r in L_succ(p):
            if norm(r[0]) <= bound and r not in seen:
                seen.add(r); q.append(r)
    return seen

def Pset(x, g=R.G):
    return R.Ppair(x, g)

def P_plus(x, Jplus, g=R.G):
    """P+(x, y): y in P(x) and some t in P(x) has J+(t, y).  Jplus(t, y) is a predicate."""
    ps = Pset(x, g)
    return {y for y in ps if any(Jplus(t, y) for t in ps)}

# --- deterministic core extraction (T55) ------------------------------------------------
def terminal(x, g=R.G):
    steps = 0
    while True:
        h = R.pre2(x, g)
        if not h: return x, steps
        (x,) = tuple(h); steps += 1

def core_reps(x, g=R.G):
    """Odd-core representatives of the terminal state of the halving descent."""
    b, _ = terminal(x, g)
    if R.c(b, g) == 3:           # valuation 0
        return {b}
    # valuation 1: the two one-level triangular contractions, successors of valuation 0 on a 3-cycle
    return {z for z in R.T(b, g) if R.c(z, g) == 3}

def same_component(x, y, g=R.G):
    A, B = core_reps(x, g), core_reps(y, g)
    return any(a in R.assoc(b, g) for a in A for b in B)
