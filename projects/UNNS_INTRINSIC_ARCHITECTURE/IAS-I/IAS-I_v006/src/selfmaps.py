"""The self-embeddings constructed in IAS-I v006 and a test of the induced property."""
from math import isqrt

from core import factor, lower, upper


def squarefree(n):
    return all(e == 1 for e in factor(n).values())


def root_family(q, k):
    """Theorem T2."""
    return lambda x: (2 * q - 1) ** (k - 1) if x == 1 else q ** k * x


def leaf_set_map(L, q, k):
    """Theorem T3: the states of L (squarefree, prime to q(2q-1)) are multiplied by (2q-1)^(k-1)."""
    return lambda x: x * (2 * q - 1) ** (k - 1) if x in L else q ** k * x


def one_leaf(x, k):
    """Theorem T4."""
    return lambda z: (2 * x - 1) ** (k - 1) if z == x else x ** (k - 1) * z


def exceptional(c, d):
    """Theorem T11 (k = 2)."""
    return lambda x: 4 * c * (d - 1) // (d * d) if x == 1 else c * x


def admissible_d(c):
    return [d for d in range(2, isqrt(4 * c) + 1) if (4 * c) % (d * d) == 0 and (d == 2 or d >= 5)]


def induced_on(f, V, k):
    """f is injective on V and, for u, v in V, u is covered by v iff f(u) is covered by f(v)."""
    img = {v: f(v) for v in V}
    inv = {w: v for v, w in img.items()}
    if len(inv) != len(img):
        return False, "not injective"
    for v in V:
        after = {inv[z] for z in upper(img[v], k) if z in inv}
        before = {z for z in upper(v, k) if z in img}
        if after != before:
            return False, (v, img[v], sorted(before), sorted(after))
    return True, len(img)


def neighbours(y, k):
    return upper(y, k) | lower(y, k)
