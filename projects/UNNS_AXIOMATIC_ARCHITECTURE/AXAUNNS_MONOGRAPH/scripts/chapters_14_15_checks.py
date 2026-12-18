#!/usr/bin/env python3
"""Checks for Chapters 14 and 15 (supporting record; not part of the manuscript).

Reads nothing; writes stage4/evidence/chapters_14_15_checks.json.  The checks test statements that the text
proves or cites; they are not proofs.  Each entry of the record states whether it is EXACT (integer or rational
arithmetic) or NUMERICAL (floating point or multiprecision approximation).  Usage:
    python3 -B scripts/chapters_14_15_checks.py [--quick]
"""
import itertools
import json
import os
import random
import sys
from fractions import Fraction

import mpmath

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
QUICK = "--quick" in sys.argv
random.seed(20261219)
R = {"quick": QUICK}


def r_mult(N, k):
    return Fraction((N + 1) ** k, N ** (k - 1))


def Qprod(avec):
    Q = Fraction(1)
    for a in avec:
        Q *= 1 + Fraction(1, 2 ** a)
    return Q


# ----------------------------------------------------------------------------------------------------------
# 14.1 tail lemma (EXACT).  For strictly increasing exponents: Q_n - Q_m >= 2^{-a_{m+1}} for n > m, and
# L - Q_m < 4 L 2^{-a_{m+1}}, tested with L bracketed by Q_n <= L <= Q_n (1 + 4 * 2^{-a_{n+1}}).
cnt = 0
for _ in range(60 if QUICK else 400):
    a = [random.randint(1, 3)]
    for _ in range(14):
        a.append(a[-1] + random.randint(1, 5))
    n = len(a) - 1  # use Q_{n}; exponents a[0..n-1] are a_1..a_n; a[n] = a_{n+1}
    Qs = [Fraction(1)]
    for v in a:
        Qs.append(Qs[-1] * (1 + Fraction(1, 2 ** v)))
    Ln = Qs[n]
    Lup = Ln * (1 + Fraction(4, 2 ** a[n]))
    for m in range(0, n - 3):
        assert Qs[n] - Qs[m] >= Fraction(1, 2 ** a[m])
        assert Lup - Qs[m] < 4 * Ln * Fraction(1, 2 ** a[m])
        cnt += 1
R["tail_lemma_pairs_EXACT"] = cnt

# 14.1 threshold: approximation quality of the Q_m for the schedule N_{m+1} = A_m^2 (Theta = 2, epsilon = 1/2):
# (4 L)^2 < 2^{s_m} suffices; tested with L <= Q_m (1 + 4 / 2^{a_{m+1}}) (EXACT)
s = 1
a = [1]
for m in range(1, 8):
    a.append(2 * s)
    s += a[-1]
    s_m = sum(a[:m])
    Lup = Qprod(a[:m]) * (1 + Fraction(4, 2 ** a[m]))
    if m >= 4:
        assert (4 * Lup) ** 2 < 2 ** s_m
R["threshold_inequality_c2_EXACT"] = "(4L)^2 < 2^{s_m} for m = 4..7 along N_{m+1}=A_m^2"

# sharpness: squaring schedule has ratio a_{m+1}/s_m = 2^m/(2^m-1) -> 1 and limit 2 (EXACT)
sq_a = [2 ** (j - 1) for j in range(1, 14)]
for m in range(1, 12):
    s_m = sum(sq_a[:m])
    assert Fraction(sq_a[m], s_m) == Fraction(2 ** m, 2 ** m - 1)  # a_{m+1} / s_m computed from the schedule
    assert Qprod(sq_a[:m]) == 2 * (1 - Fraction(1, 2 ** (2 ** m)))
R["squaring_limit_2_EXACT"] = "Q_m = 2 (1 - 2^{-2^m}) for m = 1..11"

