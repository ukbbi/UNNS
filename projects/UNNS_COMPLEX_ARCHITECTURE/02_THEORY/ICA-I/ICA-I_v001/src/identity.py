"""Neighbourhood signatures, colour refinement and the forced-vertex closure."""
from gaussian import UNITS, norm
from nesting import successors, predecessors

def signature(z, k=2):
    return (len(successors(z, k)), len(predecessors(z, k)))

def forced_candidates(z, fixed, k=2):
    """Vertices that an automorphism fixing `fixed` pointwise can send z to."""
    C = None
    for a in successors(z, k):
        if a in fixed:
            C = predecessors(a, k) if C is None else C & predecessors(a, k)
    for b in predecessors(z, k):
        if b in fixed:
            C = successors(b, k) if C is None else C & successors(b, k)
    if C is None:
        return None
    s = signature(z, k)
    return [c for c in C if signature(c, k) == s and (c == z or c not in fixed)]

def closure(work, k=2, stop=None):
    """Vertices forced to be fixed once the four units are fixed."""
    fixed, order = set(UNITS), []
    work = sorted(work, key=lambda z: (norm(z), z))
    changed = True
    while changed and not (stop and stop <= fixed):
        changed = False
        for z in work:
            if z not in fixed and forced_candidates(z, fixed, k) == [z]:
                fixed.add(z)
                order.append(z)
                changed = True
    return fixed, order
