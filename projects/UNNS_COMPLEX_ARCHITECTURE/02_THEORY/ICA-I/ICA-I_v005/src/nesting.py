"""Elementary nesting grammar z -> z (N+1)^k / N^(k-1) on Z[i] \\ {0}."""
from functools import lru_cache
from gaussian import add, sub, mul, div, power, divisors, ONE

def step(z, N, k=2):
    """Result of one nesting, or None when the label is not admissible."""
    if N in ((0, 0), (-1, 0)):
        return None
    q = div(z, power(N, k - 1))
    if q is None:
        return None
    return mul(q, power(add(N, ONE), k))

@lru_cache(maxsize=200000)
def successors(z, k=2):
    out = set()
    for N in divisors(z):
        t = step(z, N, k)
        if t is not None:
            out.add(t)
    return frozenset(out)

@lru_cache(maxsize=200000)
def predecessors(z, k=2):
    """y -> z with label N = d - 1; admissible exactly when d^k divides z."""
    out = set()
    for d in divisors(z):
        if d == ONE:
            continue
        q = div(z, power(d, k))
        if q is not None:
            out.add(mul(q, power(sub(d, ONE), k - 1)))
    return frozenset(out)