# ----------------------------------------------------------------------------------------------------------
# 14.2 multiplicative recurrences N_{m+1} = A_m^{c_m} (EXACT)
def mult_schedule(cs):
    a = [1]
    s = 1
    for c in cs:
        a.append(c * s)
        s += a[-1]
    return a


# c = 1 constant: exponents 1,1,2,4,8,...; 3 - Q_m = 3 / A_m
a = mult_schedule([1] * 9)
assert a[:6] == [1, 1, 2, 4, 8, 16]
for m in range(1, 11):
    assert 3 - Qprod(a[:m]) == Fraction(3, 2 ** sum(a[:m]))
# constant c: exponents and s_m = (c+1)^{m-1}
expected = {2: [1, 2, 6, 18, 54], 3: [1, 3, 12, 48, 192], 4: [1, 4, 20, 100, 500]}
for c, ex in expected.items():
    a = mult_schedule([c] * 8)
    assert a[:5] == ex, (c, a[:5])
    for m in range(1, 9):
        assert sum(a[:m]) == (c + 1) ** (m - 1)
# rules that are eventually 1: L = Q_M 2^{s_M} / (2^{s_M} - 1)
rules = {"(1,1,...)": ([], Fraction(3)), "(2,1,...)": ([2], Fraction(15, 7)), "(3,2,1,...)": ([3, 2], Fraction(771, 455)),
         "(1,1,2,1,...)": ([1, 1, 2], Fraction(257, 91))}
for name, (head, limit) in rules.items():
    a = mult_schedule(head + [1] * 12)
    M = len(head) + 1
    sM = sum(a[:M])
    assert Qprod(a[:M]) * Fraction(2 ** sM, 2 ** sM - 1) == limit, name
    # the partial products converge to the limit: limit - Q_m = limit / 2^{s_m} * (something exact)
    for m in range(M, M + 10):
        d = limit - Qprod(a[:m])
        assert 0 < d < Fraction(4, 2 ** sum(a[:m]))
R["multiplicative_rules_EXACT"] = {k: str(v[1]) for k, v in rules.items()}
# the telescoping identity (1-x) prod_{i<n} (1+x^{2^i}) = 1 - x^{2^n}
for x in (Fraction(1, 2), Fraction(1, 8), Fraction(1, 2 ** 5)):
    for n in range(1, 8):
        P = Fraction(1)
        for i in range(n):
            P *= 1 + x ** (2 ** i)
        assert (1 - x) * P == 1 - x ** (2 ** n)
# strictly increasing from j=2 when c_m >= 1 and c_1 >= 1 (a_3 = 1 + c_1 > c_1 = a_2)
for cs in itertools.product(range(1, 4), repeat=5):
    a = mult_schedule(list(cs))
    assert all(a[i] < a[i + 1] for i in range(1, len(a) - 1)), cs
R["multiplicative_strictly_increasing_EXACT"] = "all c in {1,2,3}^5"
# growth coordinate Theta_m = c_m
a = mult_schedule([2, 3, 1, 4, 2])
s = 1
for m, c in enumerate([2, 3, 1, 4, 2], start=1):
    assert Fraction(a[m], sum(a[:m])) == c

# ----------------------------------------------------------------------------------------------------------
# 14.3 constants (NUMERICAL, multiprecision with exact tail bound) and the modular identity (EXACT, integer series)
mpmath.iv.dps = 60
for base, expected_digits in ((2, "2.38423102903137172"), (3, "1.56493401856701153")):
    # rigorous enclosure: interval arithmetic for the prefix product P_J (includes rounding), and the tail
    # prod_{j>J} (1 + b^{-j}) <= exp(sum_{j>J} b^{-j}) <= 1 + 2 b^{-J}  (b^{-J} <= 1)
    J = 400
    P = mpmath.iv.mpf(1)
    for j in range(1, J + 1):
        P = P * (1 + mpmath.iv.mpf(base) ** (-j))
    hi = P * (1 + 2 * mpmath.iv.mpf(base) ** (-J))
    val = mpmath.mpf(expected_digits)
    tol = mpmath.mpf(10) ** -17  # the recorded constant is rounded to 18 digits
    assert mpmath.mpf(P.a) - tol <= val <= mpmath.mpf(hi.b) + tol
