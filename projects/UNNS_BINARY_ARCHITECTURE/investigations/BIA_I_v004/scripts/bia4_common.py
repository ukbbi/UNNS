"""Shared code for BIA-I v004 (standard library only).

Backward nesting.  x has the predecessors x (d-1)/d^2 for every d >= 2 with
d^2 | x (SIB-I; v001 BIA-03).  Write x = 2^k a (a odd) and d = 2^j t (t odd).
Register BIA-23: the admissible d are exactly 2j <= k, t^2 | a, (j, t) != (0, 1);
the predecessor is
    type A (j >= 1):          2^(k-2j) * (a/t^2) (2^j t - 1)
    type B (j = 0, t >= 3):   2^(k+h)  * (a/t^2) odd(t - 1),   h = v_2(t - 1).
"""
import os
import sys
from math import isqrt
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "BIA_I_v001", "scripts"))
from bia_common import factorize          # noqa: E402  (v001, Pollard rho)


# ---------------------------------------------------------------- histories
_roots = {}


def odd_square_roots(a):
    """All odd t >= 1 with t^2 | a (a odd)."""
    r = _roots.get(a)
    if r is None:
        r = [1]
        for p, e in factorize(a).items():
            r = [x * p ** i for x in r for i in range(e // 2 + 1)]
        _roots[a] = r
    return r


def history_totals(kmax, report=None):
    """F(2^k) = 1 + H(2^k) for k = 0..kmax via the odd-core recursion."""
    memo = {}
    sys.setrecursionlimit(1000000)

    def F(k, a):
        key = (a << 8) | k                  # k < 256
        v = memo.get(key)
        if v is not None:
            return v
        tot = 1
        for t in odd_square_roots(a):
            c = a // (t * t)
            if t > 1:
                u = t - 1
                h = (u & -u).bit_length() - 1
                tot += F(k + h, c * (u >> h))
            for j in range(1, k // 2 + 1):
                tot += F(k - 2 * j, c * ((t << j) - 1))
        memo[key] = tot
        return tot

    out = []
    for k in range(kmax + 1):
        out.append(F(k, 1))
        if report:
            report(k, out[-1] - 1, len(memo))
    return out


def predecessors(x):
    """Direct definition, for cross-checks: all x (d-1)/d^2 with d^2 | x, d >= 2."""
    res = []
    for d in range(2, isqrt(x) + 1):
        if x % (d * d) == 0:
            res.append(x * (d - 1) // (d * d))
    return res


# ---------------------------------------------------------------- odd-core graph
def build(B):
    """Edges (a, b, delta) of the odd-core transition graph on odd cores <= B."""
    edges = []
    for t in range(1, isqrt(B) + 1, 2):
        tt = t * t
        for c in range(1, B // tt + 1, 2):
            a = c * tt
            if t > 1:
                u = t - 1
                h = (u & -u).bit_length() - 1
                edges.append((a, c * (u >> h), h))
            j = 1
            while True:
                b = c * ((t << j) - 1)
                if b > B:
                    break
                edges.append((a, b, -2 * j))
                j += 1
    return edges


def scc_of_one(edges):
    fw, bw = defaultdict(list), defaultdict(list)
    for a, b, _ in edges:
        fw[a].append(b)
        bw[b].append(a)

    def reach(g):
        seen, st = {1}, [1]
        while st:
            x = st.pop()
            for y in g.get(x, ()):
                if y not in seen:
                    seen.add(y)
                    st.append(y)
        return seen

    V = reach(fw) & reach(bw)
    return sorted(V), [e for e in edges if e[0] in V and e[1] in V]


def closed_walk_sum_exact(V, E, L):
    """(M^L)_{11} exactly, M_ab = sum of 2^delta: returns (numerator, log2 denominator)."""
    idx = {v: i for i, v in enumerate(V)}
    md = -min(d for *_, d in E)
    EI = sorted((idx[a], idx[b], md + d) for a, b, d in E)
    v = [0] * len(V)
    v[idx[1]] = 1
    for _ in range(L):
        w = [0] * len(V)
        for a, b, s in EI:
            x = v[a]
            if x:
                w[b] += x << s
        v = w
    return v[idx[1]], md * L


def floor_iteration(n, one, edges, L, S=40, K=60):
    """Rounded-down evaluation of (W^L)_{one,one} with integer weights w / 2^S.
    Returns the certified lower bound as a numerator over 2^K at each step."""
    v = [0] * n
    v[one] = 1 << K
    hist = []
    for _ in range(L):
        w = [0] * n
        for a, b, x in edges:
            y = v[a]
            if y:
                w[b] += (y * x) >> S
        v = w
        hist.append(v[one])
    return hist


def gauge_weight(p, q, d, Ua, Ub, S=40, cap=1 << 62):
    """floor(2^S beta^d Ub / Ua) with beta = p/q, capped (capping only lowers it)."""
    if d >= 0:
        num, den = (p ** d) * Ub << S, (q ** d) * Ua
    else:
        num, den = (q ** -d) * Ub << S, (p ** -d) * Ua
    return min(num // den, cap)


# ---------------------------------------------------------------- upper bound
def zeta_like(s, N=10 ** 6):
    """Upper bound for sum_{d>=2} ((d-1)/d^2)^s: partial sum to N plus the
    integral tail bound N^(1-s)/(s-1)."""
    from math import fsum
    return fsum(((d - 1) / d / d) ** s for d in range(2, N + 1)) + N ** (1 - s) / (s - 1)
