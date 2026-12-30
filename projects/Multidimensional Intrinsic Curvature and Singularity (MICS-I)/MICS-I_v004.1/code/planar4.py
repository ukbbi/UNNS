"""Exact threshold of a planar configuration of four points with relation a (all entries non-zero).

Profiles: levels d_{s0} >= d_{s1} >= d_{s2} >= d_{s3} = 0; rho = d1+d2-d0, V = (d1+d2)/2 (circuit formula, rank two,
a_{s3} != 0).  Writing d = (c0+c1+c2, c1+c2, c2, 0), the extreme profiles give

   (iii)  |y| < |x|, x, y of the same sign :        V/rho = |x| / (|x| - |y|)
   (iv)   (x1 + x2) y > 0 :                        V/rho = 1 + |y| / (2 |x1 + x2|)      (y the lowest label, x1, x2 the top two)

and q* is the minimum of these quantities (None if there is none: bounded curvature).
"""
from fractions import Fraction as F
import itertools


def planar_threshold(a):
    a = [F(x) for x in a]
    assert len(a) == 4 and all(a) and sum(a) == 0
    cands = []
    for x, y in itertools.permutations(range(4), 2):
        if a[x] * a[y] > 0 and abs(a[y]) < abs(a[x]):
            cands.append(abs(a[x]) / (abs(a[x]) - abs(a[y])))
    for y in range(4):
        rest = [i for i in range(4) if i != y]
        for x1, x2 in itertools.combinations(rest, 2):
            if (a[x1] + a[x2]) * a[y] > 0:
                cands.append(1 + abs(a[y]) / (2 * abs(a[x1] + a[x2])))
    return min(cands) if cands else None
