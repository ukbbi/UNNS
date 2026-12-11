"""Shared code for BIA-I v005 (standard library only).  Builds on the frozen
v004 module (odd-core recursion, graph, gauge weights)."""
import os
import sys
from decimal import Decimal, getcontext

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "BIA_I_v004", "scripts"))
from bia4_common import (odd_square_roots, predecessors, build, scc_of_one,  # noqa: E402
                         gauge_weight, floor_iteration)


def _add_shifted(acc, p):
    """acc += t * p (coefficient lists)."""
    if len(acc) < len(p) + 1:
        acc.extend([0] * (len(p) + 1 - len(acc)))
    for i, c in enumerate(p):
        acc[i + 1] += c


def layer_polynomials(kmax):
    """Q_{2^k}(t) = sum_l A_{k,l} t^l for k = 0..kmax (register BIA-35), via the
    odd-core recursion of v004 BIA-23."""
    memo = {}
    sys.setrecursionlimit(1000000)

    def Q(k, a):
        key = (a << 8) | k
        v = memo.get(key)
        if v is not None:
            return v
        acc = [1]
        for t in odd_square_roots(a):
            c = a // (t * t)
            if t > 1:
                u = t - 1
                h = (u & -u).bit_length() - 1
                _add_shifted(acc, Q(k + h, c * (u >> h)))
            for j in range(1, k // 2 + 1):
                _add_shifted(acc, Q(k - 2 * j, c * ((t << j) - 1)))
        v = tuple(acc)
        memo[key] = v
        return v

    return [Q(k, 1) for k in range(kmax + 1)]


_dm = {}


def layer_polynomial_direct(x):
    """Q_x(t) from the definition (any positive integer x)."""
    v = _dm.get(x)
    if v is None:
        acc = [1]
        for p in predecessors(x):
            _add_shifted(acc, layer_polynomial_direct(p))
        v = _dm[x] = tuple(acc)
    return v


def histories_of_length(x, l):
    """All backward histories (state sequences) of x of length exactly l."""
    if l == 0:
        return [(x,)]
    out = []
    for p in predecessors(x):
        for h in histories_of_length(p, l - 1):
            out.append((x,) + h)
    return out


def is_history(seq):
    return all(seq[i + 1] in predecessors(seq[i]) for i in range(len(seq) - 1))


def upper_series_bound(s="1.547", N=20000, prec=40):
    """Rigorous upper bound for sum_{d>=2} ((d-1)/d^2)^s (register BIA-34).
    Terms d <= N: decimal ln/exp, correctly rounded at 40 digits; the absolute
    error of the partial sum is below N * 10^-35, and 10^-25 is added.
    Tail d > N: ((d-1)/d^2)^s = d^-s (1-1/d)^s <= d^-s exp(-s/d)
    <= d^-s - s d^(-s-1) + (s^2/2) d^(-s-2), each sum bounded by an integral."""
    getcontext().prec = prec
    s = Decimal(s)
    tot = Decimal(0)
    for d in range(2, N + 1):
        tot += (s * (Decimal(d - 1) / Decimal(d * d)).ln()).exp()
    tail = (Decimal(N) ** (1 - s) / (s - 1) - Decimal(N + 1) ** (-s)
            + s * s / 2 * Decimal(N) ** (-s - 1) / (s + 1))
    return tot + tail + Decimal("1e-25")


def realisation_threshold(walk):
    """Least k from which a closed odd-core walk [(b, delta), ...] at core 1 is
    admissible: every type-A step (delta < 0) needs depth >= -delta."""
    need, depth = 0, 0
    for _, d in walk:
        if d < 0:
            need = max(need, -depth - d)
        depth += d
    return need, -depth
