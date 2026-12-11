"""Shared code for BIA-I v006 (standard library only).  Builds on the frozen
v004 and v005 modules: odd-core recursion, layer polynomials, rigorous series
bound."""
import csv
import os
import sys
from decimal import Decimal, getcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
V5 = os.path.join(ROOT, "..", "BIA_I_v005")
sys.path.insert(0, os.path.join(V5, "scripts"))
from bia5_common import upper_series_bound, odd_square_roots  # noqa: E402

PREC = 50
LOG2_211_100_FLOOR = None  # filled by log2_lower(Fraction(211, 100))


def make_Q():
    """Q(k, a) = layer polynomial of 2^k a (a odd), as a coefficient tuple,
    by the odd-core recursion of v004 BIA-23 (same recursion as v005)."""
    memo = {}
    sys.setrecursionlimit(1000000)

    def add_shifted(acc, p):
        if len(acc) < len(p) + 1:
            acc.extend([0] * (len(p) + 1 - len(acc)))
        for i, c in enumerate(p):
            acc[i + 1] += c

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
                add_shifted(acc, Q(k + h, c * (u >> h)))
            for j in range(1, k // 2 + 1):
                add_shifted(acc, Q(k - 2 * j, c * ((t << j) - 1)))
        v = tuple(acc)
        memo[key] = v
        return v
    return Q


def load_layers():
    """A[k] = (A_{k,0}, ..., A_{k,floor(k/2)}) from the frozen v005 table."""
    A = {}
    with open(os.path.join(V5, "results", "ancestry_polynomials.csv")) as f:
        for r in csv.DictReader(f):
            k = int(r["k"])
            A[k] = tuple(int(r[f"A_k,{l}"]) for l in range(k // 2 + 1))
    return A


def _ctx():
    getcontext().prec = PREC


def ln2():
    _ctx()
    return Decimal(2).ln()


def log2_dec(x):
    """log2 of a positive integer, Fraction or Decimal, at PREC digits."""
    _ctx()
    if isinstance(x, Fraction):
        return (Decimal(x.numerator).ln() - Decimal(x.denominator).ln()) / ln2()
    return Decimal(x).ln() / ln2()


def down(x, places=12):
    return Decimal(x).quantize(Decimal(1).scaleb(-places), rounding=ROUND_FLOOR)


def up(x, places=12):
    return Decimal(x).quantize(Decimal(1).scaleb(-places), rounding=ROUND_CEILING)


def sigma_upper(s, N=4000):
    """Rigorous upper bound for sigma(s) = sum_{d>=2} ((d-1)/d^2)^s (v005)."""
    return upper_series_bound(str(s), N=N, prec=40)


def h_lower():
    """Rigorous lower bound for h_BIA = log2(lambda): log2(211/100) (v005 BIA-38),
    rounded down at 12 places."""
    return down(log2_dec(Fraction(211, 100)))


def weighted_max_exact(layers, p, q):
    """P_k(theta)^q for theta = p/q, exactly: max_l A_l^q 2^(p l) as a Fraction."""
    return max(Fraction(a ** q) * (Fraction(2) ** (p * l)) for l, a in enumerate(layers))


def Z_dec(layers, theta):
    """Z_k(theta) = sum_l A_l 2^(theta l) in Decimal."""
    _ctx()
    th = Decimal(theta)
    L2 = ln2()
    return sum(Decimal(a) * (th * l * L2).exp() for l, a in enumerate(layers))


def moments_dec(layers, theta):
    """(log2 Z, E[L], Var[L]) under p(l) proportional to A_l 2^(theta l)."""
    _ctx()
    th = Decimal(theta)
    L2 = ln2()
    w = [Decimal(a) * (th * l * L2).exp() for l, a in enumerate(layers)]
    Z = sum(w)
    m1 = sum(wi * l for l, wi in enumerate(w)) / Z
    m2 = sum(wi * l * l for l, wi in enumerate(w)) / Z
    return Z.ln() / L2, m1, m2 - m1 * m1


def g_upper(alpha, sig_table):
    """Rigorous upper bound for the depth spectrum s(alpha) (BIA-43):
    min over the tabulated s of s + alpha*log2(sigma_upper(s)), with
    sig_table = [(s, log2 sigma_upper(s)), ...] (Decimal)."""
    a = Decimal(alpha.numerator) / Decimal(alpha.denominator) if isinstance(alpha, Fraction) \
        else Decimal(alpha)
    return min(Decimal(s) + a * ls for s, ls in sig_table)


def S_GRID():
    g = [Fraction(1000 + 5 * i, 1000) for i in range(1, 21)]          # 1.005..1.100
    g += [Fraction(1100 + 25 * i, 1000) for i in range(1, 37)]        # 1.125..2.000
    g += [Fraction(20 + i, 10) for i in range(1, 61)]                 # 2.1..8.0
    return g


def sig_table(grid=None, N=4000):
    out = []
    for s in grid or S_GRID():
        sd = Decimal(s.numerator) / Decimal(s.denominator)
        out.append((sd, log2_dec(sigma_upper(sd, N)) + Decimal("1e-30")))
    return out
