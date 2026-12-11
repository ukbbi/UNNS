"""Shared code for BIA-I v007 (standard library only): ancestry defect,
exceptional steps, fixed-defect counting, endpoint bounds and the enumerative
history code.  Reads the frozen v005 layer table through the v006 module."""
import os
import sys
from decimal import Decimal, getcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction
from math import comb

sys.dont_write_bytecode = True
sys.setrecursionlimit(1000000)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
V6 = os.path.join(ROOT, "..", "BIA_I_v006")
sys.path.insert(0, os.path.join(V6, "scripts"))
from bia6_common import load_layers, log2_dec, down, up, odd_square_roots  # noqa: E402,F401

PREC = 50


def ctx():
    getcontext().prec = PREC


# ---- defect quantities -------------------------------------------------------
def eps_ratio(d):
    """2^eps(d) = d^2 / (4(d-1)) as an exact fraction (BIA-48)."""
    return Fraction(d * d, 4 * (d - 1))


def eps(d):
    """eps(d) = log2(d^2/(4(d-1))) in Decimal."""
    return log2_dec(eps_ratio(d))


def v_p(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def B_CONST():
    """b = (1/3 - eps(3))/2 (BIA-50)."""
    ctx()
    return (Decimal(1) / 3 - eps(3)) / 2


def fuss_catalan(r):
    return comb(3 * r, r) // (2 * r + 1)


# ---- states 2^e * o -----------------------------------------------------------
def odd_sq_roots(o):
    """odd t >= 1 with t^2 | o (v004 factorisation routine)."""
    return sorted(odd_square_roots(o))


def steps(e, o):
    """All backward steps from 2^e o: list of (d, e', o') with
    2^e' o' = 2^e o (d-1)/d^2, o and o' odd."""
    out = []
    for t in odd_sq_roots(o):
        c = o // (t * t)
        for a in range(0, e // 2 + 1):
            d = (1 << a) * t
            if d < 2:
                continue
            m = d - 1
            v = (m & -m).bit_length() - 1
            out.append((d, e - 2 * a + v, c * (m >> v)))
    out.sort()
    return out


_fl = {}


def count_length(e, o, l):
    """Number of histories of 2^e o of length exactly l (pruned recursion;
    efficient near maximal depth). Independent of the odd-core polynomial code."""
    if l == 0:
        return 1
    key = (e, o, l)
    v = _fl.get(key)
    if v is not None:
        return v
    tot = 0
    if e + o.bit_length() >= 2 * l:          # 2^e o >= 4^l is necessary
        for _, ne, no in steps(e, o):
            if ne + no.bit_length() >= 2 * (l - 1):
                tot += count_length(ne, no, l - 1)
    _fl[key] = tot
    return tot


_ft = {}


def F_total(e, o):
    """F(2^e o) = number of histories including the empty one."""
    key = (e, o)
    v = _ft.get(key)
    if v is None:
        v = 1 + sum(F_total(ne, no) for _, ne, no in steps(e, o))
        _ft[key] = v
    return v


def all_histories(e, o):
    """All histories of 2^e o as tuples of step labels d (small cases only)."""
    out = [()]
    for d, ne, no in steps(e, o):
        out.extend((d,) + h for h in all_histories(ne, no))
    return out


def apply_labels(e, o, labels):
    """Follow labels from 2^e o; return final (e, o) or None if inadmissible."""
    for d in labels:
        nxt = [(ne, no) for dd, ne, no in steps(e, o) if dd == d]
        if not nxt:
            return None
        e, o = nxt[0]
    return e, o


# ---- enumerative history code (BIA-57) -------------------------------------
def rank(e, o, labels):
    """Index of the history in [0, F(2^e o)): empty history 0, then branches in
    increasing d, each branch a block of F(child) consecutive indices."""
    idx = 0
    for d in labels:
        idx += 1
        for dd, ne, no in steps(e, o):
            if dd == d:
                e, o = ne, no
                break
            idx += F_total(ne, no)
        else:
            raise ValueError("inadmissible label")
    return idx


def unrank(e, o, idx):
    if not 0 <= idx < F_total(e, o):
        raise ValueError("index out of range")
    labels = []
    while idx > 0:
        idx -= 1
        for d, ne, no in steps(e, o):
            f = F_total(ne, no)
            if idx < f:
                labels.append(d)
                e, o = ne, no
                break
            idx -= f
    return tuple(labels)


# ---- rigorous series C_u (BIA-52) -------------------------------------------
def C_upper(u, N=20000):
    """Rigorous upper bound for C_u = sum_{d>=3} (4(d-1)/d^2)^u, u > 1:
    terms d <= N in 40-digit decimal (+1e-25), tail <= 4^u N^(1-u)/(u-1)."""
    getcontext().prec = 40
    u = Decimal(u)
    tot = Decimal(0)
    for d in range(3, N + 1):
        tot += (u * (Decimal(4 * (d - 1)) / Decimal(d * d)).ln()).exp()
    tail = (u * Decimal(4).ln()).exp() * (((1 - u) * Decimal(N).ln()).exp()) / (u - 1)
    return tot + tail + Decimal("1e-25")


def H2(p):
    """Binary entropy in Decimal."""
    ctx()
    p = Decimal(p)
    if p <= 0 or p >= 1:
        return Decimal(0)
    return -(p * p.ln() + (1 - p) * (1 - p).ln()) / Decimal(2).ln()


def lagrange_eval(xs, ys, x):
    s = Fraction(0)
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        p = Fraction(yi)
        for j, xj in enumerate(xs):
            if j != i:
                p *= Fraction(x - xj, xi - xj)
        s += p
    return s
