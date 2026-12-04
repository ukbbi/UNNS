"""The dyadic dynamics D of IAS-I v004 (arithmetic form and covering-relation form),
and the walks used in the proof of T5."""
from core import eta, lower, s_of, sigma, t_of


def D(x):
    """Return (symbol, D x) for a positive integer x."""
    if x == 1:
        return "E", 1
    if x % 2 == 1:
        return "O", (x - 1) // 2
    if x % 4 == 0:
        return "Z", x // 4
    return "T", x * (x + 2) // 8


def code(x, length):
    out = []
    for _ in range(length):
        a, x = D(x)
        out.append(a)
    return "".join(out)


def v2(n):
    return (n & -n).bit_length() - 1


def first_difference(x, y, limit):
    for i in range(limit):
        a, x = D(x)
        b, y = D(y)
        if a != b:
            return i
    return None


# ------------------------------------------------- the same map through covers only

def s_inverse(x):
    """The state y with 4y = x, found among the lower covers of x, or None."""
    hits = [y for y in lower(x) if sigma(y, x)]
    assert len(hits) <= 1
    return hits[0] if hits else None


def D_by_covers(x, candidates):
    """Evaluate the first-order definition of D at x, searching the given candidate values."""
    if x == 1:
        return "E", [1]
    odd = [y for y in candidates if eta(y, x)]                    # h(y) = x
    if odd:
        return "O", odd
    q = s_inverse(x)
    if q is not None:
        return "Z", [q]
    tx = t_of(x)
    return "T", [y for y in candidates if eta(s_of(y), tx)]       # h(s(y)) = t(x)


# ------------------------------------------------- index set and walks (states 4^n)

def index_add(a, b):
    """Walk (u, v) -> (4u, v/4) from (a, b) until v = 1; all moves through the formula for 4x."""
    while b != 1:
        a, b = s_of(a), s_inverse(b)
        assert b is not None
    return a


def index_mul(a, b):
    """Walk (u, v) -> (Add(u, a), v/4) from (1, b) until v = 1."""
    u = 1
    while b != 1:
        u, b = index_add(u, a), s_inverse(b)
        assert b is not None
    return u
