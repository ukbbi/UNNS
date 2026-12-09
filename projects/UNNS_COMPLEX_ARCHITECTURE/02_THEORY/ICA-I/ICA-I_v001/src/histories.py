"""Constructive admissible histories (k = 2), and unit histories for every k.

A history is a list of labels. Because N | z implies N | c z, a label list
that is admissible from x is admissible from c x and ends at c times the end.
"""
from functools import lru_cache
from gaussian import (UNITS, ONE, PI, add, mul, conj, norm, div, factor)
from nesting import step

def replay(z, labels, k=2):
    """Replay exactly; raise on the first inadmissible label. Returns all states."""
    states = [z]
    for N in labels:
        z = step(z, N, k)
        if z is None:
            raise ValueError("inadmissible label %r" % (N,))
        states.append(z)
    return states

def unit_rotation(u):
    """A history 1 -> u (k = 2) of length at most 3."""
    return {(1, 0): [],
            (0, 1): [(0, 1), (-1, 1), (-1, 1)],
            (-1, 0): [(0, 1), (-2, 0)],
            (0, -1): [(0, 1), (-1, -1), (-1, -1)]}[u]

def unit_history_k(k):
    """A history 1 -> i of length 2k - 1, valid for every k >= 2."""
    return [(0, -1)] * (k - 1) + [(-1, 1)] * k

def _best_unit(rho):
    """Unit e minimising N(rho + e)."""
    return min(UNITS, key=lambda e: norm(add(rho, e)))

@lru_cache(maxsize=None)
def down_prime(rho):
    """History from the prime rho to a unit (length <= N(rho))."""
    if norm(rho) == 2:
        # (1+i)-associate: multiplier (1+i)^-1 up to a unit, one step
        return (((-1, -1),))
    e = _best_unit(rho)
    labels = [mul(conj(e), rho)]            # rho -> conj(e) (rho + e)^2
    state = step(rho, labels[0])
    labels += list(down(state))
    return tuple(labels)

@lru_cache(maxsize=None)
def down(z):
    """History from z to some unit: one prime factor is removed at a time."""
    labels, state = [], z
    while norm(state) > 1:
        # even factors first, then the largest remaining prime
        primes = [q for q, _ in factor(state)]
        q = PI if PI in primes else max(primes, key=norm)
        h = down_prime(q)
        states = replay(state, h)
        labels += list(h)
        state = states[-1]
    return tuple(labels)

def end(z, labels, k=2):
    return replay(z, labels, k)[-1]

@lru_cache(maxsize=None)
def up_prime(rho):
    """History from 1 to an associate of the prime rho (length <= 3 N(rho))."""
    if norm(rho) == 2:
        return ((0, 1), (-1, 1))            # 1 -> 2 -> associate of 1+i
    e = _best_unit(rho)
    b = add(rho, e)
    labels = list(up(b))                    # 1 -> v b with v a unit
    state = end(ONE, labels)
    v = div(state, b)
    # label N = -conj(e) b divides v b and gives a unit multiple of rho^2
    N = mul((-conj(e)[0], -conj(e)[1]), b)
    labels.append(N)
    state = step(state, N)
    # rho^2 -> rho by scaling the descent of rho
    labels += list(down_prime(rho))
    return tuple(labels)

@lru_cache(maxsize=None)
def up(z):
    """History from 1 to an associate of z."""
    labels = []
    for q, e in factor(z):
        for _ in range(e):
            labels += list(up_prime(q))
    return tuple(labels)

def history(z, w):
    """An exact admissible history z -> w (k = 2)."""
    labels = list(down(z))
    u = end(z, labels)                      # a unit
    h = list(up(w))
    v = div(end(ONE, h), w)                 # 1 -> v w
    # need u -> r with r v = 1, then r -> r v w = w
    r = conj(v)
    rot = unit_rotation(div(r, u))
    return labels + rot + h
