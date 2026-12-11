"""Shared code for BIA-I v010 (standard library only): five-label resource
system, multinomial entropy G, optimal prime-5 density, sharpened weighted
bounds with the constant 2^(5/9) on the prime-5 weight, pressure bounds, exact
five-label counts, and the digit-level transducer model.  Reads earlier
releases through the v009 module."""
import math
import os
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from math import comb, log, log2

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
V9 = os.path.join(ROOT, "..", "BIA_I_v009")
V8 = os.path.join(ROOT, "..", "BIA_I_v008")
sys.path.insert(0, os.path.join(V9, "scripts"))
from bia9_common import (V8 as _V8, load_layers, log2_dec, down, up, eps, v_p, fuss_catalan,  # noqa: E402,F401
                         steps, all_histories, apply_labels, H2, sat_count, ctx, ln2, KAPPA,
                         PRESSURE_CONST, SECOND_ORDER, M_main, _golden, delta, BETA, RHO_STAR, QUAD,
                         PRESS2, rho_tilde, W2_upper, c3_of, M_alpha, P_sat, _bisect, W7, NW, _table)

LABELS = (2, 3, 4, 5, 6)


# ---- constants --------------------------------------------------------------------------
def GAMMA():
    """gamma = 2^(5/9): constant factor of the prime-5 weight c_5(u) = gamma beta^u."""
    ctx()
    return (Decimal(5) / 9 * ln2()).exp()


def KAPPA5():
    """kappa_5 = 3 * 2^(-10/9) = gamma^(-2) + 2^(-2/3) gamma."""
    ctx()
    return 3 * ((-Decimal(10) / 9) * ln2()).exp()


def COEF_SPEC():
    """96 / ln 2: coefficient of eta^(8/3) in s - M."""
    ctx()
    return 96 / ln2()


def COEF_PRESS():
    """kappa_5 / (2 ln 2) = 3 / (2^(19/9) ln 2): coefficient of 2^(-4 theta/9) in Psi - P0."""
    ctx()
    return KAPPA5() / (2 * ln2())


# ---- five-label densities and entropy -------------------------------------------------------------
def densities(alpha, xi):
    """Label densities per unit k of the five-label system (BIA-73)."""
    eta = Fraction(1, 2) - alpha if isinstance(alpha, Fraction) else Decimal(1) / 2 - alpha
    return [alpha - 6 * eta + 5 * xi, 2 * eta - 4 * xi, 4 * eta - 4 * xi, xi, 2 * xi]


def multiplicities(k, l, b):
    """(n2, n3, n4, n5, n6) of a five-label history of 2^k of length l ending at 1,
    with b labels 5.  r = k - 2l."""
    r = k - 2 * l
    return (l - 3 * r + 5 * b, r - 4 * b, 2 * r - 4 * b, b, 2 * b)


def U_count(k, l, b):
    """Unrestricted arrangement count (multinomial) of the multiplicities."""
    n = multiplicities(k, l, b)
    if min(n) < 0:
        return 0
    out = math.factorial(l)
    for x in n:
        out //= math.factorial(x)
    return out


def G_rate(alpha, xi):
    """G_eta(xi) = alpha log2 alpha - sum m_d log2 m_d in Decimal; alpha, xi Fractions or Decimals."""
    ctx(80)

    def dec(x):
        return Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, Fraction) else Decimal(x)
    a, x = dec(alpha), dec(xi)
    eta = Decimal(1) / 2 - a
    m = [a - 6 * eta + 5 * x, 2 * eta - 4 * x, 4 * eta - 4 * x, x, 2 * x]
    if min(m) < 0:
        raise ValueError("infeasible density")

    def f(v):
        return Decimal(0) if v == 0 else v * (v.ln() / ln2())
    return f(a) - sum(f(v) for v in m)


