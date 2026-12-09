"""Cover graphs G_k, pointed balls and their comparison. Used by the Part V checks and figures.
Needs sympy and networkx."""
from functools import lru_cache
import networkx as nx
from sympy import factorint


def _roots(x, e):
    """All d >= 1 with d**e dividing x."""
    ds = [1]
    for p, a in factorint(x).items():
        ds = [d * p ** i for d in ds for i in range(a // e + 1)]
    return ds


@lru_cache(maxsize=None)
def up(x, k):
    return tuple(sorted(x // N ** (k - 1) * (N + 1) ** k for N in _roots(x, k - 1)))


@lru_cache(maxsize=None)
def down(x, k):
    return tuple(sorted(x // d ** k * (d - 1) ** (k - 1) for d in _roots(x, k) if d > 1))


@lru_cache(maxsize=None)
def ball(x, R, k, limit=4000):
    dist, front = {x: 0}, [x]
    for r in range(1, R + 1):
        new = []
        for u in front:
            for v in up(u, k) + down(u, k):
                if v not in dist:
                    dist[v] = r
                    new.append(v)
        front = new
        if len(dist) > limit:
            raise OverflowError
    G = nx.DiGraph()
    G.add_nodes_from((u, {"d": d}) for u, d in dist.items())
    G.add_edges_from((u, v) for u in dist for v in up(u, k) if v in dist)
    return G


def same(x, y, R, k):
    """Are the pointed balls of radius R about x and y isomorphic?"""
    A, B = ball(x, R, k), ball(y, R, k)
    if A.number_of_nodes() != B.number_of_nodes() or A.number_of_edges() != B.number_of_edges():
        return False
    key = lambda G: sorted((d, G.in_degree(u), G.out_degree(u)) for u, d in G.nodes(data="d"))
    if key(A) != key(B):
        return False
    return nx.is_isomorphic(A, B, node_match=lambda a, b: a["d"] == b["d"])


def radius(x, y, k, Rmax):
    """Least R <= Rmax at which the pointed balls differ, or None."""
    for R in range(Rmax + 1):
        if not same(x, y, R, k):
            return R
    return None


def classes(states, R, k):
    out = []
    for x in states:
        for c in out:
            if same(c[0], x, R, k):
                c.append(x)
                break
        else:
            out.append([x])
    return out
