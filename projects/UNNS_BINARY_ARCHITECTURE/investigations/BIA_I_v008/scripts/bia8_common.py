"""Shared code for BIA-I v008 (standard library only): saturated ancestry
words, resource-weighted bounds, endpoint and pressure asymptotics, label
statistics and conditional history codes.  Reads earlier releases through the
v007 module (which reads v006, v005, v004 and v001)."""
import os
import sys
from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction
from math import comb, log, log2

sys.dont_write_bytecode = True
sys.setrecursionlimit(1000000)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
V7 = os.path.join(ROOT, "..", "BIA_I_v007")
sys.path.insert(0, os.path.join(V7, "scripts"))
from bia7_common import (V6, load_layers, log2_dec, down, up, eps, v_p, fuss_catalan,  # noqa: E402,F401
                         steps, count_length, F_total, all_histories, apply_labels, H2)

PREC = 50


def ctx(p=PREC):
    getcontext().prec = p


def ln2():
    return Decimal(2).ln()


# ---- constants (BIA-59 to BIA-61) ----------------------------------------------
def KAPPA():
    """kappa = 3 * 2^(-2/3); kappa^3 = 27/4."""
    ctx()
    return 3 * ((-Decimal(2) / 3) * ln2()).exp()


def PRESSURE_CONST():
    """kappa / (2 ln 2) = 6 / (2^(8/3) ln 2)."""
    ctx()
    return KAPPA() / (2 * ln2())


def SECOND_ORDER():
    """6 log2 e - 16."""
    ctx()
    return 6 / ln2() - 16


def REMAINDER_EXP():
    """3 log2(25/16) = 6 log2 5 - 12."""
    ctx()
    return 6 * log2_dec(5) - 12


def delta3(d):
    """Change of the 3-adic valuation of the state under step d (BIA-50)."""
    return v_p(d - 1, 3) - 2 * v_p(d, 3)


# ---- saturated words (BIA-58, BIA-63) ------------------------------------------
def sat_count(r, l):
    """Number of words in {2,3,4}^l with 2r fours and r threes such that every
    suffix has  #4 <= 2 #3  and  2 #2 + 4 #4 - #3 >= 0  (BIA-58 a)."""
    dp = {(0, 0): 1}
    for n in range(1, l + 1):
        nd = Counter()
        for (f, h), c in dp.items():
            for lab, (nf, nh) in ((2, (f, h)), (4, (f + 1, h)), (3, (f, h + 1))):
                if nf > 2 * r or nh > r or nf > 2 * nh:
                    continue
                if 2 * (n - nf - nh) + 4 * nf - nh < 0:
                    continue
                nd[(nf, nh)] += c
        dp = nd
    return dp.get((2 * r, r), 0)


def fc_lower(r, l):
    """FC(r) C(l - ceil(r/2), 3r) (BIA-58 b)."""
    m = l - (r + 1) // 2
    return fuss_catalan(r) * comb(m, 3 * r) if m >= 3 * r else 0


def ballot_words(r):
    """All words with 2r fours and r threes, every prefix #4 >= 2 #3."""
    out = []

    def go(w, f, h):
        if f == 2 * r and h == r:
            out.append(tuple(w))
            return
        if f < 2 * r:
            go(w + [4], f + 1, h)
        if h < r and f >= 2 * (h + 1):
            go(w + [3], f, h + 1)
    go([], 0, 0)
    return out


def reserved_placements(r, l):
    """Explicit saturated histories of 2^(2l+r) from BIA-58 b: a ballot word in
    3r of the first l - ceil(r/2) positions, d = 2 elsewhere (small cases)."""
    from itertools import combinations
    m = l - (r + 1) // 2
    for w in ballot_words(r):
        for pos in combinations(range(m), 3 * r):
            lab = [2] * l
            for p, d in zip(pos, w):
                lab[p] = d
            yield tuple(lab)


# ---- label multisets --------------------------------------------------------------
_cms = {}


