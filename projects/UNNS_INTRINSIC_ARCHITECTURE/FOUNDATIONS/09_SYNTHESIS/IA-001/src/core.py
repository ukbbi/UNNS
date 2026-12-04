"""IA-001 verification core.

Written from the definitions only (Definition 2.1 and 2.2 of the primary source);
no code is shared with the source release.  Standard library, exact integers.

Transition:  T_N(x) = x (N+1)^2 / N,   legal iff N | x.
Graph G_S:   edges {kN, k(N+1)^2}, k >= 1, N in S.   S = None means all N >= 1.
"""
from fractions import Fraction
from functools import lru_cache
from math import gcd, log
import random

# ---------------------------------------------------------------- arithmetic
_SMALL = [p for p in range(2, 1000) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def is_prime(n):
    if n < 2:
        return False
    for p in _SMALL[:25]:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # deterministic for n < 3.3e24 with these bases
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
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


def _rho(n):
    rnd = random.Random(n)
    while True:
        c = rnd.randrange(1, n)
        x = y = rnd.randrange(0, n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d


@lru_cache(maxsize=1 << 20)
def factor(n):
    """Prime factorisation as a tuple of (p, e)."""
    assert n >= 1
    out = {}
    for p in _SMALL:
        if p * p > n:
            break
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
        else:
            d = _rho(m)
            stack += [d, m // d]
    return tuple(sorted(out.items()))


def divisors(n):
    ds = [1]
    for p, e in factor(n):
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    return sorted(ds)


def v(p, n):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def r(N):
    return Fraction((N + 1) ** 2, N)


def T(N, x):
    assert x % N == 0, "illegal branch"
    return x // N * (N + 1) ** 2


# ---------------------------------------------------------------- the graph
def in_S(N, S):
    return True if S is None else (S(N) if callable(S) else N in S)


def up(x, S=None):
    if S is None or callable(S):
        return [T(N, x) for N in divisors(x) if in_S(N, S)]
    return [T(N, x) for N in sorted(S) if x % N == 0]


def down(x, S=None):
    """y with y = k N, x = k (N+1)^2, i.e. (N+1)^2 | x."""
    if S is None or callable(S):
        return [x // (q * q) * (q - 1) for q in divisors(x)
                if q >= 2 and x % (q * q) == 0 and in_S(q - 1, S)]
    return [x // (N + 1) ** 2 * N for N in sorted(S) if x % (N + 1) ** 2 == 0]


def neighbours(x, S=None):
    return up(x, S) + down(x, S)


def ball(x, radius, S=None):
    dist = {x: 0}
    layer = [x]
    for d in range(1, radius + 1):
        nxt = []
        for a in layer:
            for b in neighbours(a, S):
                if b not in dist:
                    dist[b] = d
                    nxt.append(b)
        layer = nxt
    return dist


def distance(a, b, S=None, cap=14):
    """Exact graph distance by level-synchronised bidirectional search.
    Returns None if the distance exceeds `cap`."""
    if a == b:
        return 0
    D = [{a: 0}, {b: 0}]
    L = [[a], [b]]
    depth = [0, 0]
    while depth[0] + depth[1] < cap:
        i = 0 if len(L[0]) <= len(L[1]) else 1
        nxt, best = [], None
        for u in L[i]:
            for w in neighbours(u, S):
                if w not in D[i]:
                    D[i][w] = depth[i] + 1
                    nxt.append(w)
                    if w in D[1 - i]:
                        t = depth[i] + 1 + D[1 - i][w]
                        best = t if best is None else min(best, t)
        depth[i] += 1
        L[i] = nxt
        if best is not None:
            return best
        if not nxt:
            return None
    return None


def induced(vertices, S=None):
    V = set(vertices)
    return {a: sorted(set(b for b in neighbours(a, S) if b in V)) for a in V}


# ---------------------------------------------------------------- nonbacktracking
def nb_radius(adj, iters=20000, tol=1e-12):
    """Collatz-Wielandt enclosure (lo, hi) of rho(B) from power iteration on B + I,
    taken componentwise (rho of a graph is the maximum over its components).
    Leaves are pruned first; trees and forests return (0, 0)."""
    adj = {a: set(n) for a, n in adj.items()}
    leaves = [a for a in adj if len(adj[a]) <= 1]
    while leaves:                       # leaves carry no cycle: rho(B) unchanged
        a = leaves.pop()
        if a not in adj:
            continue
        for b in adj.pop(a):
            adj[b].discard(a)
            if len(adj[b]) <= 1:
                leaves.append(b)
    best, seen = (0.0, 0.0), set()
    for s0 in adj:
        if s0 in seen or not adj[s0]:
            continue
        comp, stack = [s0], [s0]
        seen.add(s0)
        while stack:
            for b in adj[stack.pop()]:
                if b not in seen:
                    seen.add(b)
                    comp.append(b)
                    stack.append(b)
        lo, hi = _component_radius(adj, comp, iters, tol)
        best = (max(best[0], lo), max(best[1], hi))
    return best


def _component_radius(adj, comp, iters, tol):
    E = [(a, b) for a in comp for b in adj[a]]
    if len(E) == 2 * len(comp):          # a single cycle
        return (1.0, 1.0)
    idx = {e: i for i, e in enumerate(E)}
    succ = [[idx[(b, c)] for c in adj[b] if c != a] for a, b in E]
    x = [1.0] * len(E)
    lo = hi = 0.0
    for it in range(iters):
        y = [x[i] + sum(x[j] for j in succ[i]) for i in range(len(E))]
        ratios = [y[i] / x[i] for i in range(len(E))]
        lo, hi = min(ratios) - 1, max(ratios) - 1
        m = max(y)
        x = [t / m for t in y]
        if hi - lo < tol:
            break
    return (lo, hi)


def det_exact(M):
    M = [row[:] for row in M]
    n, det = len(M), Fraction(1)
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = -det
        det *= M[c][c]
        inv = 1 / M[c][c]
        for i in range(c + 1, n):
            if M[i][c] != 0:
                f = M[i][c] * inv
                for j in range(c, n):
                    if M[c][j] != 0:
                        M[i][j] -= f * M[c][j]
    return det


def cubic_root(m):
    lo, hi = 0.0, m + 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid ** 3 - mid ** 2 + mid < m else (lo, mid)
    return lo


def book(x, pages=None):
    """F(x) as an adjacency dict, built from the declared edge list."""
    if pages is None:
        pages = [N for N in divisors(x) if N >= 2]
    adj = {}

    def edge(a, b):
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)

    edge(x, 4 * x)
    for N in pages:
        y = T(N, x)
        edge(x, y)
        edge(y, 4 * y)
        edge(4 * y, 4 * x)
    return adj


# ---------------------------------------------------------------- selectors
def maxpp_branch(exps):
    """Prime with the largest prime-power part."""
    return max((p for p, e in exps.items() if e > 0), key=lambda p: p ** exps[p])


def fire(exps, N, e_law=2):
    """Apply v(x) -> v(x) + e*v(N+1) - v(N) on an exponent dictionary."""
    for p, k in factor(N):
        assert exps.get(p, 0) >= k, "illegal branch"
        exps[p] -= k
    for p, k in factor(N + 1):
        exps[p] = exps.get(p, 0) + e_law * k
    return exps


def value(exps):
    x = 1
    for p, e in exps.items():
        x *= p ** e
    return x