def xi_opt(alpha):
    """Unique maximiser of G_eta over the feasible interval, i.e. the unique root of
    F(xi) = ln(4 xi^3 m2^5) - 4 ln m3 - 4 ln m4 (BIA-76): xi^3 = m3^4 m4^4/(4 m2^5).
    F is strictly increasing on max(0,(6 eta - alpha)/5) < xi < eta/2; bisection."""
    ctx(80)
    a = Decimal(alpha.numerator) / Decimal(alpha.denominator) if isinstance(alpha, Fraction) else Decimal(alpha)
    eta = Decimal(1) / 2 - a
    lo = max(Decimal(0), (6 * eta - a) / 5)
    hi = eta / 2
    if lo >= hi:
        raise ValueError("no feasible prime-5 density (needs alpha > 7/18)")

    def F(x):
        m2, m3, m4 = a - 6 * eta + 5 * x, 2 * eta - 4 * x, 4 * eta - 4 * x
        return (4 * x ** 3 * m2 ** 5).ln() - 4 * m3.ln() - 4 * m4.ln()
    tiny = Decimal(10) ** -70
    lo, hi = lo + tiny, hi - tiny
    for _ in range(330):
        mid = (lo + hi) / 2
        if F(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def G_minus_M(eta_dec):
    """(G_eta(xi*) - M(eta)) in Decimal, for a Decimal eta, exact densities."""
    ctx(80)
    a = Decimal(1) / 2 - eta_dec
    xi = xi_opt(a)
    t = 6 * eta_dec / a
    Mv = -a * (t * (t.ln() / ln2()) + (1 - t) * ((1 - t).ln() / ln2())) + 2 * eta_dec * ((Decimal(27) / 4).ln() / ln2())
    return G_rate(a, xi) - Mv, xi


# ---- sharpened weighted bound (BIA-77) -------------------------------------------------------------
def c5_of(u):
    """c_5(u) = gamma * beta^u."""
    getcontext().prec = 40
    return GAMMA() * (Decimal(u) * BETA().ln()).exp()


_tab60 = None


def _table60():
    global _tab60
    if _tab60 is None:
        getcontext().prec = 60
        _tab60 = [(d, (Decimal(4 * (d - 1)) / Decimal(d * d)).ln(), delta(d, 3), delta(d, 5))
                  for d in range(3, NW + 1)]
    return _tab60


def W3_upper(u):
    """Rigorous upper bound of W(u; c_3(u), c_5(u)) = sum_{d>=3} (4(d-1)/d^2)^u c_3^D3 c_5^D5,
    c_5(u) = gamma beta^u.  Terms d <= 20000 are summed in 60-digit decimal (relative error
    <= 1e-50 per term, total slack 1e-50 added); the tail d > 20000 is bounded by
    4^u N^(1-u')/(u'-1) with u' = u - log3 c_3 - log5 c_5 > 1 (v008 BIA-59, v009 BIA-66)."""
    getcontext().prec = 60
    u = Decimal(u)
    c3 = (((Decimal(2).ln() + u * (Decimal(32) / 27).ln()) / 3)).exp()
    l3 = (Decimal(2).ln() + u * (Decimal(32) / 27).ln()) / 3
    l5 = Decimal(5).ln() * 0 + (Decimal(5) / 9) * Decimal(2).ln() + u * BETA().ln()
    getcontext().prec = 60
    tot = sum((u * L + a * l3 + bb * l5).exp() for _, L, a, bb in _table60())
    ue = u - l3 / Decimal(3).ln() - l5 / Decimal(5).ln()
    if ue <= 1:
        raise ValueError("u - log3 c3 - log5 c5 must exceed 1")
    tail = (u * Decimal(4).ln() + (1 - ue) * Decimal(NW).ln()).exp() / (ue - 1)
    return tot + tail + Decimal("1e-50")


def W3_float(u):
    b = float(BETA())
    g = float(GAMMA())
    l3 = (log(2) + u * log(32 / 27)) / 3
    l5 = log(g) + u * log(b)
    s = 0.0
    for _, L, a, bb in _table():
        s += math.exp(u * float(L) + a * l3 + bb * l5)
    ue = u - l3 / log(3) - l5 / log(5)
    return s + 4 ** u * NW ** (1 - ue) / (ue - 1)


def spec_upper3(alpha):
    """Rigorous upper bound 2 eta u + alpha log2(1 + W3(u)) at the better of the closed-form
    u0 = 3 log2(kappa (1-t)/t) and a numerical refinement.  Returns (bound, u)."""
    ctx()
    ad = Decimal(alpha.numerator) / Decimal(alpha.denominator)
    ed = Decimal(1) / 2 - ad
    t = 6 * ed / ad
    cands = [3 * log2_dec(KAPPA() * (1 - t) / t)] if t < 1 else []
    a, eta = float(ad), float(ed)

    def f(u):
        try:
            return 2 * eta * u + a * math.log1p(W3_float(u)) / log(2)
        except (ValueError, ZeroDivisionError, OverflowError):
            return 1e9
    u0 = float(cands[0]) if cands else 3.0
    cands.append(Decimal(repr(round(_golden(f, max(3.0, u0 - 4), u0 + 4, 40), 4))))
    best = None
    for u in cands:
        try:
            W = W3_upper(u)
        except ValueError:
            continue
        ctx(60)
        val = 2 * ed * u + ad * log2_dec(1 + W)
        if best is None or val < best[0]:
            best = (val, u)
    return best


# ---- pressure ----------------------------------------------------------------------------------------
def press_upper3(theta):
    """Rigorous P with 2^(theta-2P)(1 + W3(P)) < 1, so Psi(theta) <= P (BIA-66 b), found by
    bracketing from the saturated root P0 (where g < 0) and bisecting to 1e-12 of the gap
    2^(-4 theta/9); the returned P is the upper end plus 1e-45 and is confirmed strictly.
    Returns (P, P0)."""
    P0 = P_sat(theta)
    ctx(60)
    T = Decimal(theta)
    L2 = Decimal(2).ln()
    scale = ((-4 * T / 9) * L2).exp()

    def g(P):
        return ((2 * P - T) * L2).exp() - 1 - W3_upper(P)
    assert g(P0) < 0
    step = 4 * scale
    while g(P0 + step) <= 0:
        step *= 2
    lo, hi = P0, P0 + step
    while hi - lo > scale * Decimal("1e-12"):
        mid = (lo + hi) / 2
        if g(mid) > 0:
            hi = mid
        else:
            lo = mid
    P = hi + Decimal("1e-45")
    W = W3_upper(P)
    ctx(60)
    assert ((T - 2 * P) * L2).exp() * (1 + W) < 1
    return P, P0


def press_lower3(theta):
    """Lower bound sup over rational (alpha, xi) near the optimum of G + theta alpha - 1e-40;
    rigorous given BIA-74 (s >= G on rational alpha with rational xi)."""
    P0 = P_sat(theta)
    ctx(80)
    y = KAPPA() * ((-P0 / 3) * ln2()).exp()
    t = y / (1 + y)
    al = 1 / (2 + t / 3)

    def rat(x, digs):
        return Fraction(str(x.quantize(Decimal(1).scaleb(-digs))))
    best = None
    for digs in (30, 34):
        a = rat(al, digs)
        xi = rat(xi_opt(a), digs + 8)
        val = G_rate(a, xi) + Decimal(theta) * Decimal(a.numerator) / Decimal(a.denominator)
        if best is None or val > best[0]:
            best = (val, a, xi)
    return best[0] - Decimal("1e-40"), best[1], best[2], P0


# ---- exact five-label counts (BIA-74/75, evidence) ---------------------------------------------------
def count_five(k, l):
    """Exact number of words in {2,..,6}^l admissible from 2^k and ending at 1, as a dict
    b -> count, b = number of labels 5.  Sparse DP over (v2, v3, v5, n5), pruned by the
    bounds v2 <= 4 rem, v3 <= 2 rem, v5 <= 2 rem on the remaining number rem of steps."""
    cur = {(k, 0, 0, 0): 1}
    for step in range(l):
        rem = l - step - 1
        nxt = {}

        def add(key, c):
            if key[0] <= 4 * rem and key[1] <= 2 * rem and key[2] <= 2 * rem:
                nxt[key] = nxt.get(key, 0) + c
        for (v2, v3, v5, b), c in cur.items():
            if v2 >= 2:
                add((v2 - 2, v3, v5, b), c)                    # label 2
            if v3 >= 2:
                add((v2 + 1, v3 - 2, v5, b), c)                # label 3
            if v2 >= 4:
                add((v2 - 4, v3 + 1, v5, b), c)                # label 4
            if v5 >= 2:
                add((v2 + 2, v3, v5 - 2, b + 1), c)            # label 5
            if v2 >= 2 and v3 >= 2:
                add((v2 - 2, v3 - 2, v5 + 1, b), c)            # label 6
        cur = nxt
    out = {}
    for (v2, v3, v5, b), c in cur.items():
        if v2 == v3 == v5 == 0:
            out[b] = out.get(b, 0) + c
    return out


# ---- digit-level transducer model of a nesting step (BIA-80) -------------------------------------------
def split_label(d):
    """d = 2^a t with t odd."""
    a = (d & -d).bit_length() - 1
    return a, d >> a


def transduce(d, x):
    """Binary evaluation of the backward step y = x (d-1)/d^2 as a least-significant-bit-first
    Mealy machine.  Stage 1 deletes the 2a lowest digits (they must all be 0).  Stage 2 reads the
    remaining digits of x' = x / 2^(2a) and emits the digits of y = A x'/Q with A = d-1, Q = t^2
    (odd), keeping the integer residual R_i = (A X_i - Q Y_i)/2^i, which stays in [-Q, A].
    Returns (y, number of digits read, set of residuals visited) or None when d^2 does not divide x."""
    a, t = split_label(d)
    A, Q = d - 1, t * t
    if x & ((1 << (2 * a)) - 1):
        return None
    xs = x >> (2 * a)
    n = xs.bit_length()
    R, y, i, seen = 0, 0, 0, {0}
    while True:
        xi = (xs >> i) & 1 if i < n else 0
        v = R + A * xi
        yi = v & 1
        R = (v - Q * yi) >> 1
        y |= yi << i
        seen.add(R)
        i += 1
        if i >= n and R == 0:
            break
        if i > n + 2 * Q.bit_length() + 2 * A.bit_length() + 8:
            return None            # residual never returns to 0: Q does not divide x'
    return y, i, seen


def reachable_residuals(d):
    """Residuals reachable from R = 0 under all input digit sequences."""
    a, t = split_label(d)
    A, Q = d - 1, t * t
    seen, stack = {0}, [0]
    while stack:
        R = stack.pop()
        for xi in (0, 1):
            v = R + A * xi
            yi = v & 1
            R2 = (v - Q * yi) >> 1
            if R2 not in seen:
                seen.add(R2)
                stack.append(R2)
    return seen


def label_from_pair(x, y):
    """The unique d >= 2 with y = x (d-1)/d^2, from the binary pair: d is the larger root of
    y d^2 - x d + x = 0, d = (x + sqrt(x (x - 4 y)))/(2 y); returns None if not integral."""
    disc = x * (x - 4 * y)
    if disc < 0:
        return None
    s = math.isqrt(disc)
    if s * s != disc or (x + s) % (2 * y):
        return None
    return (x + s) // (2 * y)
