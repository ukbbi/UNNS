"""Shared code for BIA-I v009 (standard library only): coupled prime-resource
weights, efficiency separation, saturated spectrum along rays, quadratic
endpoint law and the generating-function pressure bound.  Reads earlier
releases through the v008 module (v007, v006, v005, v004, v001)."""
import math
import os
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from math import comb, log, log2

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
V8 = os.path.join(ROOT, "..", "BIA_I_v008")
sys.path.insert(0, os.path.join(V8, "scripts"))
from bia8_common import (V7, V6, load_layers, log2_dec, down, up, eps, v_p, fuss_catalan,  # noqa: E402,F401
                         steps, all_histories, apply_labels, H2, sat_count, ctx, ln2, KAPPA,
                         PRESSURE_CONST, SECOND_ORDER, M_main, _golden, delta3)

NW = 20000


def delta(d, p):
    """Change of the p-adic valuation of the state under step d (BIA-66)."""
    return v_p(d - 1, p) - 2 * v_p(d, p)


# ---- constants --------------------------------------------------------------------------
def BETA():
    """beta = (144/125)^(1/3) (32/27)^(2/9): the prime-5 weight per unit u that
    equalises the efficiencies of labels 5 and 6 (BIA-67)."""
    ctx()
    return ((Decimal(144) / 125).ln() / 3 + (Decimal(32) / 27).ln() * 2 / 9).exp()


def RHO_STAR():
    """2^(-8/9), the common efficiency of labels 5 and 6."""
    ctx()
    return ((-Decimal(8) / 9) * ln2()).exp()


def QUAD():
    """-48 / ln 2."""
    ctx()
    return -48 / ln2()


def PRESS2():
    """-kappa^2 / (3 ln 2)."""
    ctx()
    return -KAPPA() ** 2 / (3 * ln2())


def rho_tilde(d, w5, w7=1):
    """(4(d-1)/d^2) (32/27)^(Delta3/3) w5^Delta5 w7^Delta7 in Decimal."""
    ctx()
    q = Decimal(32) / 27
    return (Decimal(4 * (d - 1)) / Decimal(d * d) * ((q.ln() * delta(d, 3) / 3).exp())
            * ((Decimal(w5).ln() * delta(d, 5) + Decimal(w7).ln() * delta(d, 7)).exp()))


def W7():
    """Prime-7 weight per unit u equalising labels 7 and 8 (BIA-71):
    w7^3 = rho~_7 / rho~_8 = (24/49)(32/27)^(1/3) / (7/16)."""
    ctx()
    return (((Decimal(384) / 343).ln() + (Decimal(32) / 27).ln() / 3) / 3).exp()


def three_smooth_twins(limit=10 ** 30):
    """Integers n with n - 1 and n + 1 both of the form 2^a 3^b, below limit."""
    S = set()
    a = 1
    while a < limit:
        b = a
        while b < limit:
            S.add(b)
            b *= 3
        a *= 2
    return sorted(n + 1 for n in S if n + 2 in S)


# ---- coupled series (BIA-66, BIA-67) -------------------------------------------------------
_tab = None


def _table():
    global _tab
    if _tab is None:
        getcontext().prec = 40
        _tab = [(d, (Decimal(4 * (d - 1)) / Decimal(d * d)).ln(), delta(d, 3), delta(d, 5))
                for d in range(3, NW + 1)]
    return _tab


def c3_of(u):
    """c3(u) = 2^(1/3) (32/27)^(u/3) in Decimal."""
    getcontext().prec = 40
    u = Decimal(u)
    return ((Decimal(2).ln() + u * (Decimal(32) / 27).ln()) / 3).exp()


def c5_of(u):
    getcontext().prec = 40
    return (Decimal(u) * BETA().ln()).exp()


def W2_upper(u, c3=None, c5=None):
    """Rigorous upper bound for W(u; c3, c5) = sum_{d>=3} (4(d-1)/d^2)^u c3^D3 c5^D5,
    c3, c5 >= 1 (defaults c3(u), c5(u) = beta^u): terms d <= 20000 in 40-digit decimal
    plus 1e-25, tail <= 4^u N^(1-u')/(u'-1), u' = u - log3 c3 - log5 c5 > 1."""
    getcontext().prec = 40
    u = Decimal(u)
    c3 = c3_of(u) if c3 is None else Decimal(c3)
    c5 = c5_of(u) if c5 is None else Decimal(c5)
    if c3 < 1 or c5 < 1:
        raise ValueError("weights must be >= 1")
    l3, l5 = c3.ln(), c5.ln()
    tot = sum((u * L + a * l3 + b * l5).exp() for _, L, a, b in _table())
    ue = u - l3 / Decimal(3).ln() - l5 / Decimal(5).ln()
    if ue <= 1:
        raise ValueError("u - log3 c3 - log5 c5 must exceed 1")
    tail = (u * Decimal(4).ln() + (1 - ue) * Decimal(NW).ln()).exp() / (ue - 1)
    return tot + tail + Decimal("1e-25")