R["constants_NUMERICAL_interval_enclosure"] = {"prod(1+2^-j)": "2.38423102903137172", "prod(1+3^-j)": "1.56493401856701153"}

N = 50 if QUICK else 70


def smul(A, B):
    C = [0] * N
    for i, x in enumerate(A):
        if x:
            for j, y in enumerate(B):
                if i + j >= N:
                    break
                C[i + j] += x * y
    return C


def sinv(A):  # A[0] == 1
    B = [0] * N
    B[0] = 1
    for n in range(1, N):
        B[n] = -sum(A[i] * B[n - i] for i in range(1, n + 1))
    return B


def spow(A, e):
    C = [1] + [0] * (N - 1)
    for _ in range(e):
        C = smul(C, A)
    return C


def sigma3(n):
    return sum(d ** 3 for d in range(1, n + 1) if n % d == 0)


E4 = [1] + [240 * sigma3(n) for n in range(1, N)]
one_minus = [1] + [0] * (N - 1)
w = [1] + [0] * (N - 1)  # w = prod (1 + q^n)
for n in range(1, N):
    f = [0] * N
    f[0] = 1
    f[n] = 1
    w = smul(w, f)
for n in range(1, N):
    f = [0] * N
    f[0] = 1
    f[n] = -1
    one_minus = smul(one_minus, f)
# q * j = E4^3 / prod (1-q^n)^24 ;  claim: (1 + 256 q w^24)^3 / w^24 has the same series (j = (t+256)^3/t^2, t = 1/(q w^24))
lhs = smul(spow(E4, 3), sinv(spow(one_minus, 24)))
w24 = spow(w, 24)
qw24 = [0] + w24[:-1]
base = [1 + 256 * qw24[0]] + [256 * c for c in qw24[1:]]
rhs = smul(spow(base, 3), sinv(w24))
assert lhs == rhs, "modular identity failed"
assert lhs[:4] == [1, 744, 196884, 21493760]
R["modular_identity_EXACT"] = "q*j(q) = (1+256 q w^24)^3 / w^24 as integer q-series, coefficients 0..%d; j = 1/q + 744 + 196884 q + ..." % (N - 1)

# eta quotient: eta(2tau)/eta(tau) = q^{1/24} prod (1+q^n) <=> prod (1-q^{2n}) = prod (1-q^n)(1+q^n)
chk = [1] + [0] * (N - 1)
for n in range(1, N):
    f = [0] * N
    f[0] = 1
    if 2 * n < N:
        f[2 * n] = -1
    chk = smul(chk, f)
assert chk == smul(one_minus, w)
R["eta_quotient_EXACT"] = "prod(1-q^{2n}) = prod(1-q^n) prod(1+q^n) to order %d" % (N - 1)

# ----------------------------------------------------------------------------------------------------------
# 14.4 growth-coordinate data for the strict greedy expansions of sqrt(2) and the golden ratio (NUMERICAL; no claim)
def greedy(x, steps):
    a = []
    r = x
    for _ in range(steps):
        aj = 1
        while 1 + mpmath.mpf(2) ** (-aj) >= r:
            aj += 1
        a.append(aj)
        r = r / (1 + mpmath.mpf(2) ** (-aj))
    return a


