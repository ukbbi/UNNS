# CURV-I v008 verification: continuous generative sector from history multiplicities.
import sys, os, json, math, itertools, random
from math import lgamma, log, gcd, comb
from fractions import Fraction
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "helpers4.py")).read())
R = {}
def rec(k, ok, info): R[k] = {"pass": bool(ok), "info": info}; print(k, "PASS" if ok else "FAIL", str(info)[:230], flush=True)
def is_edge(a, b):
    u, v = (a, b) if a < b else (b, a); g = gcd(u, v); N = u // g; q = v // g
    return N >= 1 and (N + 1) ** 2 == q and u % N == 0

# ---- A. exact sector construction ------------------------------------------------
fams = {"1,3,5": (1, 3, 5), "1,3,5,7": (1, 3, 5, 7), "1,3,5,7,11": (1, 3, 5, 7, 11)}
primes = [2, 3, 5, 7, 11]
def val_matrix(labels):
    P = primes[:len(labels)]
    return [[2 * vp(N + 1, p) - vp(N, p) for p in P] for N in labels]
import sympy
dets = {k: int(sympy.Matrix(val_matrix(v)).det()) for k, v in fams.items()}
rec("A1_multiplicative_independence", all(d != 0 for d in dets.values()) and val_matrix((1, 3, 5)) == [[2, 0, 0], [4, -1, 0], [2, 2, -1]], dets)
tot_h = 0; tot_c = 0; viol = 0
for name, labs in fams.items():
    m = len(labs)
    for L in range(1, 7):
        src = 1
        for N in labs: src *= N ** L
        endpoints = {}; mult = {}
        for word in itertools.product(range(m), repeat=L):
            x = src; ok = True; cnt = [0] * m
            for i in word:
                N = labs[i]
                if x % N: ok = False; break
                x = x // N * (N + 1) ** 2; cnt[i] += 1
            if not ok: viol += 1; continue
            tot_h += 1; c = tuple(cnt)
            if c in endpoints and endpoints[c] != x: viol += 1
            endpoints[c] = x; mult[c] = mult.get(c, 0) + 1
        if len(set(endpoints.values())) != len(endpoints): viol += 1       # distinct counts -> distinct endpoints
        for c, w in mult.items():
            mn = math.factorial(L)
            for k in c: mn //= math.factorial(k)
            if mn != w: viol += 1
        tot_c += len(endpoints)
rec("A2_histories_endpoints_multinomial", viol == 0 and tot_h == 26082 and tot_c == 753, {"histories": tot_h, "compositions": tot_c, "violations": viol})
# larger lengths for m=3 via counts (admissibility is prefix-count determined)
ok = True
labs = (1, 3, 5)
for L in range(7, 10):
    src = 15 ** L
    for word in itertools.product(range(3), repeat=L):
        x = src
        for i in word:
            if x % labs[i]: ok = False; break
            x = x // labs[i] * (labs[i] + 1) ** 2
        if not ok: break
    if not ok: break
