"""Shared code for AXA-I v002 (standard library only).

Nesting of degree k: x -> x (N+1)^k / N^(k-1), admissible when N^(k-1) | x.
k = 2 is the quadratic UNNS nesting; Gamma^+(x) is the set of its elementary continuations.
"""
import math
import random
import sys


# ------------------------------------------------------------ factorisation
def _is_probable_prime(n):
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n, rng):
    if n % 2 == 0:
        return 2
    while True:
        c = rng.randrange(1, n)
        x = y = rng.randrange(2, n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def factorize(n, _rng=random.Random(20261214)):
    out = {}
    for p in (2, 3, 5, 7, 11, 13):
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        q = stack.pop()
        if q == 1:
            continue
        if _is_probable_prime(q):
            out[q] = out.get(q, 0) + 1
            continue
        d = _rho(q, _rng)
        stack.extend([d, q // d])
    return out


def divisors_from_factorization(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    return sorted(ds)


def v2(n):
    return (n & -n).bit_length() - 1


# ------------------------------------------------------------ degrees and neighbourhoods
def D_formula(x, k=2):
    t = 1
    for e in factorize(x).values():
        t *= 1 + e // (k - 1)
    return t


def admissible_labels(x, k=2):
    """All N >= 1 with N^(k-1) | x, from the factorisation of x."""
    f = factorize(x)
    ds = [1]
    for p, e in f.items():
        m = e // (k - 1)
        ds = [d * p ** i for d in ds for i in range(m + 1)]
    return sorted(ds)


def step(x, N, k=2):
    num = x * (N + 1) ** k
    den = N ** (k - 1)
    assert num % den == 0
    return num // den


_nb = {}


def nbrs(x, k=2):
    key = (x, k)
    r = _nb.get(key)
    if r is None:
        r = tuple(sorted(step(x, N, k) for N in admissible_labels(x, k)))
        _nb[key] = r
    return r


def labelled_nbrs(x, k=2):
    return {N: step(x, N, k) for N in admissible_labels(x, k)}


# ------------------------------------------------------------ the relation U and the formula Sigma (k = 2)
def Uset(z):
    """{v in Gamma^+(z): every other u in Gamma^+(z) has a common out-neighbour with v}."""
    nb = nbrs(z)
    if len(nb) == 1:
        return {nb[0]}
    S = {u: set(nbrs(u)) for u in nb}
    inv = {}
    for u in nb:
        for y in S[u]:
            inv.setdefault(y, set()).add(u)
    out = set()
    for v in nb:
        cov = {v}
        for y in S[v]:
            cov |= inv[y]
        if len(cov) == len(nb):
            out.add(v)
    return out


def Sigma_set(x):
    """{v : E(x,v) and for all u in Gamma^+(x) there is w with U(u,w) and E(v,w)}."""
    nb = nbrs(x)
    res = set()
    Us = {u: Uset(u) for u in nb}
    for v in nb:
        nv = set(nbrs(v))
        if all(Us[u] & nv for u in nb):
            res.add(v)
    return res


# ------------------------------------------------------------ histories (k = 2), tuple keys
_roots = {}


def odd_square_roots(a):
    r = _roots.get(a)
    if r is None:
        r = [1]
        for p, e in factorize(a).items():
            r = [x * p ** i for x in r for i in range(e // 2 + 1)]
        _roots[a] = r
    return r


def history_totals(kmax):
    """F(2^k) = 1 + H(2^k), k = 0..kmax (odd-core recursion, memo keyed by the tuple (k, a))."""
    memo = {}
    sys.setrecursionlimit(1000000)

    def F(k, a):
        key = (k, a)
        v = memo.get(key)
        if v is not None:
            return v
        tot = 1
        for t in odd_square_roots(a):
            c = a // (t * t)
            if t > 1:
                u = t - 1
                h = v2(u)
                tot += F(k + h, c * (u >> h))
            for j in range(1, k // 2 + 1):
                tot += F(k - 2 * j, c * ((t << j) - 1))
        memo[key] = tot
        return tot

    return [F(k, 1) for k in range(kmax + 1)]


# ------------------------------------------------------------ structural rhythm (T08)
def rhythm_degrees(k, a, m, L):
    """D_k(2^(kn) 2^a m), n = 0..L, from the closed form C (1 + n + floor((a+n)/(k-1)))."""
    C = D_formula(m, k) if m > 1 else 1
    return [C * (1 + n + (a + n) // (k - 1)) for n in range(L + 1)]


def decode_rhythm(deg):
    """Recover (k, C, a mod (k-1)) from a degree sequence along the label-1 trajectory.
    Needs two double increments for k >= 3, or a constant increment sequence for k = 2."""
    inc = [deg[i + 1] - deg[i] for i in range(len(deg) - 1)]
    if len(set(inc)) == 1:
        return 2, inc[0] // 2, 0
    C = min(inc)
    dbl = [i for i, d in enumerate(inc) if d == 2 * C]
    if len(dbl) < 2:
        return None
    k = dbl[1] - dbl[0] + 1
    return k, C, (k - 2 - dbl[0]) % (k - 1)
