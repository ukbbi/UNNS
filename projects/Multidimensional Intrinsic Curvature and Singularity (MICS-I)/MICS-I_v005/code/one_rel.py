"""Exact one-relation critical pair; no interpolation or triangulation.

The descending-level order cone has gaps g_j >= 0 and is cut by
sum_j (a_0+...+a_j) g_j = 0. Its extreme rays are single zero-sum
gaps and pairs of opposite-sign gaps. The MICS-I v001.1 circuit
formula is linear on each ordering cone. Extract critical rank exactly.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, accumulate
from functools import lru_cache
from math import gcd, lcm
from mics2_core import det, rank


@lru_cache(None)
def circuit_pair(a):
    assert len(a) >= 4 and all(a) and sum(a) == 0
    m = len(a)
    qbest = None
    kbest = 0
    for a_order in set(permutations(a)):
        sums = list(accumulate(a_order))[:-1]
        regular = m == 4 or sum(a_order[:3]) != 0
        rays = [(i, i, 1, 0) for i, s in enumerate(sums) if not s]
        rays += [(i, j, abs(sums[j]), abs(sums[i]))
                 for i, j in combinations(range(m - 1), 2)
                 if sums[i] * sums[j] < 0]
        best = None
        critical = []
        for i, j, x, y in rays:
            d = [x * (z <= i) + y * (z <= j) for z in range(m)]
            V2 = sum(d) - d[0]
            rho2 = (2 * (d[1] + d[2] - d[0]) if regular else
                    2*d[1] + d[2] + d[3] - 2*d[0])
            if rho2 <= 0:
                continue
            if best is None or V2*best[1] < best[0]*rho2:
                best, critical = (V2, rho2), []
            if V2*best[1] == best[0]*rho2:
                g = [0]*(m-1)
                g[i] += x
                g[j] += y
                critical.append(g)
        if best is None:
            continue
        if qbest is None or best[0]*qbest[1] < qbest[0]*best[1]:
            qbest, kbest = best, 0
        if best[0]*qbest[1] == qbest[0]*best[1]:
            kbest = max(kbest, rank(critical))
    return (F(*qbest), kbest) if qbest else (None, 0)


def relation(W):
    r = len(W[0])
    assert len(W) == r + 2 and rank([[1, *w] for w in W]) == r+1
    M = [[1, *w] for w in W]
    a = [(-1)**i * det(M[:i] + M[i+1:]) for i in range(len(W))]
    den = lcm(*(x.denominator for x in a))
    a = [int(x * den) for x in a]
    g = gcd(*a)
    return tuple(x//g for x in a)


def pair(W):
    a = tuple(x for x in relation(W) if x)
    assert len(a) >= 3
    if len(a) == 3:
        return None, 0  # collinear circuit, curvature excess zero; pyramids preserve it
    a = min(tuple(sorted(a)), tuple(sorted(-x for x in a)))
    q, k = circuit_pair(a)
    # A bounded non-zero circuit is distinct from a zero-excess circuit.
    for r in range(len(a)-1, len(W[0])+1):
        e = F(r, 2)
        if q is None or q > e:
            q, k = e, 1
        elif q == e:
            k += 1
    return q, k
