"""Dihedral action, the two uniqueness theorems and the rigidity base case."""
from gaussian import UNITS, ONE, add, sub, mul, conj, norm, ball
from nesting import successors, predecessors

def dihedral():
    maps = []
    for u in UNITS:
        maps.append(lambda z, u=u: mul(u, z))
        maps.append(lambda z, u=u: mul(u, conj(z)))
    return maps

def pred_witnesses(w):
    """v_e = conj(e) (w + e)^2."""
    return [mul(conj(e), mul(add(w, e), add(w, e))) for e in UNITS]

def succ_witnesses(w):
    """y_e = e (w - e)."""
    return [mul(e, sub(w, e)) for e in UNITS]

def common_predecessors(w):
    S = None
    for v in pred_witnesses(w):
        S = predecessors(v) if S is None else S & predecessors(v)
    return S

def common_successors(w):
    S = None
    for y in succ_witnesses(w):
        S = successors(y) if S is None else S & successors(y)
    return S

def norm5_targets():
    out = set()
    for w in ball(5):
        if norm(w) == 5:
            out.add(w)
            for e in UNITS:
                out.add(mul(e, mul(w, w)))
    return out

def base_certificate():
    from identity import closure
    from nesting import successors, predecessors
    work = set()
    for z in ball(30):
        work.add(z)
        work |= successors(z) | predecessors(z)
    work |= norm5_targets()
    fixed, order = closure(work, stop=norm5_targets())
    assert norm5_targets() <= fixed
    # keep only the dependency cone of the targets, in derivation order
    rank = {z: n for n, z in enumerate(order)}
    need = set()
    stack = list(norm5_targets())
    while stack:
        z = stack.pop()
        if z in need or z not in rank:
            continue
        need.add(z)
        for x in successors(z) | predecessors(z):
            if x in rank and rank[x] < rank[z]:
                stack.append(x)
    return [z for z in order if z in need]
