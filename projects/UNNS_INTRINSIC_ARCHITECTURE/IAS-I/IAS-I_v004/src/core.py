"""Step relation of the grammars G_k, and evaluation of the v003 formulas (copied unchanged from IAS-I v003).

The evaluators in the second part use only the covering relation (upper covers,
lower covers); integers serve as names of the states.
"""
from functools import lru_cache
from math import gcd, isqrt

_FACT = {1: {}}


def factor(n):
    f = _FACT.get(n)
    if f is None:
        f, m, p = {}, n, 2
        while p * p <= m:
            while m % p == 0:
                f[p] = f.get(p, 0) + 1
                m //= p
            p += 1 if p == 2 else 2
        if m > 1:
            f[m] = f.get(m, 0) + 1
        _FACT[n] = f
    return f


def divisors_of(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    return sorted(ds)


def labels(x, k=2):
    """All N with N^(k-1) dividing x."""
    return divisors_of({p: e // (k - 1) for p, e in factor(x).items()})


def step(x, N, k=2):
    """x * r_N for an admissible label N; the factorisation is composed from known parts."""
    q = x // N ** (k - 1)
    y = q * (N + 1) ** k
    if y not in _FACT:
        f = dict(factor(q))
        for p, e in factor(N + 1).items():
            f[p] = f.get(p, 0) + k * e
        _FACT[y] = f
    return y


@lru_cache(maxsize=200000)
def upper(x, k=2):
    return frozenset(step(x, N, k) for N in labels(x, k))


@lru_cache(maxsize=200000)
def lower(y, k=2):
    """Lower covers: y * (d-1)^(k-1) / d^k for d >= 2 with d^k dividing y."""
    f = factor(y)
    ds = divisors_of({p: e // k for p, e in f.items()})
    out = []
    for d in ds:
        if d < 2:
            continue
        w = y // d ** k * (d - 1) ** (k - 1)
        if w not in _FACT:
            g = dict(f)
            for p, e in factor(d).items():
                g[p] -= k * e
            for p, e in factor(d - 1).items():
                g[p] = g.get(p, 0) + (k - 1) * e
            _FACT[w] = {p: e for p, e in g.items() if e}
        out.append(w)
    return frozenset(out)


# ---------------------------------------------------------------- formulas (k = 2)

def count(x):
    return len(upper(x))


def share(u, v):
    """Sh(u,v): u and v have a common upper cover."""
    return not upper(u).isdisjoint(upper(v))


@lru_cache(maxsize=200000)
def sigma(x, v):
    """The formula of T2(i): true exactly when v = 4x."""
    if v not in upper(x):
        return False
    n = count(x)
    if n == 1:
        return True
    if n == 2:
        return count(v) in (4, 6)
    return all(share(u, v) for u in upper(x) if u != v)


def s_of(x):
    hits = [v for v in upper(x) if sigma(x, v)]
    assert len(hits) == 1, (x, hits)
    return hits[0]


@lru_cache(maxsize=200000)
def tau_not3(x, y):
    """T2(ii) restricted to states whose number of upper covers is not three."""
    if y not in upper(x):
        return False
    n = count(x)
    if n == 1:
        return True
    if n == 2:
        return not sigma(x, y)
    if n == 3:
        return False
    if sigma(x, y):
        return False
    s = s_of(x)
    return all(u == s for u in upper(x) if u != y and share(y, u))


@lru_cache(maxsize=200000)
def tau(x, y):
    """The formula of T2(ii): true exactly when y = (x+1)^2."""
    if count(x) != 3:
        return tau_not3(x, y)
    if y not in upper(x):
        return False
    if any(count(o) == 1 and sigma(o, x) for o in lower(x)):     # x = s(1) = 4
        return count(y) == 3
    if sigma(x, y):
        return False
    y1 = s_of(y)
    return any(tau_not3(w, y1) for w in lower(y1))


def t_of(x):
    hits = [y for y in upper(x) if tau(x, y)]
    assert len(hits) == 1, (x, hits)
    return hits[0]


def eta(x, w):
    """T3: true exactly when w = 2x+1."""
    y1 = s_of(t_of(x))
    return w in lower(y1) and tau(w, y1)


# ---------------------------------------------------------------- dyadic classes

def inv_s(z):
    return z // 4 if z >= 4 and z % 4 == 0 else None


def inv_h(z):
    return (z - 1) // 2 if z >= 3 and (z - 1) % 2 == 0 else None


def in_class(x, r, j):
    """The recursion of T4 for x = r (mod 2^j), through preimages under s, h and t only."""
    r %= 2 ** j
    if j == 0:
        return True
    odd = x == 1 or inv_h(x) is not None
    if j == 1:
        return odd == (r == 1)
    if r % 2 == 1:
        if x == 1:
            return r == 1
        y = inv_h(x)
        return y is not None and in_class(y, (r - 1) // 2, j - 1)
    if r % 4 == 0:
        y = inv_s(x)
        return y is not None and in_class(y, r // 4, j - 2)
    two_mod_four = (not odd) and inv_s(x) is None
    if not two_mod_four:
        return False
    if j == 2:
        return True
    w = inv_s(inv_h((x + 1) ** 2))
    return in_class(w, r * (r + 2) // 8, j - 2)


# ---------------------------------------------------------------- balls

def ball(x, radius, k):
    seen, front = {x: 0}, [x]
    for d in range(1, radius + 1):
        new = []
        for u in front:
            for v in upper(u, k) | lower(u, k):
                if v not in seen:
                    seen[v] = d
                    new.append(v)
        front = new
    return seen


def is_prime(n):
    return n >= 2 and all(n % p for p in range(2, isqrt(n) + 1))


def r_parts(n):
    """Numerator and denominator of r_n for k = 2 (already coprime)."""
    return (n + 1) ** 2, n


__all__ = [name for name in dir() if not name.startswith("_")]
