"""The dyadic component C of the triangular subgraph, built from the coordinate law (T37).

States are (k, n), k in Z/4, n >= 0, standing for i^k pi^n a.  Edges (multiplier, change of k, change of n,
smallest admissible n):
    x2: (-1, +2, 0)   x4: (+2, +4, 0)   x(-1/2): (-1, -2, 2)   x pi/2: (+1, -1, 1)   x pibar/2: (0, -1, 1)
The graph is truncated at level LMAX; statements are tested only at levels whose whole relevant
neighbourhood lies below the truncation.
"""
from relational import Graph
import relational as R

LAW = (("2", -1, 2, 0), ("4", 2, 4, 0), ("-1/2", -1, -2, 2), ("pi/2", 1, -1, 1), ("pibar/2", 0, -1, 1))

class Component:
    def __init__(self, lmax=40):
        self.lmax = lmax
        self.S, self.P = {}, {}
        for n in range(lmax + 1):
            for k in range(4):
                self.S[(k, n)] = set(); self.P[(k, n)] = set()
        for n in range(lmax + 1):
            for k in range(4):
                for name, dk, dn, nmin in LAW:
                    m = n + dn
                    if n >= nmin and 0 <= m <= lmax:
                        t = ((k + dk) % 4, m)
                        self.S[(k, n)].add(t); self.P[t].add((k, n))
        self.graph = Graph(lambda x: frozenset(self.S[x]), lambda x: frozenset(self.P[x]))
    def states(self, nmax):
        return [(k, n) for n in range(nmax + 1) for k in range(4)]

def R_map(t):
    return lambda s: ((s[0] + t) % 4, s[1])
def S_map(t):
    return lambda s: ((t - s[0] - s[1]) % 4, s[1])

def is_automorphism(f, comp, nmax):
    """f preserves the edge relation among states of level <= nmax (both ends inside)."""
    for n in range(nmax + 1):
        for k in range(4):
            x = (k, n)
            img = {f(y) for y in comp.S[x] if y[1] <= nmax}
            if img != {y for y in comp.S[f(x)] if y[1] <= nmax}:
                return False
    return True

def extensions_from_level0(comp, nmax):
    """For every permutation sigma_0 of level 0 count the level-preserving automorphisms of the
    truncated component (levels <= nmax) restricting to it, building each sigma_n from sigma_{n-1} by the
    descent rule {sigma_{n-1}(j), sigma_{n-1}(j+1)} = {s, s+1} and then testing all edges."""
    from itertools import permutations
    result = {}
    for p0 in permutations(range(4)):
        sig = [p0]; ok = True
        for n in range(1, nmax + 1):
            prev = sig[-1]; cand = []
            for p in permutations(range(4)):
                if all({prev[j], prev[(j + 1) % 4]} == {p[j], (p[j] + 1) % 4} for j in range(4)):
                    cand.append(p)
            if len(cand) != 1 and not (len(cand) == 0):
                result[p0] = ("ambiguous", n); ok = False; break
            if not cand:
                result[p0] = ("no extension", n); ok = False; break
            sig.append(cand[0])
        if ok:
            f = lambda s, sig=sig: (sig[s[1]][s[0]], s[1])
            result[p0] = ("extends", is_automorphism(f, comp, nmax))
    return result
