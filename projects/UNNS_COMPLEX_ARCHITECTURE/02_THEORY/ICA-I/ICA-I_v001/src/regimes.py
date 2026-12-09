"""Restricted label grammars."""
from gaussian import div, norm, factor, divisors, PI, ONE
from nesting import step

DYADIC = ((1, 0), (0, 1), (0, -1), (-1, 1), (-1, -1))

def odd_part(z):
    """z with every factor 1+i removed, normalised up to units."""
    while div(z, PI) is not None:
        z = div(z, PI)
    a, b = z
    return max(((a, b), (-b, a), (-a, -b), (b, -a)))

def is_two_power_label(N):
    n = norm(N)
    return N not in ((0, 0), (-1, 0)) and n & (n - 1) == 0

def successors_in(z, allowed, k=2):
    out = {}
    for N in divisors(z):
        if allowed(N):
            t = step(z, N, k)
            if t is not None:
                out[N] = t
    return out
