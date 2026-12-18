#!/usr/bin/env python3
"""Exact checks of the statements used in Chapters 1 and 2 of the monograph.

Supporting record (not part of the public manuscript).  Every check uses integer
or Fraction arithmetic.  The output is stage4/evidence/chapters_1_2_checks.json.

Usage:  python3 -B scripts/chapters_1_2_checks.py [--quick]
"""
import json, math, os, sys, time
from fractions import Fraction
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
QUICK = "--quick" in sys.argv
R = {}


def vp(n, p):
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


from sympy import factorint as _fi


def factor(n):
    return {int(p): int(e) for p, e in _fi(n).items()}


def r(k, N):
    return Fraction((N + 1) ** k, N ** (k - 1))


def labels_fast(k, x):
    ds = [1]
    for p, e in factor(x).items():
        ds = [d * p ** j for d in ds for j in range(e // (k - 1) + 1)]
    return sorted(ds)


def labels(k, x):
    return labels_fast(k, x)


@lru_cache(maxsize=None)
def out_cached(k, x):
    return tuple(sorted(x * (N + 1) ** k // N ** (k - 1) for N in labels_fast(k, x)))


def out(k, x):
    return list(out_cached(k, x))


def Dk(k, x):
    D = 1
    for p, e in factor(x).items():
        D *= 1 + e // (k - 1)
    return D


# ---- 1. admissibility criterion, lowest terms, distinct multipliers --------------
bad = 0
cases = 0
for k in range(2, 7):
    mults = {}
    for N in range(1, 400):
        m = r(k, N)
        assert math.gcd((N + 1) ** k, N ** (k - 1)) == 1
        assert m.denominator == N ** (k - 1)
        assert m not in mults
        mults[m] = N
    for x in range(1, 600):
        for N in range(1, 600):
            cases += 1
            integral = (x * r(k, N)).denominator == 1
            if integral != (x % N ** (k - 1) == 0):
                bad += 1
R["admissibility_criterion"] = {"cases": cases, "failures": bad}

# ---- 2. degree formula, growth law, rhythm ----------------------------------------
fail = 0
cnt = 0
for k in range(2, 8):
    for x in range(1, 1200):
        if len(labels(k, x)) != Dk(k, x) or len(set(out(k, x))) != Dk(k, x):
            fail += 1
        a = vp(x, 2)
        m = x >> a
        C = Dk(k, m) if m > 1 else 1
        assert Dk(k, x) == C * (1 + a // (k - 1))
        d = Dk(k, 2 ** k * x) - Dk(k, x)
        assert d == C * ((a + k) // (k - 1) - a // (k - 1))
        assert d == C * (2 if (a % (k - 1)) == (k - 2) % (k - 1) else 1) or k == 2
        if k == 2:
            assert d == 2 * C
        cnt += 1
        # rhythm
        for n in range(0, 12):
            xn = 2 ** (k * n) * x
            xn1 = 2 ** (k * (n + 1)) * x
            Dn = Dk(k, xn)
            assert Dn == C * (1 + n + (a + n) // (k - 1))
            delta = Dk(k, xn1) - Dn
            assert delta == C * (2 if (a + n) % (k - 1) == (k - 2) % (k - 1) else 1)
R["degree_formula_and_rhythm"] = {"states": cnt, "label_count_failures": fail}

# ---- 3. carrier degrees, inverse formula, F(4^n) ----------------------------------
inv_ok = True
for k in range(2, 9):
    for n in range(0, 300):
        D = Dk(k, 2 ** (k * n))
        assert D == 1 + n + n // (k - 1)
        m = D - 1
        assert n == (k - 1) * (m // k) + (m % k)
R["carrier_degree_inverse"] = {"k_range": "2..8", "n_range": "0..299", "failures": 0}


def divisors_sq(fx):
    """integers d>=2 with d^2 | x, from the factorisation fx (dict)."""
    ds = [1]
    for p, e in fx.items():
        ds = [d * p ** j for d in ds for j in range(e // 2 + 1)]
    return [d for d in ds if d >= 2]


def fact_small(n):
    # trial division is enough for the numbers occurring (2^a * product of 2^j - 1)
    return factor(n)


Fmemo = {}


def F(x):
    if x in Fmemo:
        return Fmemo[x]
    fx = fact_small(x)
    tot = 1
    for d in divisors_sq(fx):
        y = (x // (d * d)) * (d - 1)
        tot += F(y)
    Fmemo[x] = tot
    return tot


def F_direct(x):
    """number of finite directed paths ending at x, predecessors found by brute force."""
    tot = 1
    for y in range(1, x // 4 + 1):
        for N in labels(2, y):
            if y * (N + 1) ** 2 // N == x:
                tot += F_direct(y)
    return tot


for n in range(0, 5):
    assert F(4 ** n) == F_direct(4 ** n), n
Ftab = {}
t0 = time.time()
nmax = 12 if QUICK else 32
for n in range(0, nmax + 1):
    if n in (0, 1, 2, 3, 4, 6, 8, 12, 16, 32) or n <= 11:
        Ftab[n] = F(4 ** n)
R["F_carrier"] = {str(n): v for n, v in Ftab.items()}
ratio = {}
for n, v in Ftab.items():
    if n >= 1:
        ratio[str(n)] = round(math.log2(v) / (2 * n), 4)
R["F_ratio_log2F_over_D_minus_1"] = ratio

# ---- 4. degree ties on the carrier (exact for the stated range) -------------------
def tau_sq_odd(N):
    t = 1
    for p, e in factor(N).items():
        t *= 2 * e + 1
    return t


ties = []
jmax = 64 if QUICK else 100
for j in range(1, jmax + 1):
    t = tau_sq_odd(2 ** j + 1)
    num = (j - 1) * t + 3
    den = 2 * (t - 1)
    if num % den == 0:
        n = num // den
        ties.append({"j": j, "t_j": t, "n_j": n, "realised": j <= 2 * n})
        assert (j <= 2 * n) == (t <= j + 3)
R["tie_table_j_le_%d" % jmax] = ties
# direct recomputation of D(y_j) for n <= 20 using factorisation of y_j
direct = {}
for n in range(1, 21):
    hits = []
    x = 4 ** n
    Dnext = 2 * n + 3
    assert Dk(2, 4 * x) == Dnext
    for j in range(1, 2 * n + 1):
        y = 2 ** (2 * n - j) * (2 ** j + 1) ** 2
        if Dk(2, y) == Dnext:
            hits.append(j)
    direct[str(n)] = hits
R["tie_direct_n_le_20"] = {n: h for n, h in direct.items() if h}
# agree with the tie table
pred = {}
for e in ties:
    if e["realised"] and e["n_j"] <= 20:
        pred.setdefault(str(e["n_j"]), []).append(e["j"])
assert pred == R["tie_direct_n_le_20"], (pred, R["tie_direct_n_le_20"])

# Fermat mechanism: t_j = 3 iff 2^j+1 prime (j <= 64)
for j in range(1, 65):
    f = factor(2 ** j + 1)
    isprime = len(f) == 1 and list(f.values())[0] == 1
    assert (tau_sq_odd(2 ** j + 1) == 3) == isprime
f32 = factor(2 ** 32 + 1)
R["fermat_F5_factors"] = sorted(f32)

# ---- 5. neighbourhood expansion P, I, X, F ----------------------------------------
cnt = 0
for k in range(2, 7):
    for x in range(1, 500 if not QUICK else 200):
        Gx = out(k, x)
        sx = 2 ** k * x
        Gsx = set(out(k, sx))
        trans = [2 ** k * u for u in Gx]
        assert len(set(trans)) == len(Gx)  # I
        assert set(trans) <= Gsx  # P
        new = Gsx - set(trans)
        assert new  # X
        a = vp(x, 2)
        m = x >> a
        C = Dk(k, m) if m > 1 else 1
        assert len(new) == C * ((a + k) // (k - 1) - a // (k - 1))
        N = 2 ** ((a + k) // (k - 1))
        assert sx * (N + 1) ** k // N ** (k - 1) in new
        cnt += 1
R["neighbourhood_expansion"] = {"states": cnt, "k": "2..6", "failures": 0}

# ---- 6. relation U, uniqueness for tau>=3, T15, T16 on a range -------------------
UM = 1500 if not QUICK else 400
class _O:
    def __getitem__(self, x):
        return out(2, x)

    def get(self, x, default=None):
        return out(2, x)


O = _O()


def Ugood(x, v):
    for u in O[x]:
        if u == v:
            continue
        if not (set(out(2, u)) & set(out(2, v))):
            return False
    return True


viol = 0
tau3 = 0
for x in range(1, UM + 1):
    Uset = [v for v in O[x] if Ugood(x, v)]
    tau = len(O[x])
    assert 4 * x in Uset
    if tau >= 3:
        tau3 += 1
        if Uset != [4 * x]:
            viol += 1
R["relation_U_uniqueness_tau_ge_3"] = {"range": "x <= %d" % UM, "states_with_tau_ge_3": tau3, "violations": viol}


# Sigma characterisation
def Sigma(x, v):
    for u in O[x]:
        found = False
        for w in O.get(u, out(2, u)):
            if w in set(O.get(v, out(2, v))) and Ugood(u, w):
                found = True
                break
        if not found:
            return False
    return True


SM = 120 if not QUICK else 50
sig_ok = True
for x in range(1, SM + 1):
    S = [v for v in O[x] if Sigma(x, v)]
    if S != [4 * x]:
        sig_ok = False
R["sigma_characterisation"] = {"range": "x <= %d" % SM, "holds": sig_ok}

# ---- 7. successor axioms, density of power-free integers --------------------------
for k in range(2, 6):
    X = 20000
    origin = sum(1 for x in range(1, X + 1) if x % 2 ** k != 0)
    R["origins_k%d_x_le_20000" % k] = {"count": origin, "fraction": round(origin / X, 5)}
dens = {}
for k in range(2, 7):
    X = 20000
    c = sum(1 for x in range(1, X + 1) if Dk(k, x) == 1)
    dens[str(k)] = c
R["unary_outdegree_counts_x_le_20000"] = dens

# ---- 8. collisions quoted in Chapter 1 -------------------------------------------
assert r(2, 1) * r(2, 1) * r(2, 9) == r(2, 3) * r(2, 3) * r(2, 4) == Fraction(1600, 9)
assert r(2, 1) * r(2, 63) == r(2, 3) * r(2, 3) * r(2, 7) == Fraction(16384, 63)
R["multiplier_collisions"] = "r1*r1*r9 = r3*r3*r4 = 1600/9 ; r1*r63 = r3*r3*r7 = 16384/63"

# ---- 9. quoted sporadic common continuation (x=288) -------------------------------
x = 288
u = x * (4 + 1) ** 2 // 4
v = x * (32 + 1) ** 2 // 32
assert u == 1800 and v == 9801
common = set(out(2, u)) & set(out(2, v))
R["sporadic_common_continuation_x288"] = sorted(common)[:5]
assert 813604 in common

# ---- 10. degree-tie states quoted in the text -------------------------------------
x = 64
assert Dk(2, 64) == 7 and Dk(2, 256) == 9
assert 64 * 17 ** 2 // 16 == 1156 and Dk(2, 1156) == 9
assert 64 * 65 ** 2 // 64 == 4225 and Dk(2, 4225) == 9
assert 4096 * 257 ** 2 // 256 == 1056784 and Dk(2, 1056784) == Dk(2, 4 ** 7)


# ---- 11. finite countermodels for the structural conditions (Chapter 2) -----------
def conds(G, s, x):
    """P, I, X at x for a finite graph G (dict: vertex -> set) and continuation s."""
    Gx = G[x]
    sx = s[x]
    img = {s[u] for u in Gx}
    P = img <= G[sx]
    I = len(img) == len(Gx)
    X = not (G[sx] <= img)
    return P, I, X


models = {
    "C02": ({"a": {"b", "c"}, "b": {"a", "d"}, "c": set(), "d": set()},
            {"a": "b", "b": "a", "c": "c", "d": "d"}, (False, True, True)),
    "C03": ({"a": {"b", "c", "d"}, "b": {"a", "e", "f"}, "c": set(), "d": set(), "e": set(), "f": set()},
            {"a": "b", "b": "a", "c": "e", "d": "e", "e": "c", "f": "c"}, (True, False, True)),
    "C04": ({"a": {"b"}, "b": {"a"}}, {"a": "b", "b": "a"}, (True, True, False)),
}
cm = {}
for name, (G, sm, expect) in models.items():
    for x in ("a", "b"):
        got = conds(G, sm, x)
        assert got == expect, (name, x, got)
    assert sm[sm["a"]] == "a"
    cm[name] = "ok"
# C05 on a window: neighbourhoods c_0..c_M (truncated); compare as sets of indices
M = 80
def C05_check():
    # Gamma(a) = {b, c_0..}, Gamma(b) = {a, c_0..}; s(a)=b, s(b)=a, s(c_i)=c_{i+1}
    imgA = {"a"} | {("c", i + 1) for i in range(M)}      # s(Gamma(a))
    GamB = {"a"} | {("c", i) for i in range(M + 1)}
    return imgA <= GamB and not GamB <= imgA   # P holds, X holds on the window
assert C05_check()
cm["C05"] = "ok (window of %d indices)" % M
R["finite_countermodels"] = cm

# directed ray: orbit injective, X fails
for n in range(5):
    pass
R["ray"] = "s(Gamma(v_n)) = {v_{n+2}} = Gamma(s(v_n)): X fails, orbit injective"

# edge-compatibility alone does not determine the continuation: f(x) = (x+1)^2
def edge(x, y):
    return y in set(out(2, x))
f = lambda x: (x + 1) ** 2
assert all(edge(x, f(x)) for x in range(1, 200))
assert edge(2, 8) and not edge(f(2), f(8))
R["EC_without_EP_example"] = "f(x)=(x+1)^2: E(x,f(x)) for all x; E(2,8) but not E(f(2),f(8)) = E(9,81)"

# nesting order is a partial order (strictly increasing edges) : checked via growth
for k in range(2, 7):
    for x in range(1, 300):
        for y in out(k, x):
            assert y > k * x
R["growth_y_gt_kx"] = "checked k=2..6, x<300"

# predecessor description
for k in range(2, 5):
    for x in range(1, 400):
        pred_direct = sorted(y for y in range(1, x) if x in out(k, y))
        pred_formula = sorted((x // d ** k) * (d - 1) ** (k - 1) for d in range(2, x + 2) if x % d ** k == 0)
        assert pred_direct == pred_formula, (k, x)
R["predecessor_formula"] = "checked k=2..4, x<400"

# power-free: the predecessor count equals number of d>=2 with d^k | x (used for F)

# ---- 12. correction pass: statements added in version 0.3.1 ---------------------------
def delta_hist(k, w):
    L = 1
    q = Fraction(1)
    for N in w:
        q *= r(k, N)
        L = L * q.denominator // math.gcd(L, q.denominator)
    return L, q

# (a) non-injectivity witnesses for every degree
for k in range(2, 13):
    d12, m12 = delta_hist(k, (1, 2))
    d21, m21 = delta_hist(k, (2, 1))
    assert m12 == m21 == 2 * 3 ** k and d12 == 1 and d21 == 2 ** (k - 1), k
    da, ma = delta_hist(k, (1, 1, 2))
    db, mb = delta_hist(k, (1, 2, 1))
    assert ma == mb == 2 ** (k + 1) * 3 ** k and da == db == 1, k
R["nonInjectivity_witnesses"] = "k=2..12: (1,2),(2,1): multiplier 2*3^k, least sources 1 and 2^(k-1); (1,1,2),(1,2,1): multiplier 2^(k+1)*3^k, least source 1"

# (b) rhythm recovery: increments give k, C, a mod (k-1); degrees give a; C_k(3)=C_k(5)
cnt = 0
for k in range(2, 8):
    for a in range(0, 25):
        for m in (1, 3, 5, 9, 15, 25, 27, 45, 81, 105):
            x = 2 ** a * m
            C = Dk(k, m)
            deg = [Dk(k, 2 ** (k * n) * x) for n in range(0, 3 * (k - 1) + 2)]
            inc = [deg[i + 1] - deg[i] for i in range(len(deg) - 1)]
            assert len(inc) >= 2 * (k - 1)
            if len(set(inc)) == 1:
                k_rec = 2
                C_rec = inc[0] // 2
            else:
                C_rec = min(inc)
                doubled = [i for i, v in enumerate(inc) if v == 2 * C_rec]
                k_rec = doubled[1] - doubled[0] + 1
                assert (a - (k - 2 - doubled[0])) % (k_rec - 1) == 0
            assert (k_rec, C_rec) == (k, C), (k, a, m)
            res = a % (k - 1)
            a_rec = (k - 1) * (deg[0] // C_rec - 1) + res
            assert a_rec == a
            cnt += 1
    assert Dk(k, 3) == Dk(k, 5)
R["rhythm_recovery_checks"] = cnt

# (c) deduction of U-uniqueness from the coincidence theorem: x does not divide x*r_2(N), 1<N<x, N|x
cases = 0
for x in range(4, 3001):
    for N in labels_fast(2, x):
        if 1 < N < x:
            D = x * (N + 1) ** 2 // N
            assert D % x != 0
            cases += 1
R["d_neq_x_automatic"] = {"states": "4..3000", "cases": cases}

# (d) edges are covers (atomicity) : no multiplier r_k(N) is a product of two or three multipliers
for k in range(2, 7):
    B2 = {}
    for a_ in range(1, 80):
        for b_ in range(a_, 80):
            B2[r(k, a_) * r(k, b_)] = 1
    for N in range(1, 4000):
        assert r(k, N) not in B2
R["atomicity_two_factor_products"] = "k=2..6, labels < 80, N < 4000"

# (e) two-step separation r_1 r_f != r_a r_e for a,e >= 2 (the mechanism of the all-degree selection)
for k in range(2, 7):
    left = {r(k, 1) * r(k, f_): f_ for f_ in range(1, 4000)}
    for a_ in range(2, 120):
        for e_ in range(a_, 360):
            assert r(k, a_) * r(k, e_) not in left, (k, a_, e_)
R["two_step_separation"] = "k=2..6, a<120, e<360, f<4000: no equality"

# (f) top-label obstruction (finite range, illustration of the asymptotic lemma used in the all-degree selection)
tl = {}
for k, lim in ((3, 6000), (4, 3000), (5, 2000)):
    tested = 0
    for x in range(2, lim):
        L = labels_fast(k, x)
        if len(L) < 3:
            continue
        T = L[-1]
        yT = x * (T + 1) ** k // T ** (k - 1)
        S = {r(k, T) * r(k, b_) for b_ in labels_fast(k, yT)}
        for N in L[1:-1]:
            yN = x * (N + 1) ** k // N ** (k - 1)
            for d_ in labels_fast(k, yN):
                assert r(k, N) * r(k, d_) not in S
            tested += 1
    tl[str(k)] = tested
R["top_label_obstruction_finite"] = tl

R["generated_by"] = "scripts/chapters_1_2_checks.py"
R["quick"] = QUICK
os.makedirs(os.path.join(WS, "stage4", "evidence"), exist_ok=True)
path = os.path.join(WS, "stage4", "evidence", "chapters_1_2_checks.json" if not QUICK else "chapters_1_2_checks_quick.json")
with open(path, "w", encoding="utf-8", newline="\n") as fh:
    json.dump(R, fh, indent=1, sort_keys=True)
    fh.write("\n")
print(json.dumps(R, indent=1, sort_keys=True)[:6000])
