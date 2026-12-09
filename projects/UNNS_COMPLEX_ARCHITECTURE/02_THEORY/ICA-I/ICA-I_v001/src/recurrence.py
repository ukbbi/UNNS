"""Cycles and exact shortest histories."""
from nesting import successors, predecessors

def distance(a, b, k=2, limit=14, budget=400000):
    """Exact directed distance a -> b by bidirectional search (None if over budget)."""
    if a == b:
        return 0
    F, B = {a: 0}, {b: 0}
    ff, bf = [a], [b]
    df = db = 0
    best = None
    while df + db < limit and ff and bf:
        forward = len(ff) <= len(bf) * 3
        front, seen, other = (ff, F, B) if forward else (bf, B, F)
        d = (df if forward else db) + 1
        nxt = []
        for x in front:
            for y in (successors(x, k) if forward else predecessors(x, k)):
                if y in other:
                    c = d + other[y]
                    best = c if best is None else min(best, c)
                if y not in seen:
                    seen[y] = d
                    nxt.append(y)
            if len(seen) > budget:
                return None
        if forward:
            ff, df = nxt, d
        else:
            bf, db = nxt, d
        if best is not None and best <= df + db:
            return best
    return best

def shortest_cycle(z, k=2, limit=6):
    best = None
    for s in successors(z, k):
        d = 0 if s == z else distance(s, z, k, limit)
        if d is not None:
            best = d + 1 if best is None else min(best, d + 1)
    return best

def two_cycle_certificate(bound=6):
    """All Gaussian a with |a| < bound for which (a^2-3a+1)(a^2+a+1) is a square.

    A closed history of length two needs such an a = (N+1)(M+1) with a^2 = NM."""
    from gaussian import mul, add, ball
    hits = []
    sq = {mul(y, y) for y in ball(4000)} | {(0, 0)}
    for a in ball(bound * bound - 1) + [(0, 0)]:
        a2 = mul(a, a)
        p = add(add(a2, (-3*a[0], -3*a[1])), (1, 0))
        q = add(add(a2, a), (1, 0))
        if mul(p, q) in sq:
            # N, M are roots of t^2 - (a - a^2 - 1) t + a^2
            s = (a[0] - a2[0] - 1, a[1] - a2[1])
            roots = [N for N in ball(2000)
                     if add(mul(N, N), (-mul(s, N)[0] + a2[0], -mul(s, N)[1] + a2[1])) == (0, 0)]
            hits.append((a, [N for N in roots if N != (-1, 0)]))
    return hits