def W2_float(u):
    b = float(BETA())
    l3 = (log(2) + u * log(32 / 27)) / 3
    l5 = u * log(b)
    s = 0.0
    for _, L, a, bb in _table():
        s += math.exp(u * float(L) + a * l3 + bb * l5)
    ue = u - l3 / log(3) - l5 / log(5)
    return s + 4 ** u * NW ** (1 - ue) / (ue - 1)


# ---- spectrum (BIA-68, BIA-69) ----------------------------------------------------------------
def M_alpha(alpha):
    """M at rational alpha = 1/2 - eta: alpha H2(6 eta/alpha) + 2 eta log2(27/4)."""
    ctx()
    a = Decimal(alpha.numerator) / Decimal(alpha.denominator)
    eta = Decimal(1) / 2 - a
    return a * H2(6 * eta / a) + 2 * eta * log2_dec(Fraction(27, 4))


def spec_upper2(alpha):
    """min over two choices of u (closed form for E = 0, and a numerical refinement)
    of 2 eta u + alpha log2(1 + W2(u)). Returns (bound, u)."""
    ctx()
    ad = Decimal(alpha.numerator) / Decimal(alpha.denominator)
    ed = Decimal(1) / 2 - ad
    t = 6 * ed / ad
    best = None
    cands = []
    if t < 1:
        cands.append(3 * log2_dec(KAPPA() * (1 - t) / t))
    a, eta = float(ad), float(ed)

    def f(u):
        try:
            return 2 * eta * u + a * math.log1p(W2_float(u)) / log(2)
        except (ValueError, ZeroDivisionError, OverflowError):
            return 1e9
    u0 = float(cands[0]) if cands else 3.0
    cands.append(Decimal(repr(round(_golden(f, max(2.0, u0 - 4), u0 + 4, 40), 4))))
    for u in cands:
        try:
            W = W2_upper(u)
        except ValueError:
            continue
        ctx()
        val = 2 * ed * u + ad * log2_dec(1 + W)
        if best is None or val < best[0]:
            best = (val, u)
    return best


# ---- saturated rays (BIA-68) -------------------------------------------------------------------
def hoeffding_lower(r, l):
    """log2 of C(l-B,3r) C(3r,r) (1/(2r+1) - 5 e^(-8B/9)), B = ceil(sqrt l), or None
    (BIA-68: Hoeffding bound for the last m free positions, summed over m >= 1)."""
    B = math.isqrt(l - 1) + 1 if l > 1 else 1
    ctx()
    frac = Decimal(1) / (2 * r + 1) - 5 * (-(Decimal(8) * B / 9)).exp()
    if frac <= 0 or l - B < 3 * r:
        return None
    return log2_dec(comb(l - B, 3 * r) * comb(3 * r, r)) + log2_dec(frac)


# ---- pressure (BIA-70) ---------------------------------------------------------------------------
def _bisect(g, lo, hi, it=200):
    for _ in range(it):
        mid = (lo + hi) / 2
        if g(mid) > 0:
            hi = mid
        else:
            lo = mid
    return lo, hi


def P_sat(theta):
    """Root P0 of 2^(2P - theta) = 1 + kappa 2^(-P/3) (Decimal bisection)."""
    ctx(60)
    T = Decimal(theta)
    K = KAPPA()
    L2 = Decimal(2).ln()

    def g(P):
        return ((2 * P - T) * L2).exp() - 1 - K * ((-P / 3) * L2).exp()
    lo, hi = _bisect(g, T / 2, T / 2 + 2)
    return hi


def press_lower2(theta):
    """M + theta alpha at the rational alpha nearest the saturated optimum
    alpha = 1/(2 + t/3), t = kappa 2^(-P0/3)/(1 + kappa 2^(-P0/3))."""
    P0 = P_sat(theta)
    ctx(60)
    y = KAPPA() * ((-P0 / 3) * ln2()).exp()
    t = y / (1 + y)
    al = 1 / (2 + t / 3)
    eta = Decimal(1) / 2 - al
    ef = Fraction(str(eta.quantize(Decimal(1).scaleb(eta.adjusted() - 25))))
    af = Fraction(1, 2) - ef
    assert Fraction(3, 7) < af < Fraction(1, 2)
    ctx()
    return M_alpha(af) + Decimal(theta) * Decimal(af.numerator) / Decimal(af.denominator), af, P0


def press_upper2(theta):
    """Rigorous P with 2^(theta-2P) (1 + W2(P)) < 1, hence Psi(theta) <= P (BIA-70).
    R = W2_upper(P0) - kappa 2^(-P0/3) bounds the labels d >= 5 for all P >= P0."""
    P0 = P_sat(theta)
    W0 = W2_upper(P0)
    ctx(60)
    T = Decimal(theta)
    K = KAPPA()
    L2 = Decimal(2).ln()
    R = W0 - K * ((-P0 / 3) * L2).exp()

    def g(P):
        return ((2 * P - T) * L2).exp() - 1 - K * ((-P / 3) * L2).exp() - R
    lo, hi = _bisect(g, P0, P0 + 1)
    P = hi + Decimal("1e-45")
    W = W2_upper(P)
    ctx(60)
    assert ((T - 2 * P) * L2).exp() * (1 + W) < 1
    return P, R
