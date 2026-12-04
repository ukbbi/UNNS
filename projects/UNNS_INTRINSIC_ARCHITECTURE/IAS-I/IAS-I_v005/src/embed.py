"""Induced embeddings between finite directed graphs, pointed balls, and exact reachability."""
from core import ball, lower, upper


def pointed_ball(x, R, k):
    """(vertices with distance, successor sets) of the induced ball of radius R about x in the cover graph."""
    B = ball(x, R, k)
    return B, {u: {v for v in upper(u, k) if v in B} for u in B}


def finite_ball(adj, x, R):
    """The same for a finite directed graph given by successor sets."""
    pred = {u: set() for u in adj}
    for u in adj:
        for v in adj[u]:
            pred[v].add(u)
    B, front = {x: 0}, [x]
    for d in range(1, R + 1):
        new = []
        for u in front:
            for v in adj[u] | pred[u]:
                if v not in B:
                    B[v] = d
                    new.append(v)
        front = new
    return B, {u: {v for v in adj[u] if v in B} for u in B}


def embeddings(A, a, T, t, limit=1):
    """Induced embeddings of the connected pointed digraph (A, a) into the digraph T sending a to t.
    A and T are successor-set dictionaries. Returns up to `limit` maps."""
    Ap = {u: set() for u in A}
    for u in A:
        for v in A[u]:
            Ap[v].add(u)
    Tp = {u: set() for u in T}
    for u in T:
        for v in T[u]:
            Tp[v].add(u)

    def fits(u, w):
        return len(A[u]) <= len(T[w]) and len(Ap[u]) <= len(Tp[w]) and ((u in A[u]) == (w in T[w]))

    order, parent = [a], {a: None}
    for u in order:
        for v in sorted(A[u] | Ap[u], key=lambda z: (-len(A[z]) - len(Ap[z]), z)):
            if v not in parent:
                parent[v] = u
                order.append(v)
    assert len(order) == len(A), "pattern must be connected"
    found, f, used = [], {}, set()

    def go(i):
        if i == len(order):
            found.append(dict(f))
            return len(found) >= limit
        u = order[i]
        if i == 0:
            cand = [t]
        else:
            p = parent[u]
            cand = T[f[p]] if u in A[p] else Tp[f[p]]
        for w in sorted(cand):
            if w in used or not fits(u, w):
                continue
            if all((v in A[u]) == (f[v] in T[w]) and (u in A[v]) == (w in T[f[v]]) for v in f):
                f[u] = w
                used.add(w)
                if go(i + 1):
                    return True
                del f[u]
                used.discard(w)
        return False

    go(0)
    return found


def reaches(x, y, k):
    """Exact: is there a non-empty sequence of legal steps from x to y?  Steps increase the state."""
    seen, stack = set(), [x]
    while stack:
        u = stack.pop()
        for v in upper(u, k):
            if v == y:
                return True
            if v < y and v not in seen:
                seen.add(v)
                stack.append(v)
    return False


def first_obstruction(x, y, k, rmax):
    """Least R <= rmax such that (B_R(x), x) has no induced embedding into (B_R(y), y), else None."""
    for R in range(1, rmax + 1):
        _, A = pointed_ball(x, R, k)
        _, T = pointed_ball(y, R, k)
        if len(A) > len(T) or not embeddings(A, x, T, y):
            return R
    return None
