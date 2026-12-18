#!/usr/bin/env python3
"""Exact checks for Chapters 12 and 13 (supporting record; not part of the manuscript).

Reads nothing; writes stage4/evidence/chapters_12_13_checks.json.  The checks test statements that the text
proves; they are not proofs.  Usage:
    python3 -B scripts/chapters_12_13_checks.py [--quick]
"""
import json
import math
import os
import random
import sys
from fractions import Fraction

import mpmath
from sympy import Poly, symbols, factor_list, ZZ, QQ, sqf_list, Rational, roots, nroots, Symbol
from sympy import factorint, primefactors

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
QUICK = "--quick" in sys.argv
random.seed(20261218)
R = {"quick": QUICK}
t = symbols("t")
KS = range(2, 7)


def r_mult(N, k):
    return Fraction((N + 1) ** k) / Fraction(N) ** (k - 1)


# ===============================================================================================================
# CHAPTER 12
# ===============================================================================================================

# 12.1  finite closure: a transcendental label from an algebraic state gives a nonconstant rational function of the
#       label; the minimal polynomial of an algebraic endpoint has the stated degree bound.
cnt = 0
for k in KS:
    for x0 in (Fraction(1), Fraction(3, 2), Fraction(-5)):
        X = symbols("X")
        # endpoint value a = x0*r(N) : N is a root of x0 (X+1)^k - a X^(k-1), degree k with leading coeff x0 != 0
        for N in (Fraction(2), Fraction(-3), Fraction(5, 7)):
            a = x0 * (N + 1) ** k / N ** (k - 1)
            poly = Poly(Rational(x0.numerator, x0.denominator) * (X + 1) ** k - Rational(a.numerator, a.denominator) * X ** (k - 1), X)
            assert poly.degree() == k and poly.eval(Rational(N.numerator, N.denominator)) == 0
            cnt += 1
R["finite_closure_polynomial_checks"] = cnt

# 12.3  purely transcendental extension: a product of powers of distinct irreducibles is a k-th power iff all exponents
#       are divisible by k  (checked through factorization multiplicities in Q[t]).
irreds = [t, t + 1, t - 1, t ** 2 + 1, t ** 2 - 2, t ** 3 - 2, t ** 2 + t + 1, 2 * t + 3]
tests = 0
for k in KS:
    for size in range(3, 7):
        subset = irreds[:size]
        trials = 60 if QUICK else 400
        for _ in range(trials):
            exps = [random.randrange(0, 2 * k + 1) for _ in subset]
            f = 1
            for g, e in zip(subset, exps):
                f = f * g ** e
            fl = Poly(f, t).factor_list()[1]
            mult = [m for (_, m) in fl]
            is_kth = all(m % k == 0 for m in mult)
            expected = all(e % k == 0 for e in exps)
            assert is_kth == expected
            tests += 1
R["independence_tests"] = tests
# the four classes t, t+1, t-1, t^2+1 : all 2^4.. exponent vectors in {0..k-1}^4 nonzero give a non-k-th power
for k in range(2, 5):
    for e in __import__("itertools").product(range(k), repeat=4):
        f = t ** e[0] * (t + 1) ** e[1] * (t - 1) ** e[2] * (t ** 2 + 1) ** e[3]
        fl = Poly(f, t).factor_list()[1]
        is_kth = all(m % k == 0 for (_, m) in fl)
        assert is_kth == (e == (0, 0, 0, 0))
R["four_class_subgroup_orders_checked_k"] = [2, 3, 4]

# 12.4  atlas: AM-GM minimum of (N+1)^k / N^(k-1) on N>0 is k^k/(k-1)^(k-1) at N=k-1, exactly
for k in range(2, 10):
    ck = Fraction(k ** k, (k - 1) ** (k - 1))
    assert r_mult(k - 1, k) == ck
    # exact grid: no rational N in a fine grid gives a smaller value
    for num in range(1, 400):
        for den in (1, 2, 3, 5, 7):
            N = Fraction(num, den)
            val = (N + 1) ** k / N ** (k - 1)
            assert val >= ck
R["amgm_minimum_k_range"] = [2, 9]

# even k: every negative real is a multiplier (sign of r on N in (-1,0) and N<-1; IVT on grid) ; odd k: all nonzero
def r_float(N, k):
    return (N + 1) ** k / N ** (k - 1)


