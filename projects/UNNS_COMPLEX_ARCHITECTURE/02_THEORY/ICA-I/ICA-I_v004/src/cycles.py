"""Directed 3-cycles of the Gaussian nesting graph (k = 2) and what they reveal."""
from fractions import Fraction as F
from itertools import product
from gaussian import ONE, PI, add, mul, conj, norm, ball, div, factor
from nesting import successors, predecessors

def v_pi(z):
    return dict(factor(z)).get(PI, 0)

def cycles_through(x):
    """All (y, z) with x -> y -> z -> x."""
    P = predecessors(x)
    return [(y, z) for y in successors(x) for z in P if y in predecessors(z)]

def count(x):
    return len(cycles_through(x))

def multiplier(N):
    """(N+1)^2 / N as a pair of Fractions (real, imaginary)."""
    A = add(N, ONE)
    num = mul(A, A)
    n = norm(N)
    t = mul(num, conj(N))
    return (F(t[0], n), F(t[1], n))

def rmul(p, q):
    return (p[0]*q[0] - p[1]*q[1], p[0]*q[1] + p[1]*q[0])

def ratio_triples(norm_bound=40):
    """Ordered triples of multipliers (rho1, rho2, rho3) with product 1.

    Labels run over every N with N(N+1) <= norm_bound, N != 0, -1. The proof of
    T23 shows that no solution has a label of larger norm."""
    labels = [N for N in ((a - 1, b) for a, b in ball(norm_bound)) if N not in ((0, 0), (-1, 0))]
    labels = sorted({N for N in labels})
    ms = sorted({multiplier(N) for N in labels})
    out = set()
    for a, b in product(ms, ms):
        ab = rmul(a, b)
        # third multiplier must be the inverse of ab
        n = ab[0]**2 + ab[1]**2
        inv = (ab[0] / n, -ab[1] / n)
        if inv in set(ms):
            out.add((a, b, inv))
    return sorted(out)

def pi_class(x):
    """Class of v_pi(x) read off from the cycle count: 0, 1, 2 (meaning 2 or 3), 4 (meaning >= 4)."""
    return {3: 0, 5: 1, 8: 2, 9: 4}[count(x)]

def first_vertex_counts(x):
    from collections import Counter
    return Counter(y for y, _ in cycles_through(x))

def double(x):
    """2x recovered from the graph near x, for v_pi(x) <= 3; None otherwise."""
    s = pi_class(x)
    if s == 4:
        return None
    cand = [y for y, n in first_vertex_counts(x).items() if n == 2]
    if s in (0, 1):
        return cand[0] if len(cand) == 1 else None
    nine = [y for y in cand if count(y) == 9]
    return nine[0] if len(nine) == 1 else None