rec("A3_all_words_admissible_L7to9_m3", ok, {})
# common predecessor: replacing the last label gives endpoints at nesting-graph distance 2
ok = True; n = 0
L = 5; src = 15 ** L
for word in itertools.product(range(3), repeat=L - 1):
    x = src
    for i in word: x = x // labs[i] * (labs[i] + 1) ** 2
    ys = [x // N * (N + 1) ** 2 for N in labs]
    for y in ys:
        ok &= is_edge(x, y); n += 1
rec("A4_shared_predecessor_edges", ok, {"edges_checked": n})

# ---- B. metric from multiplicities ------------------------------------------------
def logW(c): return lgamma(sum(c) + 1) - sum(lgamma(k + 1) for k in c)
def gL(c, i, j):
    L = sum(c); cp = list(c); cm = list(c); cp[i] += 1; cp[j] -= 1; cm[i] -= 1; cm[j] += 1
    return -L * (logW(cp) + logW(cm) - 2 * logW(c))
ok = True; rows = {}
for L in (10, 100, 1000, 10000):
    c = (round(.2 * L), round(.3 * L), round(.5 * L))
    v = gL(c, 0, 1); form = L * (log(1 + 1 / c[0]) + log(1 + 1 / c[1]))
    ok &= abs(v - form) < 1e-6 * max(1, abs(form)) ; rows[L] = round(v, 6)
rec("B1_finite_difference_metric_table", ok and rows[10] == 6.931472 and rows[100] == 8.157999 and abs(rows[10000] - 8.331528) < 1e-5, {**rows, "limit": 1 / .2 + 1 / .3})
# Hessian of entropy
def h(p): return -sum(x * log(x) for x in p)
p = np.array([.2, .3, .5]); eps = 1e-4
def Hess(f, p):
    n = len(p); H = np.zeros((n, n))
    for a in range(n):
        for b in range(n):
            e1 = np.zeros(n); e2 = np.zeros(n); e1[a] = eps; e2[b] = eps
            H[a, b] = (f(p + e1 + e2) - f(p + e1 - e2) - f(p - e1 + e2) + f(p - e1 - e2)) / (4 * eps ** 2)
    return H
H = -Hess(h, p)
rec("B2_negative_hessian_is_diag_1_over_p", np.allclose(H, np.diag(1 / p), atol=1e-3), H.round(3).tolist())

# ---- C. sphere isometry, curvature, area, distance --------------------------------
p1, p2 = sympy.symbols("p1 p2", positive=True); p3 = 1 - p1 - p2
g = sympy.Matrix([[1 / p1 + 1 / p3, 1 / p3], [1 / p3, 1 / p2 + 1 / p3]])
detg = sympy.simplify(g.det())
# Gaussian curvature via Brioschi/Christoffel
xs = [p1, p2]; ginv = g.inv()
def Gam(k, i, j): return sum(ginv[k, l] * (sympy.diff(g[l, i], xs[j]) + sympy.diff(g[l, j], xs[i]) - sympy.diff(g[i, j], xs[l])) / 2 for l in range(2))
def Riem(a, b, c, d):  # R^a_{bcd}
    return sympy.diff(Gam(a, b, d), xs[c]) - sympy.diff(Gam(a, b, c), xs[d]) + sum(Gam(a, c, e) * Gam(e, b, d) - Gam(a, d, e) * Gam(e, b, c) for e in range(2))
R1212 = sum(g[0, a] * Riem(a, 1, 0, 1) for a in range(2))
K = sympy.simplify(R1212 / detg)
rec("C1_gaussian_curvature_quarter", sympy.simplify(K - sympy.Rational(1, 4)) == 0, {"K": str(K), "det": str(detg)})
# area = 2*pi
from scipy import integrate
area = integrate.dblquad(lambda b, a: (a * b * (1 - a - b)) ** -.5, 0, 1, 0, lambda a: 1 - a, epsabs=1e-7)[0]
rec("C2_area_2pi_gauss_bonnet", abs(area - 2 * math.pi) < 1e-4 and abs(area * .25 - math.pi / 2) < 1e-4, {"area": area})
# distance formula vs numerical geodesic length
P = np.array([.2, .3, .5]); Qv = np.array([.6, .1, .3])
X = 2 * np.sqrt(P); Y = 2 * np.sqrt(Qv); th = math.acos(min(1, X @ Y / 4))
ts = np.linspace(0, 1, 20001)
path = np.array([(math.sin((1 - t) * th) * X + math.sin(t * th) * Y) / math.sin(th) for t in ts]) ** 2 / 4
dp = np.diff(path, axis=0); mid = (path[1:] + path[:-1]) / 2
length = float(np.sum(np.sqrt(np.sum(dp ** 2 / mid, axis=1))))
dform = 2 * math.acos(float(np.sum(np.sqrt(P * Qv))))
rec("C3_distance_formula", abs(length - dform) < 1e-6 and np.allclose(path[:, :].sum(axis=1), 1), {"formula": dform, "numerical_length": length})
# higher m: sphere of radius 2 => K=1/4 (sectional); check pullback metric = flat sum dX^2 symbolically for m=4
q = sympy.symbols("q1:4", positive=True); pp = list(q) + [1 - sum(q)]
Xs = [2 * sympy.sqrt(x) for x in pp]
J = sympy.Matrix([[sympy.diff(Xs[a], q[b]) for b in range(3)] for a in range(4)])
G = sympy.simplify(J.T * J); G2 = sympy.Matrix(3, 3, lambda a, b: (1 / pp[3] if a != b else 1 / q[a] + 1 / pp[3]))
rec("C4_m4_pullback_equals_fisher", sympy.simplify(G - G2) == sympy.zeros(3, 3), {})

# ---- D. displacement-statistics route (exact) --------------------------------------
ok = True; worst = 0
for c in [(2, 3, 5), (4, 1, 3), (3, 3, 3), (1, 2, 6)]:
    L = sum(c); words = set(itertools.permutations([i for i, k in enumerate(c) for _ in range(k)]))
    first = np.zeros((len(words), 3)); 
    for a, w in enumerate(words): first[a, w[0]] = 1
    A = np.cov(first.T, bias=True); pv = np.array(c) / L
    worst = max(worst, np.abs(A - (np.diag(pv) - np.outer(pv, pv))).max())
    xi = np.array([0.7, -1.1, 0.4]); v = A @ xi; ok &= abs(np.sum(v)) < 1e-12 and abs((v * v / pv).sum() - xi @ A @ xi) < 1e-12 and abs(sum(v[i] * (np.array([1., -1., 0.])[i]) / pv[i] for i in range(3)) - xi @ np.array([1., -1., 0.])) < 1e-12
rec("D1_covariance_of_step_label_is_inverse_fisher", ok and worst < 1e-12, {"max_dev": worst})

# ---- E. normalized transformation and small displacements ---------------------------
t = 0.37; N = math.exp(t)
rec("E1_cosh_identity_series", abs((N + 1) ** 2 / (4 * N) - math.cosh(t / 2) ** 2) < 1e-14 and abs(math.log(math.cosh(.01 / 2) ** 2) - (.01 ** 2 / 4 - .01 ** 4 / 96)) < 1e-14, {})
mins = min((N + 1) ** 2 / (4 * N) for N in range(2, 10000))
rec("E2_integer_labels_no_small_normalized_step", abs(mins - 9 / 8) < 1e-12, {"min_multiplier_N>=2": mins, "log": log(mins)})
ok = True
for M in (1, 5, 50, 500, 5000):
    exact = Fraction((M + 2) ** 2 * M, (M + 1) ** 3); rM = Fraction((M + 1) ** 2, M); rM1 = Fraction((M + 2) ** 2, M + 1)
    ok &= exact == rM1 / rM and exact == 1 + Fraction(M * M + M - 1, (M + 1) ** 3)
rec("E3_adjacent_label_ratio_tends_to_1", ok and float(Fraction(5000 ** 2 + 5000 - 1, 5001 ** 3)) < 2e-4, {"r_{M+1}/r_M - 1 at M=5000": float(Fraction(5000 ** 2 + 5000 - 1, 5001 ** 3))})

# ---- F. phase-deformed reflection connection ---------------------------------------
def lostset(x, y): return set(d for d in divisors(x) if y % d)            # R(x,y), x->y forward
sq = 0; maxabs = 0; par_ok = True; bad = 0; sup_eq = 0; sup_ne = 0
for x in range(1, 4001):
    for Nn in divisors(x):
        for Mm in divisors(x):
            if Nn >= Mm: continue
            yN = x // Nn * (Nn + 1) ** 2; yM = x // Mm * (Mm + 1) ** 2
            if yN % Mm or yM % Nn: continue
            z = yN // Mm * (Mm + 1) ** 2
            Kd = {}
            for (a, b, s) in ((x, yN, 1), (yN, z, 1), (x, yM, -1), (yM, z, -1)):
                for d in lostset(a, b): Kd[d] = Kd.get(d, 0) + s
            sq += 1; maxabs = max(maxabs, max([abs(v) for v in Kd.values()] + [0]))
            odd = frozenset(d for d, v in Kd.items() if v % 2)
            if odd != hol([x, yN, z, yM, x]): bad += 1
            # compare support of K with directions retained by exactly one route (route discrepancy of v001)
            g1 = gcd(gcd(x, yN), z); g2 = gcd(gcd(x, yM), z)
            sd = set(divisors(g1)) ^ set(divisors(g2))
            if set(d for d, v in Kd.items() if v) == sd: sup_eq += 1
            else: sup_ne += 1
rec("F1_integer_curvature_cochain_parity_matches_holonomy", bad == 0, {"squares": sq, "max|K|": maxabs, "parity_mismatches": bad})
theta = 1e-6
ok = True
for (d, k) in [(2, 1), (3, -1), (6, 2)]:
    H = np.exp(-1j * theta * k)
    ok &= abs((H - 1) / theta - (-1j * k)) < 1e-5
ok &= abs(np.exp(-1j * math.pi * 1) - (-1)) < 1e-12
rec("F2_theta_scaling_limit", ok, {})

# ---- G. resource-constrained counting: same exponent --------------------------------
def constrained_ratio(L, s3, frac):
    # source 5^L * 3^s3 (label1 free). state tracked by prefix counts (a,b,c): v3 = s3 - b + 2c, v5 = L - c
    import functools
    c_end = tuple(round(f * L) for f in frac); c_end = (L - c_end[1] - c_end[2], c_end[1], c_end[2])
    W = {}
    W[(0, 0, 0)] = 1
    for step in range(L):
        new = {}
        for (a, b, c), w in W.items():
            if a + b + c != step: continue
            for i in range(3):
                if i == 0: nxt = (a + 1, b, c)
                elif i == 1:
                    if s3 - b + 2 * c < 1: continue
                    nxt = (a, b + 1, c)
                else:
                    if L - c < 1: continue
                    nxt = (a, b, c + 1)
                if nxt[0] > c_end[0] or nxt[1] > c_end[1] or nxt[2] > c_end[2]: continue
                new[nxt] = new.get(nxt, 0) + w
        W = new
    wL = W.get(c_end, 0)
    mn = math.factorial(L) // (math.factorial(c_end[0]) * math.factorial(c_end[1]) * math.factorial(c_end[2]))
    return wL / mn
rat = [constrained_ratio(L, 0, (0, .2, .5)) for L in (20, 40, 80, 120)]
rec("G1_prefix_resource_constraint_keeps_exponent", all(.3 < r < 1 for r in rat) and abs(rat[-1] - rat[-2]) < .03, {"W/multinomial": [round(r, 4) for r in rat]})
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "curv_i_v008_verification.json"), "w"), indent=1, default=str)
print("ALL PASS" if all(v["pass"] for v in R.values()) else "SOME FAIL")
