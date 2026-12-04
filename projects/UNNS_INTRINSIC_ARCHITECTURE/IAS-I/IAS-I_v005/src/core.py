"""Step relation of the grammars G_k and finite balls (taken from IAS-I v004, formula evaluators omitted)."""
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
