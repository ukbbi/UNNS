"""Exhaustive search for induced embeddings of a ball B_R(x) of the cover graph of G_2 (Certificate F12)."""
from core import ball, lower, upper

_CACHE = {}


def _build(x, R):
    if (x, R) not in _CACHE:
        B = ball(x, R, 2)
        A = {u: frozenset(v for v in upper(u, 2) if v in B) for u in B}
        P = {u: set() for u in B}
        for u in A:
            for v in A[u]:
                P[v].add(u)
        _CACHE[x, R] = (B, A, P)
    return _CACHE[x, R]


def search(x, y, R, limit, moved=True):
    """Is there an induced embedding of B_R(x) taking x to y (and, if `moved`, 4x elsewhere than 4y)?
    Returns ('yes' | 'no' | 'limit', number of search nodes, map or None). 'no' is exhaustive."""
    B, A, P = _build(x, R)
    if len(upper(y, 2)) < len(A[x]) or len(lower(y, 2)) < len(P[x]):
        return "no", 0, None
    f, used, nodes = {x: y}, {y}, [0]

    def candidates(u):
        s = None
        for v in A[u]:
            if v in f:
                t = lower(f[v], 2)
                s = t if s is None else s & t
        for v in P[u]:
            if v in f:
                t = upper(f[v], 2)
                s = t if s is None else s & t
        out = []
        for w in s:
            if w in used or (moved and u == 4 * x and w == 4 * y):
                continue
            U, L = upper(w, 2), lower(w, 2)
            if len(U) < len(A[u]) or len(L) < len(P[u]):
                continue
            if all((v in A[u]) == (z in U) and (v in P[u]) == (z in L) for v, z in f.items()):
                out.append(w)
        return out

    def go(front):
        if len(f) == len(B):
            return True
        nodes[0] += 1
        if nodes[0] > limit:
            raise TimeoutError
        best = None
        for u in sorted(front, key=lambda z: (B[z], -sum(v in f for v in A[z] | P[z]), z)):
            cs = candidates(u)
            if best is None or len(cs) < len(best[1]):
                best = (u, cs)
            if len(cs) <= 1:
                break
        u, cs = best
        for w in sorted(cs):
            f[u] = w
            used.add(w)
            if go((front | {v for v in A[u] | P[u] if v not in f}) - {u}):
                return True
            del f[u]
            used.discard(w)
        return False

    try:
        found = go(set(A[x]) | P[x])
    except TimeoutError:
        return "limit", nodes[0], None
    return ("yes" if found else "no"), nodes[0], (dict(f) if found else None)


def first_exclusion(x, y, rmax=4, limit=200000):
    """Smallest R <= rmax at which the search with moved translation is exhaustively empty.
    Returns (R, None) if excluded, else (None, reason)."""
    for R in range(1, rmax + 1):
        status = search(x, y, R, limit)[0]
        if status == "no":
            return R, None
        if status == "limit":
            return None, f"search limit at radius {R}"
    return None, f"embeddings of the ball exist up to radius {rmax}"