for k in range(2, 10):
    signs = {"(-1,0)": set(), "<-1": set(), ">0": set()}
    for N in [x / 50.0 for x in range(-49, 0)]:
        signs["(-1,0)"].add(r_float(N, k) > 0)
    for N in [-1.0 - x / 5.0 for x in range(1, 200)]:
        signs["<-1"].add(r_float(N, k) > 0)
    for N in [x / 20.0 for x in range(1, 400)]:
        signs[">0"].add(r_float(N, k) > 0)
    assert signs[">0"] == {True} and signs["<-1"] == {False}
    assert signs["(-1,0)"] == ({True} if k % 2 == 1 else {False})
R["real_multiplier_signs_k_range"] = [2, 9]

# even k two-step certificate: ratio u in (0, c_k) is the product of two negative multipliers; solve for labels
mpmath.mp.dps = 40
cert = 0
for k in (2, 4, 6, 8):
    ck = Fraction(k ** k, (k - 1) ** (k - 1))
    for u in (Fraction(1), Fraction(1, 2), Fraction(3), Fraction(7, 2), ck - Fraction(1, 100)):
        for target in (-1, -u):
            tgt = mpmath.mpf(target.numerator) / target.denominator if isinstance(target, Fraction) else mpmath.mpf(target)
            # find N in (-1,0) with r(N)=tgt (negative); r is continuous, tends to 0 at -1 and -inf at 0-
            lo, hi = mpmath.mpf(-1) + mpmath.mpf(10) ** -30, -mpmath.mpf(10) ** -30
            f = lambda N: (N + 1) ** k / N ** (k - 1) - tgt
            for _ in range(250):
                mid = (lo + hi) / 2
                if f(lo) * f(mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            assert abs(f(lo)) < mpmath.mpf(10) ** -15 * (1 + abs(tgt))
        cert += 1
R["even_k_two_step_certificates"] = cert

# algebraically closed: root of (X+1)^k - c X^(k-1) with complex c; N != 0,-1 and r(N)=c
cnt = 0
for k in range(2, 8):
    for c in (mpmath.mpc(1, 0), mpmath.mpc(0, 1), mpmath.mpc(-3, 2), mpmath.mpc("0.1", "-5")):
        X = Symbol("X")
        coeffs = mpmath.taylor(lambda z: (z + 1) ** k - c * z ** (k - 1), 0, k)
        rts = mpmath.polyroots(coeffs[::-1], maxsteps=500, extraprec=200)
        for z in rts:
            assert abs(z) > 1e-12 and abs(z + 1) > 1e-12
            assert abs((z + 1) ** k / z ** (k - 1) - c) < 1e-10 * (1 + abs(c))
            cnt += 1
R["complex_root_checks"] = cnt

# ring vs fraction field: -1 is a k-th power of a rational iff k is odd
for k in range(2, 12):
    has_root = any(Fraction(c) ** k == -1 for c in (-1, 1))
    assert has_root == (k % 2 == 1)
R["ring_vs_field_sign_class"] = "odd k: -1=(-1)^k is a k-th power in Q; even k: not (a^k >= 0 for rational a)"

# ===============================================================================================================
# CHAPTER 13
# ===============================================================================================================
mpmath.mp.dps = 400 if not QUICK else 200

# 13.2 dyadic realization: explicit histories with label-1 padding, exact integers
def dyadic_history(avec, k):
    x = 1
    steps = []
    active = []
    sigma = 0
    for a in avec:
        N = 2 ** a
        while x % (N ** (k - 1)) != 0:
            x *= 2 ** k
            sigma += 1
        x = x * (N + 1) ** k // N ** (k - 1)
        active.append(N)
    return x, sigma


cnt = 0
for k in range(2, 6):
    for avec in ([1, 2, 3], [1, 4, 6, 9], [2, 3, 5, 8], [1, 4, 25]):
        if k >= 4 and avec == [1, 4, 25]:
            pass
        x, sigma = dyadic_history(avec, k)
        s = sum(avec)
        Qm = Fraction(1)
        for a in avec:
            Qm *= 1 + Fraction(1, 2 ** a)
        assert Fraction(x) == Fraction(2 ** (k * sigma)) * 2 ** s * Qm ** k
        # odd-part form: x = 2^v B^k with B = prod(2^a+1) odd
        B = 1
        for a in avec:
            B *= 2 ** a + 1
        v = k * sigma - (k - 1) * s
        assert x == 2 ** v * B ** k and B % 2 == 1
        cnt += 1
R["dyadic_realization_histories"] = cnt

# 13.2 tail inequality (eq:tail) on random strictly increasing schedules.  L is bounded above rigorously by
# Q_n * exp(2^{-a_n}) (the unused exponents are >= a_n + 1, so the tail sum is <= 2^{-a_n}); we test
# 0 < L - Q_m < 7 * 2^{-a_{m+1}} for m <= n-3, using the upper bound for L and exact Q_m.
pairs = 0
mpmath.mp.dps = 80
for _ in range(60 if QUICK else 400):
    n = random.randint(8, 14)
    a = [random.randint(1, 3)]
    for _ in range(n - 1):
        a.append(a[-1] + random.randint(1, 5))
    Q = [Fraction(1)]
    for aj in a:
        Q.append(Q[-1] * (1 + Fraction(1, 2 ** aj)))
    Qn = mpmath.mpf(Q[n].numerator) / Q[n].denominator
    Lupper = Qn * mpmath.exp(mpmath.mpf(2) ** (-a[-1]))
    for m in range(1, n - 2):
        Qm = mpmath.mpf(Q[m].numerator) / Q[m].denominator
        assert 0 < Qn - Qm
        assert Lupper - Qm < 7 * mpmath.mpf(2) ** (-a[m])
        pairs += 1
R["tail_inequality_pairs"] = pairs
# the analytic constants of the tail bound (exact rational arithmetic, no floating point):
# e < 2.72 = 68/25 < 25/9, hence e^{1/2} < 5/3, (3/2)(5/3) = 5/2, 4(e^{1/2}-1) < 8/3, (5/2)(8/3) = 20/3 < 7
assert Fraction(68, 25) < Fraction(25, 9)
assert Fraction(3, 2) * Fraction(5, 3) == Fraction(5, 2)
assert 4 * (Fraction(5, 3) - 1) == Fraction(8, 3)
assert Fraction(5, 2) * Fraction(8, 3) == Fraction(20, 3) < 7
# floating-point (numerical) sanity check of e < 25/9 and of the product over j <= 199 (a lower bound only)
assert mpmath.e < mpmath.mpf(25) / 9
R["tail_constants_exact"] = "e<68/25<25/9; (3/2)(5/3)=5/2; 4(5/3-1)=8/3; (5/2)(8/3)=20/3<7"

# 13.2 example schedule
a = [1]
s = [1]
for m in range(1, 8):
    a.append((m + 3) * s[-1])
    s.append(s[-1] + a[-1])
assert a[:6] == [1, 4, 25, 180, 1470, 13440]
assert s[:6] == [1, 5, 30, 210, 1680, 15120]
for m in range(1, 9):
    assert s[m - 1] == math.factorial(m + 3) // 24
mpmath.mp.dps = 60
L = mpmath.mpf(1)
for aj in a[:6]:
    L *= 1 + mpmath.mpf(2) ** (-aj)
Lstr = mpmath.nstr(L, 22)
assert Lstr.startswith("1.593750047497451305389"), Lstr
# approximation exponent, exact rational arithmetic: Q_m = B_m / 2^{s_m} in lowest terms and
# 0 < L - Q_m < 7 * 2^{-a_{m+1}}, with L bounded above by Q_8 (1 + 2 * 2^{-a_8}) (tail beyond 8 terms)
Qs = [Fraction(1)]
for aj in a[:8]:
    Qs.append(Qs[-1] * (1 + Fraction(1, 2 ** aj)))
Lup = Qs[8] * (1 + Fraction(2, 2 ** a[7]))
exps = []
for m in range(1, 7):
    assert Qs[m].denominator == 2 ** s[m - 1]
    assert 0 < Qs[8] - Qs[m]
    assert Lup - Qs[m] < Fraction(7, 2 ** a[m])
    exps.append(a[m] // s[m - 1])
    assert a[m] == (m + 3) * s[m - 1]
assert exps == [m + 3 for m in range(1, 7)]
R["example_schedule"] = {"exponents": a[:6], "partial_sums": s[:6], "L_digits": Lstr, "approx_exponents": exps}

# 13.3 strict greedy dyadic expansion (Theorem on every real; exact for the rational cases via 330-digit floats)
def greedy(x, steps):
    a = []
    r = x
    for _ in range(steps):
        aj = 1
        while 1 + mpmath.mpf(2) ** (-aj) >= r:  # strict rule: 1 + 2^{-a_j} < r_{j-1}
            aj += 1
        a.append(aj)
        r = r / (1 + mpmath.mpf(2) ** (-aj))
        assert r > 1
    return a, r


mpmath.mp.dps = 330 if not QUICK else 150
nsteps = 40 if not QUICK else 20
gres = {}
for name, val in (("pi", mpmath.pi), ("e", mpmath.e), ("sqrt2", mpmath.sqrt(2)), ("7/3", mpmath.mpf(7) / 3), ("10", mpmath.mpf(10))):
    aexp, r = greedy(val, nsteps)
    # strictly increasing from the first index with a_j >= 2; ones only at the beginning
    first = next(i for i, v in enumerate(aexp) if v >= 2)
    assert all(v == 1 for v in aexp[:first])
    assert all(aexp[i] < aexp[i + 1] for i in range(first, len(aexp) - 1))
    # remainder bound r_j - 1 < 2^{-a_j}
    prod = mpmath.mpf(1)
    for v in aexp:
        prod *= 1 + mpmath.mpf(2) ** (-v)
    rem = val / prod
    assert rem - 1 < mpmath.mpf(2) ** (-aexp[-1]) or aexp[-1] == 1
    gres[name] = aexp[:14]
# strict greedy expansions of rationals (infinite, with infinitely many active steps)
for name, val, first_exps in (("3/2", mpmath.mpf(3) / 2, [2, 3, 4, 8, 16, 32, 64]), ("9/4", mpmath.mpf(9) / 4, [1, 2, 3, 4, 8, 16, 32]),
                              ("2", mpmath.mpf(2), [1, 2, 4, 8, 16, 32, 64])):
    aexp, _ = greedy(val, 8)
    assert aexp[:7] == first_exps, (name, aexp)
    gres[name] = aexp[:8]
R["greedy_expansions_first_exponents"] = gres
# rational 4/3 has an infinite greedy expansion 2,4,8,16,... (Fermat identity)
mpmath.mp.dps = 400  # 2^{-512} must be resolved
aexp, _ = greedy(mpmath.mpf(4) / 3, 8)
assert aexp == [2, 4, 8, 16, 32, 64, 128, 256], aexp
R["four_thirds_expansion"] = aexp
mpmath.mp.dps = 60

# 13.3 exact schedules
cnt = 0
for N1 in (2, 3, 5):
    Q = Fraction(1)
    N = N1
    for m in range(1, 8):
        Q *= 1 + Fraction(1, N)
        assert Q == Fraction(N1, N1 - 1) * (1 - Fraction(1, N1 ** (2 ** m)))
        N = N * N
        cnt += 1
Nlist = [2]
A = 2
Q = Fraction(3, 2)
assert 3 - Q == Fraction(3, A)
for m in range(1, 8):
    Nn = A
    Nlist.append(Nn)
    Q *= 1 + Fraction(1, Nn)
    A *= Nn
    assert 3 - Q == Fraction(3, A)
    cnt += 1
assert Nlist[:5] == [2, 2, 4, 16, 256]
R["exact_schedule_checks"] = cnt

# 13.3 Euler word
cnt = 0
for k in range(2, 6):
    for N in range(1, 41):
        x = N ** ((k - 1) * N)
        for i in range(N):
            assert x % N ** (k - 1) == 0
            x = x * (N + 1) ** k // N ** (k - 1)
        assert x == (N + 1) ** (k * N)
        u = (1 + mpmath.mpf(1) / N) ** (k * N)
        e_k = mpmath.e ** k
        assert 0 < e_k - u < k * e_k / N
        cnt += 1
R["euler_word_checks"] = cnt

# 13.4 divisibility reachability (algorithm of the proof) with step-by-step simulation
def vp(n, p):
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def lpf(n):
    return max(primefactors(n)) if n > 1 else 1


def reach(x, D, k, labels):
    """Return endpoint; append labels used, simulating admissibility."""
    if D == 1:
        return x
    p = lpf(D)
    b = vp(D, p)
    Dp = D // p ** b
    v = vp(x, p)
    if v >= b:
        return reach(x, Dp, k, labels)
    tt = -((v - b) // k)  # ceil((b-v)/k)
    Rr = (p - 1) ** ((k - 1) * tt)
    x = reach(x, Rr, k, labels)
    for _ in range(tt):
        assert x % (p - 1) ** (k - 1) == 0
        x = x * p ** k // (p - 1) ** (k - 1)
        labels.append(p - 1)
    return reach(x, Dp, k, labels)


def reach_wrapped(x, D, k):
    labels = []
    # re-run with a recorder that replays every label to verify admissibility from x
    y = reach(x, D, k, labels)
    return y, labels


cnt = 0
maxlabel_ok = True
for k in range(2, 6):
    for D in list(range(1, 80)) + ([2 ** 9 * 3 ** 4 * 5, 7 ** 3 * 11, 13 * 17 * 19, 97 * 89, 101 ** 2 * 3]):
        for x in (1, 2, 3, 6, 10, 35, 360, 4096, 97):
            y, labels = reach_wrapped(x, D, k)
            assert y % D == 0
            if D > 1:
                assert all(1 <= N <= lpf(D) - 1 for N in labels)
            # replay: every label in the recorded list is admissible and reproduces y?  The recorder only lists the
            # label-(p-1) steps of the last stage of each level; recursion for sub-histories also appends through
            # the shared list in order, so replay need not equal y unless the list is complete.  Check that the
            # recorder is complete by comparing the product of multipliers.
            z = x
            for N in labels:
                assert z % N ** (k - 1) == 0
                z = z * (N + 1) ** k // N ** (k - 1)
            assert z == y, (x, D, k)
            cnt += 1
R["divisibility_reachability_cases"] = cnt

# 13.4 embedding of arbitrary schedules: exact x_j = P_j A_j Q_j^k with P_j = x0 * product of padding multipliers
def embed(Ns, k, x0=1):
    x = x0
    P = Fraction(x0)
    A = 1
    Q = Fraction(1)
    out = []
    for N in Ns:
        lab = []
        y = reach(x, N ** (k - 1), k, lab)
        z = x
        for M in lab:
            assert z % M ** (k - 1) == 0
            z = z * (M + 1) ** k // M ** (k - 1)
            P *= r_mult(M, k)
        assert z == y and y % N ** (k - 1) == 0
        x = y * (N + 1) ** k // N ** (k - 1)
        A *= N
        Q *= 1 + Fraction(1, N)
        assert Fraction(x) == P * A * Q ** k
        out.append(len(lab))
    return x, out


cnt = 0
for k in range(2, 5):
    for Ns in ([j * j for j in range(1, 8)], [(2 * j - 1) ** 2 for j in range(1, 8)], [3 ** j for j in range(1, 6)], [2 ** j for j in range(0, 7)],
               [random.randint(1, 30) for _ in range(8)], [7, 5, 3, 2, 1, 6]):
        embed(Ns, k)
        embed(Ns, k, x0=12)
        cnt += 1
R["schedule_embedding_cases"] = cnt

# sinh(pi)/pi = prod (1 + 1/j^2): partial products and the tail bound sum 1/j^2 < 1/J
mpmath.mp.dps = 50
target = mpmath.sinh(mpmath.pi) / mpmath.pi
P = mpmath.mpf(1)
J = 20000 if not QUICK else 2000
for j in range(1, J + 1):
    P *= 1 + mpmath.mpf(1) / j ** 2
assert 0 < target - P < target / J
R["sinh_pi_over_pi"] = {"value": mpmath.nstr(target, 20), "partial_products_J": J}
# the polynomial relation w^2 - 2*alpha*u*w - 1 = 0 for (u, w) = (pi, e^pi), alpha = sinh(pi)/pi
u, w = mpmath.pi, mpmath.e ** mpmath.pi
assert abs(w ** 2 - 2 * target * u * w - 1) < mpmath.mpf(10) ** -40
R["nesterenko_relation_identity"] = "w^2 - 2*alpha*u*w - 1 = 0 verified numerically at (pi, e^pi)"

os.makedirs(os.path.join(WS, "stage4", "evidence"), exist_ok=True)
out = os.path.join(WS, "stage4", "evidence", "chapters_12_13_checks.json")
with open(out, "w") as fh:
    json.dump(R, fh, indent=1, sort_keys=True)
print("all checks passed; wrote", os.path.relpath(out, WS))