def exc_multisets(e, o, l):
    """Histories of 2^e o of length exactly l, counted by the multiset of their
    exceptional labels (d != 2); pruned as count_length."""
    if l == 0:
        return {(): 1}
    key = (e, o, l)
    v = _cms.get(key)
    if v is not None:
        return v
    acc = Counter()
    if e + o.bit_length() >= 2 * l:
        for d, ne, no in steps(e, o):
            if ne + no.bit_length() >= 2 * (l - 1):
                for m, c in exc_multisets(ne, no, l - 1).items():
                    acc[m if d == 2 else tuple(sorted(m + (d,)))] += c
    v = dict(acc)
    _cms[key] = v
    return v


_ms = {}


def label_multisets(e, o):
    """All histories of 2^e o (any length) counted by full label multiset."""
    key = (e, o)
    v = _ms.get(key)
    if v is None:
        acc = Counter({(): 1})
        for d, ne, no in steps(e, o):
            for m, c in label_multisets(ne, no).items():
                acc[tuple(sorted(m + (d,)))] += c
        v = dict(acc)
        _ms[key] = v
    return v


def entropy_bits(counts):
    """Shannon entropy (bits, Decimal) of the law proportional to counts."""
    ctx()
    tot = sum(counts)
    return -sum(Decimal(c) / tot * log2_dec(Fraction(c, tot)) for c in counts if c)


# ---- depth-resolved counts and the conditional code (BIA-62, BIA-65) ---------------
_dist = {}


def dist(e, o):
    """[number of histories of 2^e o of length l for l = 0, 1, ...]."""
    key = (e, o)
    v = _dist.get(key)
    if v is None:
        v = [1]
        for _, ne, no in steps(e, o):
            c = dist(ne, no)
            if len(v) < len(c) + 1:
                v += [0] * (len(c) + 1 - len(v))
            for i, x in enumerate(c):
                v[i + 1] += x
        _dist[key] = v
    return v


def cnt(e, o, l):
    v = dist(e, o)
    return v[l] if l < len(v) else 0


def rank_len(e, o, labels):
    """Index of a history among the histories of 2^e o of the same length:
    branches in increasing d, each a block of cnt(child, l-1) indices."""
    idx = 0
    l = len(labels)
    for d in labels:
        for dd, ne, no in steps(e, o):
            if dd == d:
                e, o = ne, no
                break
            idx += cnt(ne, no, l - 1)
        else:
            raise ValueError("inadmissible label")
        l -= 1
    return idx


def unrank_len(e, o, l, idx):
    if not 0 <= idx < cnt(e, o, l):
        raise ValueError("index out of range")
    labels = []
    while l > 0:
        for d, ne, no in steps(e, o):
            c = cnt(ne, no, l - 1)
            if idx < c:
                labels.append(d)
                e, o = ne, no
                break
            idx -= c
        l -= 1
    return tuple(labels)


# ---- resource-weighted series W(u, c) (BIA-59) -------------------------------------
NW = 20000
_tab = None


def _table():
    global _tab
    if _tab is None:
        ctx(40)
        _tab = [(d, (Decimal(4 * (d - 1)) / Decimal(d * d)).ln(), delta3(d)) for d in range(3, NW + 1)]
    return _tab


def c_opt(u):
    """c(u) = (2 (32/27)^u)^(1/3), the weight that balances d = 3 and d = 4."""
    return (2 * (32 / 27) ** u) ** (1 / 3)


def W_float(u, c):
    s = 0.0
    lc = log(c)
    for d, L, D in _table():
        s += __import__("math").exp(u * float(L) + D * lc)
    ue = u - log(c) / log(3)
    return s + 4 ** u * NW ** (1 - ue) / (ue - 1)


def W_upper(u, c):
    """Rigorous upper bound for W(u, c) = sum_{d>=3} (4(d-1)/d^2)^u c^Delta(d), c >= 1:
    terms d <= 20000 in 40-digit decimal (+1e-25); tail d > N bounded by
    4^u N^(1-u')/(u'-1), u' = u - log3 c > 1, using c^Delta(d) <= d^(log3 c)."""
    ctx(40)
    u, c = Decimal(u), Decimal(c)
    if c < 1:
        raise ValueError("c >= 1 required")
    lc = c.ln()
    tot = sum((u * L + D * lc).exp() for _, L, D in _table())
    ue = u - lc / Decimal(3).ln()
    if ue <= 1:
        raise ValueError("u - log3 c must exceed 1")
    tail = (u * Decimal(4).ln() + (1 - ue) * Decimal(NW).ln()).exp() / (ue - 1)
    return tot + tail + Decimal("1e-25")


