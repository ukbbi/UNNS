"""Closed degree formulas and the label coincidences for every k."""
from gaussian import UNITS, PI, mul, div, sub, power, factor, norm

def v_pi(z):
    return dict(factor(z)).get(PI, 0)

def divisor_count(z, m):
    """Number of d with d^m | z, associates counted separately."""
    r = 4
    for _, e in factor(z):
        r *= e // m + 1
    return r

def coincidences(k):
    """All unordered label pairs {M, N}, M != N, with equal multipliers."""
    out = set()
    for eta in UNITS:
        for eps in UNITS:
            if eps == eta or power(eta, k) != power(eps, k - 1):
                continue
            M = div(sub(eta, (1, 0)), sub(eps, eta))
            if M is None or M in ((0, 0), (-1, 0)):
                continue
            N = mul(eps, M)
            if N != M and N not in ((0, 0), (-1, 0)):
                out.add(frozenset((M, N)))
    return [tuple(sorted(p)) for p in out]

def out_degree(z, k=2):
    n = divisor_count(z, k - 1) - 1                       # label -1 excluded
    for M, N in coincidences(k):
        if div(z, power(M, k - 1)) is not None and div(z, power(N, k - 1)) is not None:
            n -= 1
    return n

def in_degree(z, k=2):
    n = divisor_count(z, k) - 1                           # d = 1 excluded
    for M, N in coincidences(k):
        if all(div(z, power((L[0] + 1, L[1]), k)) is not None for L in (M, N)):
            n -= 1
    return n