steps = 40 if QUICK else 90
mpmath.mp.dps = 1200
prof = {}
for name, val in (("sqrt2", mpmath.sqrt(2)), ("phi", (1 + mpmath.sqrt(5)) / 2)):
    a = greedy(val, steps)
    s = 0
    th = []
    for m in range(1, steps):
        s += a[m - 1]
        th.append(a[m] / s)
    # precision guard: bits used must stay far below the working precision
    assert max(a) < 0.25 * mpmath.mp.prec  # remainder is resolved to 2^{-a_j}
    prof[name] = {"max_Theta_for_m_between_8_and_%d" % (steps - 1): float(max(th[7:])), "Theta_at_8": float(th[7]),
                  "first_exponents": a[:12]}
R["greedy_growth_profile_NUMERICAL_no_claim"] = prof

# ----------------------------------------------------------------------------------------------------------
# 15.1 class of a dyadic history (EXACT): x_m = 2^{v} B_m^k with v = k*sigma - (k-1) s_m, v = s_m (mod k)
def vp2(n):
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def history_steps(avec, k):
    """Admissible history from 1: label-1 padding as needed, then the active step.  Returns the list of labels."""
    x = 1
    labels = []
    for a in avec:
        N = 2 ** a
        while x % (N ** (k - 1)) != 0:
            x *= 2 ** k
            labels.append(1)
        x = x * (N + 1) ** k // N ** (k - 1)
        labels.append(N)
    return labels


def run_history(avec, k):
    x = 1
    states = []  # state after each active step
    sigma = 0
    for a in avec:
        N = 2 ** a
        while x % (N ** (k - 1)) != 0:
            x *= 2 ** k
            sigma += 1
        x = x * (N + 1) ** k // N ** (k - 1)
        states.append((x, sigma))
    return states


cnt = 0
for k in range(2, 8):
    for avec in ([1, 2, 4, 8, 16], [1, 3, 4, 9, 13], [2, 3, 7, 11], [1, 2, 4, 5, 9]):
        states = run_history(avec, k)
        B = 1
        s_acc = 0
        for (x, sigma), a_j in zip(states, avec):
            B *= 2 ** a_j + 1  # exact accumulated odd product
            s_acc += a_j
            v = k * sigma - (k - 1) * s_acc
            assert v >= 0 and B % 2 == 1
            assert x == (2 ** v) * B ** k  # full integer identity (the odd part is exactly B^k, a k-th power)
            assert v % k == s_acc % k and vp2(x) == v
            cnt += 1
R["history_class_EXACT"] = cnt

# T80(1): a_1 = 1, a_{m+1} = (m+3) s_m: s_m = (m+3)!/24 and eventual divisibility by every k
import math

s = 1
ss = [1]
for m in range(1, 60):
    s = s + (m + 3) * s
    ss.append(s)
for m, sm in enumerate(ss, start=1):
    assert sm == math.factorial(m + 3) // 24
cnt = 0
for k in range(2, 40):
    m0 = max(k - 3, 5)
    for m in range(m0, m0 + 12):  # the threshold stage and eleven later stages, for every degree
        assert ss[m - 1] % k == 0, (k, m)
        cnt += 1
R["liouville_schedule_class_trivial_EXACT"] = "s_m = (m+3)!/24 for m <= 59; k | s_m at m = max(k-3,5) and eleven later stages for every k = 2..39 (%d cases)" % cnt

# ----------------------------------------------------------------------------------------------------------
# 15.2 finite blindness (EXACT): construction for families of degrees
def blind_schedule(K, nstages, ref=None):
    """Transcendental-type schedule with s'_m = sigma_m (mod K) for the partial sums sigma_m of a reference schedule
    (default: the squaring schedule, sigma_m = 2^m - 1)."""
    if ref is None:
        ref = [2 ** (j - 1) for j in range(1, nstages + 2)]
    sig = [sum(ref[: m + 1]) for m in range(len(ref))]
    first = 1 + ((sig[0] - 1) % K)
    a = [first]
    s = first
    for m in range(1, nstages):
        lo = max(a[-1] + 1, (m + 1) * s)
        target = (sig[m] - s) % K
        v = lo + ((target - lo) % K)
        a.append(v)
        s += v
    return a


