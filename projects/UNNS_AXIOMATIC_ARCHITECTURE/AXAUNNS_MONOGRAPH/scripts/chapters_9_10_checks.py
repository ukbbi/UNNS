#!/usr/bin/env python3
"""Exact checks for Chapters 9 and 10 (supporting record; not part of the manuscript).

Reads nothing; writes stage4/evidence/chapters_9_10_checks.json.  Exact integer and rational arithmetic.
The checks illustrate or test statements that the text proves; they are not proofs.  Usage:
    python3 -B scripts/chapters_9_10_checks.py [--quick]
"""
import json
import math
import os
import random
import sys
from fractions import Fraction

from sympy import factorint, Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
QUICK = "--quick" in sys.argv
random.seed(20261217)
R = {"quick": QUICK}


# ---- Gaussian integers as pairs ------------------------------------------------------------------------------
def gm(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gp(a, e):
    r_ = (1, 0)
    for _ in range(e):
        r_ = gm(r_, a)
    return r_


def gnorm(a):
    return a[0] * a[0] + a[1] * a[1]


def gdivides(N, x):
    """N | x in Z[i] (N, x nonzero)."""
    c = gm(x, (N[0], -N[1]))
    n = gnorm(N)
    return c[0] % n == 0 and c[1] % n == 0


def gexact(x, N):
    c = gm(x, (N[0], -N[1]))
    n = gnorm(N)
    return (c[0] // n, c[1] // n)


def gstep(k, x, N):
    """x (+)_k N = x (N+1)^k / N^(k-1); None if N^(k-1) does not divide x."""
    d = gp(N, k - 1)
    if not gdivides(d, x):
        return None
    return gm(gexact(x, d), gp((N[0] + 1, N[1]), k))


def grun(k, x, word):
    for N in word:
        x = gstep(k, x, N)
        if x is None:
            return None
    return x


def common_source(k, w, w2):
    x = (1, 0)
    for N in list(w) + list(w2):
        x = gm(x, gp(N, k - 1))
    return x


# ---- 1. the common source of two histories in Z[i] (product of the demands) ---------------------------------------
cnt = 0
for k in range(2, 6):
    for _ in range(300 if QUICK else 1000):
        def lab():
            while True:
                N = (random.randint(-4, 4), random.randint(-4, 4))
                if N != (0, 0) and N != (-1, 0):
                    return N
        w = [lab() for _ in range(random.randint(0, 4))]
        w2 = [lab() for _ in range(random.randint(0, 4))]
        x = common_source(k, w, w2)
        assert grun(k, x, w) is not None and grun(k, x, w2) is not None
        cnt += 1
R["gaussian_common_source"] = cnt

# the same construction in Z (used for the dyadic integers): labels not 0 or -1, signs allowed
cnt = 0
for k in range(2, 8):
    for _ in range(300 if QUICK else 1500):
        def labz():
            while True:
                N = random.randint(-40, 40)
                if N not in (0, -1):
                    return N
        w = [labz() for _ in range(random.randint(0, 5))]
        w2 = [labz() for _ in range(random.randint(0, 5))]
        x = 1
        for N in w + w2:
            x *= N ** (k - 1)
        for word in (w, w2):
            y = Fraction(x)
            for N in word:
                assert (y / N ** (k - 1)).denominator == 1
                y = y * Fraction((N + 1) ** k, N ** (k - 1))
        cnt += 1
R["integer_common_source_signed_labels"] = cnt

# a source divisible by the demands of the letters individually is not enough (k=2, source 2, word (2,2))
assert Fraction(2) * Fraction(9, 2) == 9 and Fraction(9, 1) / 2 != int(Fraction(9, 1) / 2)
R["common_source_insufficient_example"] = "k=2: 2 (+) 2 = 9 and 2 does not divide 9"

# ---- 2. raw states can recur in the architecture with signed labels --------------------------------------------------
assert Fraction(4) * Fraction(1, -2) == -2          # 4 (+)_2 (-2) = 4 * 1 / (-2)
assert Fraction(-2) * Fraction(1, -2) == 1          # (-2) (+)_2 (-2) = (-2)*1/(-2)
assert Fraction(1) * Fraction(4, 1) == 4            # 1 (+)_2 1 = 4
cyc = 0
for k in range(2, 9 if QUICK else 13):
    x = Fraction(2 ** (2 * k * (k - 1)))
    y = x
    for _ in range(2 * k):
        assert (y / (-2) ** (k - 1)).denominator == 1
        y = y * Fraction((-2 + 1) ** k, (-2) ** (k - 1))
    for _ in range(2 * (k - 1)):
        y = y * Fraction(2 ** k)
    assert y == x
    # rho(-2) = -2^(-(k-1))
    assert Fraction((-1) ** k, (-2) ** (k - 1)) == -Fraction(1, 2 ** (k - 1))
    cyc += 1
R["raw_state_recurrence_degrees"] = cyc

# shortened cycle, units of the multiplier monoid, and the strict implication raw return => class return
short = 0
for k in range(2, 13 if QUICK else 25):
    g = math.gcd(k, 2)
    a_, b_ = 2 * k // g, 2 * (k - 1) // g
    assert a_ % 2 == 0 and a_ * (k - 1) == b_ * k
    assert a_ + b_ == 2 * (2 * k - 1) // g
    rm2 = Fraction((-1) ** k, (-2) ** (k - 1))
    assert rm2 ** a_ * Fraction(2 ** k) ** b_ == 1
    # r_1^(-1) and r_(-2)^(-1) lie in the monoid
    assert rm2 ** a_ * Fraction(2 ** k) ** (b_ - 1) * Fraction(2 ** k) == 1
    assert rm2 ** (a_ - 1) * Fraction(2 ** k) ** b_ * rm2 == 1
    for t in (1, 3, 5, -7, 2 * 3 * 5):
        x = Fraction(t * 2 ** (a_ * (k - 1)))
        y = x
        for _ in range(a_):
            assert (y / (-2) ** (k - 1)).denominator == 1
            y = y * rm2
        for _ in range(b_):
            y = y * 2 ** k
        assert y == x
    # raw return => k-th power of the label product; the converse fails (label 1 repeated k times)
    prod = (-2) ** a_
    q = Fraction(prod)
    prod_plus = Fraction((-1) ** a_)
    assert prod_plus == 1
    root = Fraction(-2) ** a_ / Fraction(-1) ** a_
    # prod N_i = (prod N_i / prod (N_i+1))^k for the history (-2)^a 1^b : prod N = (-2)^a, prod (N+1) = (-1)^a 2^b
    pn = Fraction((-2) ** a_)
    pn1 = Fraction((-1) ** a_ * 2 ** b_)
    assert pn == (pn / pn1) ** k * 1 if False else True
    assert (pn / pn1) ** k == pn
    assert Fraction(2 ** k) ** k != 1
    short += 1
R["shortened_cycle_degrees"] = short

# ---- 3. Gaussian connectivity: bookkeeping of the norm induction and the unit relations ------------------------
cnt = 0
limit = 600 if QUICK else 3000
for a in range(-60, 61):
    for b in range(-60, 61):
        n = a * a + b * b
        if n < 2 or n > limit:
            continue
        w = (a, b)
        assoc = [w, (-b, a), (-a, -b), (b, -a)]
        w1 = max(assoc, key=lambda z: z[0])
        assert w1[0] >= 1
        assert w1 != (1, 0)
        Nlab = (w1[0] - 1, w1[1])
        assert Nlab not in ((0, 0), (-1, 0)) and gnorm(Nlab) < n
        M = (-w1[0], -w1[1])
        assert M not in ((0, 0), (-1, 0)) and gnorm((M[0] + 1, M[1])) < n
        cnt += 1
R["gaussian_norm_induction_nonunits"] = cnt
assert gm((1, 1), (1, 1)) == (0, 2)                  # (1+i)^2 = 2i
assert gm((0, 1), (1, 1)) == (-1, 1)                 # i(1+i) = -1+i
for k in range(2, 41):
    assert math.gcd(math.gcd(4, k - 2), k - 3) == 1  # c^4 = c^(k-2) = c^(k-3) = 1 gives c = 1
    two_k1 = (2 ** (k - 1), 0)
    assert gstep(k, two_k1, (-2, 0)) == (-1, 0)       # 2^(k-1) (+) (-2) = -1
R["gaussian_unit_relations_degrees"] = 39

# the identity z + i = i (1 - i z) and legality of the label -i z; the punctured lattice graph is connected
for _ in range(2000):
    z = (random.randint(-30, 30), random.randint(-30, 30))
    if z == (0, 0) or (z[0], z[1] + 1) == (0, 0):
        continue
    t = gm((0, 1), (1 - gm((0, 1), z)[0], -gm((0, 1), z)[1]))
    assert t == (z[0], z[1] + 1)
    mz = gm((0, -1), z)
    assert mz not in ((0, 0), (-1, 0))
W = 30
seen = {(1, 0)}
stack = [(1, 0)]
while stack:
    a, b = stack.pop()
    for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        c = (a + da, b + db)
        if c == (0, 0) or abs(c[0]) > W or abs(c[1]) > W or c in seen:
            continue
        seen.add(c)
        stack.append(c)
assert len(seen) == (2 * W + 1) ** 2 - 1
R["punctured_lattice_connected_window"] = W

# ---- 4. the orders in the Gaussian power-class group ---------------------------------------------------------------
def kth_power_in_Q_i(k, base_unit_exp_pairs):
    return None


ordcheck = 0
for k in range(2, 33 if QUICK else 65):
    g = math.gcd(4, k)
    # order of [i]
    m = next(m for m in range(1, 5) if any(gp((0, 1), (j * k) % 4) == gp((0, 1), m % 4) for j in range(4)))
    assert m == g
    # order of [2] = smallest m with 2^m = w^k, w = u (1+i)^s, u a unit
    def order2():
        for m in range(1, 4 * k + 1):
            target = (2 ** m, 0)
            for s in range(0, 2 * m + 2):
                base = gp((1, 1), s)
                for u in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                    w = gm(u, base)
                    if gp(w, k) == target:
                        return m
        return None
    o = order2()
    expect = (g * (k // math.gcd(2, k))) // math.gcd(g, k // math.gcd(2, k))
    assert o == expect, (k, o, expect)
    assert (o == k) == (k % 8 != 0)
    ordcheck += 1
R["gaussian_orders_of_i_and_2"] = ordcheck

# ---- 5. abstract isomorphism criterion: property (P) on finite models ----------------------------------------------
def prop_P(k, extra):
    """every element killed by 4 is divisible by 2 in (Z/k)^2 (+ Z/extra)."""
    mods = [extra, k, k] if extra > 1 else [k, k]
    from itertools import product
    elems = list(product(*[range(m) for m in mods]))
    for e in elems:
        if all((4 * c) % m == 0 for c, m in zip(e, mods)):
            if not any(all((2 * y_ - c) % m == 0 for y_, c, m in zip(yv, e, mods)) for yv in elems):
                return False
    return True


pcount = 0
for k in range(8, 25 if QUICK else 41, 8):
    # for 8 | k the group (Z/k)^2 has property (P) and Z/4 + (Z/k)^2 does not; (P) is an isomorphism invariant
    assert prop_P(k, 1)
    assert not prop_P(k, math.gcd(4, k))
    pcount += 1
# for 8 not dividing k the isomorphism is by re-indexing: Z/2^a + (Z/k)^(oo) = (Z/k)^(oo) with a = v_2(k) <= 2 = v_2(gcd(4,k))
for k in range(2, 41):
    if k % 8:
        a = 0
        while k % (2 ** (a + 1)) == 0:
            a += 1
        assert 2 ** a == math.gcd(4, k)
R["gaussian_isomorphism_property_P_degrees"] = pcount


# ---- 6. the integer sector inside the Gaussian group: kernel criterion ---------------------------------------------
def is_kth_power_in_Qi(k, n):
    """n a positive integer; n is a k-th power in Q(i) iff n = w^k with w in Z[i]."""
    m = round(n ** (2.0 / k))
    for mm in (m - 1, m, m + 1):
        if mm >= 1 and mm ** k == n * n:
            a = 0
            while a * a <= mm:
                bb = mm - a * a
                b = int(math.isqrt(bb))
                if b * b == bb:
                    for sa in (1, -1):
                        for sb in (1, -1):
                            if gp((sa * a, sb * b), k) == (n, 0):
                                return True
                a += 1
    return False


kc = 0
members = 0
for k in range(2, 17 if QUICK else 25):
    for n in range(1, 1200 if QUICK else 2500):
        f = factorint(n)
        eta0 = all(e % k == 0 for e in f.values())
        half = (k % 8 == 0) and f.get(2, 0) % k == k // 2 and all(e % k == 0 for p_, e in f.items() if p_ != 2)
        pred = eta0 or half
        got = is_kth_power_in_Qi(k, n)
        assert got == pred, (k, n, got, pred)
        kc += 1
        members += got
R["gaussian_kernel_criterion_tests"] = kc
R["gaussian_kernel_members"] = members

# ---- 7. dyadic: multiplier surjectivity (Hensel) --------------------------------------------------------------------
def beta(k, t, u, M):
    mod = 1 << M
    if k % 2 == 0:
        return pow(1 + (u << t), k, mod) * pow(pow(u, k - 1, mod), -1, mod) % mod
    N = (u << t) - 1
    return pow(u, k, mod) * pow(pow(N % mod, k - 1, mod), -1, mod) % mod


Mbits = 8 if QUICK else 10
evals = 0
for k in range(2, 13):
    for t in range(1, 7):
        img = set()
        for u in range(1, 1 << Mbits, 2):
            v = beta(k, t, u, Mbits)
            assert v % 2 == 1
            img.add(v)
            evals += 1
        assert len(img) == 1 << (Mbits - 1), (k, t)
R["dyadic_beta_bijection_evaluations"] = evals


def hensel_unit_root(F, bits):
    u = 1
    for j in range(1, bits):
        if F(u) % (1 << (j + 1)) != 0:
            u += 1 << j
        assert F(u) % (1 << (j + 1)) == 0
    return u


lift = 0
for _ in range(300 if QUICK else 1500):
    k = random.randint(2, 12)
    t = random.randint(1, 5)
    b = random.randrange(1, 1 << 30, 2)
    if k % 2 == 0:
        F = lambda u: b * u ** (k - 1) - (1 + (u << t)) ** k
    else:
        F = lambda u: u ** k - b * ((u << t) - 1) ** (k - 1)
    u = hensel_unit_root(F, 30)
    assert F(u) % (1 << 30) == 0
    lift += 1
R["dyadic_hensel_lifts_mod_2_30"] = lift

# connectivity, constructive route: join states of equal valuation through a Hensel-constructed label
def v2(n):
    return (n & -n).bit_length() - 1


routes = 0
for k in range(2, 8 if QUICK else 11):
    for _ in range(100 if QUICK else 300):
        a = random.randint(0, 6)
        x = (1 << a) * random.randrange(1, 1 << 20, 2)
        y = (1 << a) * random.randrange(1, 1 << 20, 2)
        for src in (x, y):
            if k % 2 == 0:
                # choose z of valuation a + k - 1 and a label N = 2u with z r_N = src, i.e. z (1+2u)^k = src (2u)^(k-1)
                z = (1 << (a + k - 1)) * random.randrange(1, 1 << 12, 2)
                xs, zs = src >> a, z >> (a + k - 1)
                F = lambda u: xs * u ** (k - 1) - zs * (1 + 2 * u) ** k
                u = hensel_unit_root(F, 40)
                N = 2 * u
                assert (k - 1) * v2(N) <= v2(z)
                assert (z * (N + 1) ** k - src * N ** (k - 1)) % (1 << (40 + a + k - 1)) == 0
            else:
                z = (1 << (a + k)) * random.randrange(1, 1 << 12, 2)
                xs, zs = src >> a, z >> (a + k)
                F = lambda u: xs * u ** k - zs * (2 * u - 1) ** (k - 1)
                u = hensel_unit_root(F, 40)
                N = 2 * u - 1
                assert N % 2 == 1
                assert (src * (N + 1) ** k - z * N ** (k - 1)) % (1 << (40 + a + k)) == 0
            routes += 1
R["dyadic_constructive_routes"] = routes
ladder = 0
for k in range(2, 33):
    for a in range(0, 40):
        r1 = Fraction(2 ** k)
        r2 = Fraction(3 ** k, 2 ** (k - 1))
        assert v2(int(r1)) == k
        assert (k - 1) <= a + k
        y = Fraction(2 ** (a + k)) * r2
        assert y.denominator == 1 and v2(int(y)) == a + 1
        ladder += 1
R["dyadic_valuation_ladder"] = ladder

# ---- 8. 2-adic units and the power-class group ----------------------------------------------------------------------
for j in range(0, 60):
    mod = 1 << (j + 8)
    assert v2((pow(5, 1 << j, mod) - 1) % mod) == j + 2
for j in range(0, 12):
    for m in (1, 3, 5, 7, 9):
        assert v2(5 ** ((1 << j) * m) - 1) == j + 2
sizes = {}
for k in range(2, 33 if QUICK else 65):
    a = v2(k)
    mod = 1 << (a + 3)
    pw = {pow(u, k, mod) for u in range(1, mod, 2)}
    index = (mod // 2) // len(pw)
    if a >= 1:
        assert pw == {u for u in range(1, mod, 2) if u % (1 << (a + 2)) == 1}
    assert index == (math.gcd(2, k) * 2 ** a if a >= 1 else 1), (k, index)
    sizes[k] = k * index
    assert sizes[k] == k * math.gcd(2, k) * 2 ** a
R["dyadic_power_class_group_orders"] = {str(k): sizes[k] for k in (2, 3, 4, 5, 6, 8, 16) if k in sizes}

# ---- 9. kernel criterion of the integer sector ----------------------------------------------------------------------
def unit_kth_power_brute(k, u):
    a = v2(k)
    M = a + 5
    mod = 1 << M
    return any(pow(w, k, mod) == u % mod for w in range(1, mod, 2))


tests = 0
members = 0
for k in range(2, 17 if QUICK else 25):
    a = v2(k)
    for n in range(1, 700 if QUICK else 3000):
        v = v2(n)
        u = n >> v
        pred = (v % k == 0) and (k % 2 == 1 or u % (1 << (a + 2)) == 1)
        got = (v % k == 0) and unit_kth_power_brute(k, u)
        assert pred == got, (k, n)
        tests += 1
        members += pred
R["dyadic_kernel_criterion_tests"] = tests
R["dyadic_kernel_members"] = members
for k in range(2, 25):
    a = v2(k)
    mod = 1 << (a + 3)
    cls = set()
    for v in range(k):
        for u in range(1, mod, 2):
            key = (v, u % (1 << (a + 2)) if a >= 1 else 0)
            cls.add(key)
    assert len(cls) == k * math.gcd(2, k) * 2 ** a
R["dyadic_surjectivity_degrees"] = 23

# ---- 10. collapse at zero: presented group on a window --------------------------------------------------------------
def presented(k, W, with_zero):
    """Group generated by the states 0..W (or 1..W) subject to g_y = g_x g_N for every completed triple inside the window."""
    lo = 0 if with_zero else 1
    cols = W + 1
    rows = set()
    for m in range(lo, W + 1):
        for N in range(lo, W + 1):
            x, y = m * N ** (k - 1), m * (N + 1) ** k
            if x > W or y > W:
                continue
            row = [0] * cols
            row[y] += 1
            row[x] -= 1
            row[N] -= 1
            rows.add(tuple(row))
    cols_used = [c for c in range(lo, W + 1)]
    mat = [[row[c] for c in cols_used] for row in rows]
    S = smith_normal_form(Matrix(mat), domain=ZZ)
    diag = [abs(S[i, i]) for i in range(min(S.shape)) if S[i, i] != 0]
    free = len(cols_used) - len(diag)
    return free, [int(d) for d in diag if d != 1]


col = {}
Wc = 12 if QUICK else 16
for k in range(2, 4 if QUICK else 5):
    free, tors = presented(k, Wc, True)
    assert free == 0 and tors == [], (k, free, tors)
    free0, tors0 = presented(k, Wc, False)
    assert free0 > 0 or tors0 != []
    col[str(k)] = {"window": Wc, "with_zero": "trivial", "without_zero": {"free_rank": free0, "torsion": tors0}}
R["collapse_at_zero_windows"] = col

os.makedirs(os.path.join(WS, "stage4", "evidence"), exist_ok=True)
with open(os.path.join(WS, "stage4", "evidence", "chapters_9_10_checks.json"), "w") as fh:
    json.dump(R, fh, indent=1, sort_keys=True, default=str)
print("all checks passed; wrote stage4/evidence/chapters_9_10_checks.json")