# ---- endpoint spectrum (BIA-58, BIA-60) -------------------------------------------
def spec_lower(alpha):
    """(alpha-eta) H2(6 eta/(alpha-eta)) + 2 eta log2(27/4), alpha = 1/2 - eta >= 7/16."""
    ctx()
    a = Decimal(alpha.numerator) / Decimal(alpha.denominator)
    eta = Decimal(1) / 2 - a
    m = a - eta
    if 6 * eta > m:
        return None
    return m * H2(6 * eta / m) + 2 * eta * log2_dec(Fraction(27, 4))


def M_main(eta):
    """M(eta) = alpha H2(6 eta/alpha) + 2 eta log2(27/4), alpha = 1/2 - eta."""
    ctx()
    eta = Decimal(eta)
    a = Decimal(1) / 2 - eta
    return a * H2(6 * eta / a) + 2 * eta * log2_dec(Fraction(27, 4))


def _golden(f, lo, hi, it=60):
    g = (5 ** 0.5 - 1) / 2
    a, b = lo, hi
    c1, c2 = b - g * (b - a), a + g * (b - a)
    f1, f2 = f(c1), f(c2)
    for _ in range(it):
        if f1 < f2:
            b, c2, f2 = c2, c1, f1
            c1 = b - g * (b - a)
            f1 = f(c1)
        else:
            a, c1, f1 = c1, c2, f2
            c2 = a + g * (b - a)
            f2 = f(c2)
    return (a + b) / 2


def u_min(u):
    """Smallest admissible u for c = c(u): u - log3 c(u) > 1 (with margin)."""
    return u - log(c_opt(u)) / log(3) > 1.05


def spec_upper(alpha):
    """inf_u [ 2 eta u + alpha log2(1 + W(u, c(u))) ], evaluated rigorously at a
    numerically chosen u (any u gives a valid bound). Returns (bound, u)."""
    a = float(alpha)
    eta = 0.5 - a
    t = 6 * eta / a
    k = float(KAPPA())
    u0 = 3 * log2(k * (1 - t) / t) if t < 1 else 3.0

    def f(u):
        if not u_min(u):
            return 1e9
        return 2 * eta * u + a * __import__("math").log1p(W_float(u, c_opt(u))) / log(2)
    lo = max(1.4, u0 - 4)
    while not u_min(lo):
        lo += 0.05
    u = round(_golden(f, lo, u0 + 4, 40), 4)
    ctx()
    ad = Decimal(alpha.numerator) / Decimal(alpha.denominator)
    ed = Decimal(1) / 2 - ad
    W = W_upper(u, Decimal(repr(c_opt(u))))
    ctx()
    return 2 * ed * Decimal(repr(u)) + ad * log2_dec(1 + W), u


# ---- pressure (BIA-61) ----------------------------------------------------------------
def press_upper(theta):
    """theta/2 + (1/2) log2(1 + W(theta/2, c(theta/2)))  (theta >= 3)."""
    u = Decimal(theta) / 2
    W = W_upper(u, Decimal(repr(c_opt(float(u)))))
    ctx()
    return Decimal(theta) / 2 + log2_dec(1 + W) / 2


def press_lower(theta):
    """theta/2 + m H2(x/m) + x log2 z at the rational x nearest z/(2(1+z)),
    m = 1/2 - x/3, z = kappa 2^(-theta/6)  (from BIA-58 via v006 BIA-45)."""
    ctx()
    z = KAPPA() * ((-Decimal(theta) / 6) * ln2()).exp()
    x0 = z / (2 * (1 + z))
    xf = Fraction(str(x0.quantize(Decimal(1).scaleb(x0.adjusted() - 20))))
    x = Decimal(xf.numerator) / Decimal(xf.denominator)
    m = Decimal(1) / 2 - x / 3
    val = m * H2(x / m) + x * log2_dec(z)
    return Decimal(theta) / 2 + val, xf