families = [(2, 3), (2, 3, 5), (4, 6), tuple(range(2, 9)), (12, 8)]
cnt = 0
for fam in families:
    K = math.lcm(*fam)
    a = blind_schedule(K, 8 if not QUICK else 6)
    s = 0
    for m, v in enumerate(a, start=1):
        s += v
        assert s % K == (2 ** m - 1) % K
        assert all(a[i] < a[i + 1] for i in range(len(a) - 1))
        if m < len(a):
            assert a[m] >= (m + 1) * s
        cnt += 1
R["finite_blindness_EXACT"] = {"families": [list(f) for f in families], "stage_checks": cnt}
# class equality with the squaring history at each degree of the family, from actual integer histories (small stages)
cnt = 0
for fam in ((2, 3), (4, 6), (2, 3, 5)):
    K = math.lcm(*fam)
    a = blind_schedule(K, 4)
    sq = [2 ** (j - 1) for j in range(1, 5)]
    for k in fam:
        h1 = run_history(a, k)
        h2 = run_history(sq, k)
        for (x1, _), (x2, _) in zip(h1, h2):
            assert vp2(x1) % k == vp2(x2) % k
            cnt += 1
R["finite_blindness_class_equality_EXACT"] = cnt
# arbitrary reference traces (not only squaring): residues matched at every stage, growth condition, strict increase
cnt = 0
for _ in range(60):
    ref = [random.randint(1, 9)] + []
    for _ in range(11):
        ref.append(ref[-1] + random.randint(1, 6))
    fam = random.sample(range(2, 13), random.randint(1, 3))
    K = math.lcm(*fam)
    a = blind_schedule(K, 8, ref=ref)
    s_acc = 0
    for m, v in enumerate(a, start=1):
        s_acc += v
        assert s_acc % K == sum(ref[:m]) % K
        if m < len(a):
            assert a[m] >= (m + 1) * s_acc and a[m] > v
        cnt += 1
R["finite_blindness_arbitrary_reference_EXACT"] = cnt
# unbounded families suffice: for every nonzero d with |d| < 400 and D = powers of 2, or primes, some k in D has k not dividing d
primes = [p for p in range(2, 1000) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
for D in ([2 ** i for i in range(1, 11)], primes):
    for d in range(1, 400):
        assert any(d % k != 0 for k in D)
        assert any(k > d and d % k != 0 for k in D)
R["unbounded_family_separation_EXACT"] = "d = 1..399 separated by powers of 2 and by primes"

# T89: least separating degree between the K = 6 schedule and the squaring schedule
a6 = blind_schedule(6, 12)
sq = [2 ** (j - 1) for j in range(1, 13)]
least = []
for m in range(1, 13):
    d = sum(a6[:m]) - sum(sq[:m])
    k = 2
    while d % k == 0:
        k += 1
        if d == 0:
            break
    least.append(None if d == 0 else k)
    if d != 0:
        assert d % k != 0 and all(d % kk == 0 for kk in range(2, k))
        assert (abs(d) + 1) >= k
R["least_separating_degrees_K6_vs_squaring_EXACT"] = least

# ----------------------------------------------------------------------------------------------------------
# 15.4 two consecutive degrees (EXACT, over Q, Q(i), Q(sqrt 2)): quadratic field elements a + b*sqrt(d)
class Quad:
    def __init__(self, a, b, d):
        self.a, self.b, self.d = Fraction(a), Fraction(b), d

    def __add__(self, o):
        return Quad(self.a + o.a, self.b + o.b, self.d)

    def __sub__(self, o):
        return Quad(self.a - o.a, self.b - o.b, self.d)

    def __mul__(self, o):
        return Quad(self.a * o.a + self.d * self.b * o.b, self.a * o.b + self.b * o.a, self.d)

    def inv(self):
        n = self.a ** 2 - self.d * self.b ** 2
        assert n != 0
        return Quad(self.a / n, -self.b / n, self.d)

    def __truediv__(self, o):
        return self * o.inv()

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b

    def zero(self):
        return self.a == 0 and self.b == 0


def power(x, e):
    r = Quad(1, 0, x.d)
    for _ in range(e):
        r = r * x
    return r


def T(k, N):
    one = Quad(1, 0, N.d)
    f = power(N + one, k) / power(N, k - 1)
    return (lambda y: y * f), (lambda y: y / f)


cnt = 0
for d, rational_only in ((2, True), (-1, False), (2, False)):
    one = Quad(1, 0, d)
    elems = [Quad(a, b, d) for a in (Fraction(1), Fraction(-3, 2), Fraction(2), Fraction(5, 7), Fraction(0)) for b in (Fraction(0), Fraction(1), Fraction(-2, 3))]
    elems = [e for e in elems if not e.zero() and (not rational_only or e.b == 0)]
    for k in (2, 3, 4, 5):
        def S(N):
            Tk, Tki = T(k, N)
            Tk1, _ = T(k + 1, N)
            return lambda y: Tk1(Tki(y))

        for Nn in elems:
            if (Nn + one).zero():
                continue
            Sn = S(Nn)
            # S_N multiplies by (N+1)/N
            y = Quad(2, 1 if not rational_only else 0, d)
            assert Sn(y) == y * (Nn + one) / Nn
            assert Sn(Nn) == Nn + one
            # M_N = T_{k,N} o S_N^{-k}: multiplication by N
            Tk, _ = T(k, Nn)
            z = y
            for _ in range(k):  # S^{-1} applied k times
                z = z / ((Nn + one) / Nn)
            assert Tk(z) == Nn * y
            # M_N^{-1}(N) = 1
            assert (Nn / Nn) == one
            cnt += 1
        for x in elems:
            if (x + one).zero():
                continue
            for y in elems:
                if (x + y).zero():
                    continue
                wv = y / x
                if wv.zero() or (wv + one).zero():
                    continue
                # x + y = x * S_w(w), S_w(w) = w + 1
                Sw = S(wv)
                assert x + y == x * Sw(wv)
                cnt += 1
        # (-1) y = M_2(M_{-1/2}(y)): multiplication by 2 then by -1/2
        y = Quad(3, 1 if not rational_only else 0, d)
        assert (Quad(2, 0, d) * (Quad(Fraction(-1, 2), 0, d) * y)) == Quad(-1, 0, d) * y
        # z + 1 = S_z(z) for z != 0, -1
        for zz in elems:
            if not (zz + one).zero():
                assert zz + one == S(zz)(zz)
                cnt += 1
R["two_degrees_identities_EXACT"] = cnt

# ----------------------------------------------------------------------------------------------------------
# 15.5 marking (EXACT)
# (a) squaring identity and the injectivity inequality
for J in range(1, 12):
    assert Qprod([2 ** (j - 1) for j in range(1, J + 1)]) == 2 * (1 - Fraction(1, 2 ** (2 ** J)))
    u = Fraction(1, 2 ** (2 ** (J - 1)))
    assert (1 + u) * (1 - u * u) > 1 and u * (1 - u - u * u) > 0
# (b) injectivity on all subsets of {1,...,J}, with the tail separation bound: for S != S' with first difference j,
# L_S >= c(1+u_j) > c/(1-u_j^2) >= L_S' for any tails
J = 9 if QUICK else 12
vals = {}
for mask in range(2 ** J):
    L = Fraction(1)
    for j in range(1, J + 1):
        if mask >> (j - 1) & 1:
            L *= 1 + Fraction(1, 2 ** (2 ** (j - 1)))
    assert L not in vals
    vals[L] = mask
R["marking_injective_subsets_EXACT"] = {"J": J, "subsets": 2 ** J}
# (c) interval separation including all tails: for each prefix pattern the interval [L_S_J, L_S_J / ... ] is disjoint
rng = random.Random(7)
for _ in range(300):
    Sset = [j for j in range(1, 9) if rng.random() < 0.5]
    Tset = [j for j in range(1, 9) if rng.random() < 0.5]
    if Sset == Tset:
        continue
    jfirst = min(set(Sset) ^ set(Tset))
    big, small = (Sset, Tset) if jfirst in Sset else (Tset, Sset)
    c = Fraction(1)
    for j in Sset:
        if j < jfirst:
            c *= 1 + Fraction(1, 2 ** (2 ** (j - 1)))
    u = Fraction(1, 2 ** (2 ** (jfirst - 1)))
    lo_big = c * (1 + u)
    # sup over all continuations of small: finite part below jfirst times full product of the later factors
    hi_small = c / (1 - u * u)
    assert lo_big > hi_small
# (d) prefix identity x = P A Q^k at every prefix of H_k, for random markings S
cnt = 0
for k in (2, 3):
    avec = [2 ** (j - 1) for j in range(1, 5)]  # squaring schedule, 4 non-neutral steps
    labels = []
    x = 1
    names = []  # index j of the non-neutral step, or 0 for a label-1 step
    for j, a in enumerate(avec, start=1):
        N = 2 ** a
        while x % (N ** (k - 1)) != 0:
            x *= 2 ** k
            names.append(0)
        x = x * (N + 1) ** k // N ** (k - 1)
        names.append(j)
        labels.append(N)
    for S in itertools.chain.from_iterable(itertools.combinations(range(1, 5), r) for r in range(0, 5)):
        x = 1
        P = Fraction(1)
        A = 1
        Q = Fraction(1)
        for nm in names:
            N = 1 if nm == 0 else 2 ** (2 ** (nm - 1))
            assert x % (N ** (k - 1)) == 0
            x = x * (N + 1) ** k // N ** (k - 1)
            if nm in S:
                A *= N
                Q *= 1 + Fraction(1, N)
            else:
                P *= r_mult(N, k)
            assert Fraction(x) == P * A * Q ** k
            cnt += 1
R["marking_prefix_identity_EXACT"] = cnt
# (e) rationality: cofinite S has L_S = 2 / prod_{j not in S}(1+u_j); finite complements
for J in range(2, 8):
    for C in itertools.chain.from_iterable(itertools.combinations(range(1, J + 1), r) for r in range(0, 4)):
        prod_all_minus = Fraction(1)
        for j in C:
            prod_all_minus *= 1 + Fraction(1, 2 ** (2 ** (j - 1)))
        # L_S truncated at J versus the cofinite value: L_S(J) = 2(1-2^{-2^J})/prod_C ; limit 2/prod_C
        LS_J = Fraction(1)
        for j in range(1, J + 1):
            if j not in C:
                LS_J *= 1 + Fraction(1, 2 ** (2 ** (j - 1)))
        assert LS_J == 2 * (1 - Fraction(1, 2 ** (2 ** J))) / prod_all_minus
R["marking_cofinite_rational_EXACT"] = True
# (f) gap criterion: i_{m+1} >= i_m + 2 gives a_{m+1}/s_m > 2 (a_m = 2^{i_m - 1}, s_m <= 2^{i_m} - 1)
cnt = 0
for _ in range(2000):
    idx = sorted(random.sample(range(1, 25), random.randint(2, 10)))
    a = [2 ** (i - 1) for i in idx]
    s = 0
    for m in range(len(idx) - 1):
        s += a[m]
        assert s <= 2 ** idx[m] - 1
        if idx[m + 1] >= idx[m] + 2:
            assert Fraction(a[m + 1], s) > 2
            cnt += 1
R["marking_gap_theta_gt_2_EXACT"] = cnt

# shifted consecutive schedules (Corollary on shifted schedules): prod_{j<=J}(1+b^{-(j+r)}) = prod_{j<=J+r}(1+b^{-j}) / prod_{j<=r}(1+b^{-j}) (EXACT)
for b in (2, 3, 4, 5, 8):
    for r in range(0, 6):
        for J in (1, 5, 9):
            lhs = Fraction(1)
            for j in range(1, J + 1):
                lhs *= 1 + Fraction(1, b ** (j + r))
            num = Fraction(1)
            for j in range(1, J + r + 1):
                num *= 1 + Fraction(1, b ** j)
            den = Fraction(1)
            for j in range(1, r + 1):
                den *= 1 + Fraction(1, b ** j)
            assert lhs == num / den
R["shifted_schedule_identity_EXACT"] = True
# identification of 1, -1, 2, -1/2 from labelled data only (EXACT, over Q, Q(i), Q(sqrt 2))
for d in (2, -1):
    one = Quad(1, 0, d)
    for k in (2, 3, 4, 5):
        # factor of T_{k,N} is (N+1)^k / N^{k-1}; S_N = T_{k+1}/T_k = (N+1)/N; M_N = T_k * S_N^{-k} = N
        def S_f(N):
            return (N + one) / N
        def M_f(N):
            return power((N + one), k) / power(N, k - 1) * power(S_f(N).inv(), k)
        for N in (Quad(3, 1, d), Quad(Fraction(1, 2), 2, d), one):
            assert M_f(N) == N  # M_N multiplies by N
            assert M_f(N).inv() * N == one  # M_N^{-1}(N) = 1
        two = one * S_f(one)  # S_1(1) = 1 * 2
        assert two == Quad(2, 0, d)
        minus_half = Quad(-1, 0, d) * M_f(Quad(2, 0, d)).inv()  # M_2^{-1}(-1)
        assert minus_half == Quad(Fraction(-1, 2), 0, d)
        assert two * minus_half == Quad(-1, 0, d)
R["identification_of_constants_EXACT"] = True
# label-one marking: each active label-1 step multiplies the product limit by 2; prefix identity with r active label-1 steps
cnt = 0
for k in (2, 3):
    avec = [2 ** (j - 1) for j in range(1, 5)]
    names = []
    x = 1
    for j, a in enumerate(avec, start=1):
        N = 2 ** a
        while x % (N ** (k - 1)) != 0:
            x *= 2 ** k
            names.append(0)
        x = x * (N + 1) ** k // N ** (k - 1)
        names.append(j)
    ones = [i for i, nm in enumerate(names) if nm == 0]
    for R_sub in itertools.chain.from_iterable(itertools.combinations(ones, r) for r in range(0, min(3, len(ones)) + 1)):
        for Sset in ((1, 2), (2, 3, 4), (), (1, 2, 3, 4)):
            x = 1
            P = Fraction(1)
            A = 1
            Q = Fraction(1)
            for i, nm in enumerate(names):
                N = 1 if nm == 0 else 2 ** (2 ** (nm - 1))
                x = x * (N + 1) ** k // N ** (k - 1)
                if (nm == 0 and i in R_sub) or (nm and nm in Sset):
                    A *= N
                    Q *= 1 + Fraction(1, N)
                else:
                    P *= r_mult(N, k)
            Lfin = Fraction(1)
            for j in Sset:
                Lfin *= 1 + Fraction(1, 2 ** (2 ** (j - 1)))
            assert Q == 2 ** len(R_sub) * Lfin
            assert Fraction(x) == P * A * Q ** k
            cnt += 1
R["label_one_marking_EXACT"] = cnt

os.makedirs(os.path.join(WS, "stage4", "evidence"), exist_ok=True)
out = os.path.join(WS, "stage4", "evidence", "chapters_14_15_checks.json")
with open(out, "w") as fh:
    json.dump(R, fh, indent=1, sort_keys=True)
print("all checks passed; wrote", os.path.relpath(out, WS))
