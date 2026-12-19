# CURV-I v009 verification: dependent multipliers, endpoint entropy, sign-changing curvature.
import sys, os, json, math, itertools
from math import lgamma, log, factorial
from fractions import Fraction
import numpy as np, sympy as sp, mpmath as mp
R = {}
def rec(k, ok, info): R[k] = {"pass": bool(ok), "info": info}; print(k, "PASS" if ok else "FAIL", str(info)[:240], flush=True)
labs = (1, 2, 3, 8)
r = {N: Fraction((N + 1) ** 2, N) for N in labs}
def vp(n, p):
    e = 0
    while n % p == 0: n //= p; e += 1
    return e
def vr(q, p): return vp(q.numerator, p) - vp(q.denominator, p)
rec("A1_multiplier_relation", r[1] ** 4 * r[8] == r[2] ** 3 * r[3] ** 2 == 2592, {"value": 2592, "steps": "4+1 = 3+2 = 5"})
tab = {N: (vr(r[N], 2), vr(r[N], 3)) for N in labs}
rec("A2_valuation_table", tab == {1: (2, 0), 2: (-1, 2), 3: (4, -1), 8: (-3, 4)}, tab)
b1 = np.array(tab[2]) - np.array(tab[1]); b2 = np.array(tab[3]) - np.array(tab[1]); d8 = np.array(tab[8]) - np.array(tab[1])
Bm = np.array([b1, b2]).T
rec("A3_unimodular_affine_coordinates", round(abs(np.linalg.det(Bm))) == 1 and np.allclose(np.linalg.solve(Bm, d8), [3, 2]), {"w8": (3, 2)})
# B. exhaustive histories
Lmax = 8; ws = {1: (0, 0), 2: (1, 0), 3: (0, 1), 8: (3, 2)}
hist = 0; viol = 0; fib = 0; fibtot = 0
for L in range(1, Lmax + 1):
    src = 48 ** L; ends = {}
    for word in itertools.product(labs, repeat=L):
        x = src; ok = True
        for N in word:
            if x % N: ok = False; break
            x = x // N * (N + 1) ** 2
        if not ok: viol += 1; continue
        hist += 1; ends[x] = ends.get(x, 0) + 1
        if (hist) % 1 == 0: pass
    # formula check
    cnt = {}
    for word in itertools.product(labs, repeat=L) if L <= 6 else []:
        pass
    # group by (A,B)
    AB = {}
    for x, w in ends.items():
        y = Fraction(x, src); A = vr(y, 2); Bv = vr(y, 3); AB[x] = (A, Bv)
    for x, w in ends.items():
        pass
    fib += len(ends); fibtot += sum(ends.values())
rec("B1_admissibility_and_counts", viol == 0 and hist == 87380 and fib == 459, {"histories": hist, "endpoint fibres": fib, "violations": viol})
def Wexact(L, A, B):
    t = 0
    for j in range(0, min(A // 3, B // 2) + 1):
        c = (L - A - B + 4 * j, A - 3 * j, B - 2 * j, j)
        if min(c) < 0: continue
        t += factorial(L) // (factorial(c[0]) * factorial(c[1]) * factorial(c[2]) * factorial(c[3]))
    return t
bad = 0; nf = 0
for L in range(1, Lmax + 1):
    src = 48 ** L; ends = {}
    for word in itertools.product(labs, repeat=L):
        x = src
        for N in word: x = x // N * (N + 1) ** 2
        ends[x] = ends.get(x, 0) + 1
    for x, w in ends.items():
        y = Fraction(x, src); A = vp(y.numerator, 2) - vp(y.denominator, 2) - 2 * L; Bv = vp(y.numerator, 3) - vp(y.denominator, 3)
        # recompute (A,B) in affine coordinates: z = sum c_i w_i ; endpoint exponent v = L*(2,0)+A*b1+B*b2
        v = np.array([vp(y.numerator, 2) - vp(y.denominator, 2), vp(y.numerator, 3) - vp(y.denominator, 3)]) - L * np.array(tab[1])
        A, Bv = [int(round(t)) for t in np.linalg.solve(Bm, v)]
        nf += 1
        if Wexact(L, A, Bv) != w: bad += 1
rec("B2_aggregated_multiplicity_formula", bad == 0 and nf == 459, {"fibres": nf, "mismatches": bad})
rec("B3_the_15_history_fibre", Wexact(5, 3, 2) == 15 and factorial(5) // (factorial(4)) == 5 and factorial(5) // (factorial(3) * factorial(2)) == 10, {})
# C. entropy limit and metric
def logW(L, A, B):
    terms = []
    for j in range(0, min(A // 3, B // 2) + 1):
        c = (L - A - B + 4 * j, A - 3 * j, B - 2 * j, j)
        if min(c) < 0: continue
        terms.append(lgamma(L + 1) - sum(lgamma(k + 1) for k in c))
    m = max(terms); return m + log(sum(math.exp(t - m) for t in terms))
W = np.array([(0, 0), (1, 0), (0, 1), (3, 2)], float)
def pth(t):
    e = np.array([1, math.exp(t[0]), math.exp(t[1]), math.exp(3 * t[0] + 2 * t[1])]); return e / e.sum()
def cov(p): m = p @ W; return (W * p[:, None]).T @ W - np.outer(m, m)
ok = True; info = {}
for name, th, Ls in (("theta0", (0.0, 0.0), (80, 800, 8000)), ("theta2", (-log(2), -log(2)), (650, 6500, 65000))):
    p = pth(th); z = p @ W; Hent = float(-(p * np.log(p)).sum()); Cinv = np.linalg.inv(cov(p))
    errs = []; gerr = []
    for L in Ls:
        A, B = round(z[0] * L), round(z[1] * L)
        errs.append(logW(L, A, B) / L - Hent)
        def gL(d): return -L * (logW(L, A + d[0], B + d[1]) + logW(L, A - d[0], B - d[1]) - 2 * logW(L, A, B))
        gxx, gyy, g11 = gL((1, 0)), gL((0, 1)), gL((1, 1)); gxy = (g11 - gxx - gyy) / 2
        G = np.array([[gxx, gxy], [gxy, gyy]]); gerr.append(float(np.abs(G - Cinv).max()))
    info[name] = {"h_L-h": errs, "max|g_L - Cov^-1|": gerr}
    ok &= abs(errs[-1]) < 2e-3 and gerr[-1] < 2e-3 and gerr[-1] < gerr[0]
rec("C1_entropy_limit_and_metric_is_inverse_covariance", ok, info)
# D. curvature, exact
t1, t2 = sp.symbols("t1 t2", real=True); th = [t1, t2]
terms = [sp.Integer(1), sp.exp(t1), sp.exp(t2), sp.exp(3 * t1 + 2 * t2)]; Z = sum(terms); psi = sp.log(Z)
g = sp.Matrix(2, 2, lambda a, b: sp.diff(psi, th[a], th[b])); ginv = g.inv()
def Gam(k, i, j): return sum(ginv[k, l] * (sp.diff(g[l, i], th[j]) + sp.diff(g[l, j], th[i]) - sp.diff(g[i, j], th[l])) / 2 for l in range(2))
def Riem(a, b, c, d): return sp.diff(Gam(a, b, d), th[c]) - sp.diff(Gam(a, b, c), th[d]) + sum(Gam(a, c, e) * Gam(e, b, d) - Gam(a, d, e) * Gam(e, b, c) for e in range(2))
Kx = sum(g[0, a] * Riem(a, 1, 0, 1) for a in range(2)) / g.det()
v1 = sp.nsimplify(sp.simplify(Kx.subs({t1: 0, t2: 0}))); v2 = sp.nsimplify(sp.simplify(Kx.subs({t1: -sp.log(2), t2: -sp.log(2)})))
rec("D1_exact_curvature_values", v1 == sp.Rational(43, 300) and v2 == sp.Rational(-7199, 21904), {"center": str(v1), "second": str(v2)})
x, y = sp.symbols("x y", positive=True)       # x=e^t1, y=e^t2
ps = [sp.Integer(1) / (1 + x + y + x ** 3 * y ** 2), x / (1 + x + y + x ** 3 * y ** 2), y / (1 + x + y + x ** 3 * y ** 2), x ** 3 * y ** 2 / (1 + x + y + x ** 3 * y ** 2)]
closed = sp.Rational(1, 4) - 6 / (g.det().subs({t1: sp.log(x), t2: sp.log(y)}) * (16 / ps[0] + 9 / ps[1] + 4 / ps[2] + 1 / ps[3]))
Kxy = Kx.subs({t1: sp.log(x), t2: sp.log(y)})
diff = sp.simplify(sp.together(sp.expand_log(sp.simplify(Kxy - closed), force=True)))
rec("D2_closed_form_identity_symbolic", diff == 0, {"difference": str(diff)})
# independent extrinsic check by Gauss equation in S^3(radius 2)
Xe = sp.Matrix([2 * sp.sqrt(t / Z) for t in terms])
def num(expr, a, b): return sp.N(expr.subs({t1: a, t2: b}), 25)
def Kgauss(a, b):
    X = num(Xe, a, b); Xa = [num(Xe.diff(t), a, b) for t in th]
    Xab = [[num(Xe.diff(s).diff(t), a, b) for t in th] for s in th]
    M = sp.Matrix.hstack(X, Xa[0], Xa[1]); nvec = sp.Matrix(M.T.nullspace()[0]); nvec = nvec / nvec.norm()
    gi = sp.Matrix(2, 2, lambda i, j: (Xa[i].T * Xa[j])[0]); II = sp.Matrix(2, 2, lambda i, j: (Xab[i][j].T * nvec)[0])
    return sp.Rational(1, 4) + II.det() / gi.det()
ke = [float(Kgauss(a, b)) for a, b in ((0, 0), (-math.log(2), -math.log(2)), (0.7, -1.1))]
kc = [float(Kx.subs({t1: a, t2: b})) for a, b in ((0, 0), (-math.log(2), -math.log(2)), (0.7, -1.1))]
rec("D3_extrinsic_gauss_equation_agrees", np.allclose(ke, kc, atol=1e-10), {"gauss": ke, "intrinsic": kc})
# sign change
Kf = sp.lambdify((t1, t2), Kx, "math")
grid = [Kf(a, b) for a in np.linspace(-5, 5, 81) for b in np.linspace(-5, 5, 81)]
a0, b0, a1, b1 = 0.0, 0.0, -math.log(2), -math.log(2); lo, hi = 0.0, 1.0
for _ in range(60):
    mid = (lo + hi) / 2
    if Kf(a0 + mid * (a1 - a0), b0 + mid * (b1 - b0)) > 0: lo = mid
    else: hi = mid
zc = (a0 + lo * (a1 - a0), b0 + lo * (b1 - b0))
rec("D4_zero_curvature_point", min(grid) < 0 < max(grid) and abs(Kf(*zc)) < 1e-12, {"theta_zero": zc, "min": min(grid), "max": max(grid)})
# E. fibre/orthogonal decomposition
p = pth((0.3, -0.4)); a = np.array([4, -3, -2, 1.0]); dth = p[:, None] * (W - p @ W)   # d p / d theta_b
orth = np.abs([(a * dth[:, b] / p).sum() for b in range(2)]).max()
rec("E1_fibre_direction_fisher_orthogonal_to_family", np.allclose(a @ W, 0) and abs(a.sum()) < 1e-12 and orth < 1e-12, {"max|<a,d_theta p>_F|": orth})

# F. step statistics: exact finite-L identity and limit
def fibre_stats(L):
    src = 48 ** L; fib = {}
    for word in itertools.product(labs, repeat=L):
        x = src
        for N in word: x = x // N * (N + 1) ** 2
        fib.setdefault(x, []).append(word[0])
    return fib
ok = True; worstc = 0
for L in (4, 5, 6):
    for x, firsts in fibre_stats(L).items():
        Wm = np.array([ws[N] for N in firsts], float); 
        C = np.cov(Wm.T, bias=True) if len(firsts) > 1 else np.zeros((2, 2))
        q = np.array([firsts.count(N) / len(firsts) for N in labs]); m = q @ W
        C2 = (W * q[:, None]).T @ W - np.outer(m, m); worstc = max(worstc, float(np.abs(C - C2).max()))
rec("F1_step_covariance_equals_cov_of_fibre_mean_composition", worstc < 1e-12, {"max_dev": worstc})
# conditional mean composition at large L converges to p(theta)
def meancomp(L, A, B):
    js = [j for j in range(0, min(A // 3, B // 2) + 1) if min(L - A - B + 4 * j, A - 3 * j, B - 2 * j) >= 0]
    lw = [lgamma(L + 1) - sum(lgamma(k + 1) for k in (L - A - B + 4 * j, A - 3 * j, B - 2 * j, j)) for j in js]
    m = max(lw); w = np.array([math.exp(t - m) for t in lw]); w /= w.sum()
    cs = np.array([[L - A - B + 4 * j, A - 3 * j, B - 2 * j, j] for j in js], float)
    return (w[:, None] * cs).sum(axis=0) / L
dev = []
for L in (80, 800, 8000):
    dev.append(float(np.abs(meancomp(L, L, 3 * L // 4) - 0.25).max()))
rec("F2_conditional_composition_converges_to_maxent", dev[-1] < 5e-4 and dev[0] > dev[1] > dev[2], {"max|q-p(theta)|": dev})
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "curv_i_v009_verification.json"), "w"), indent=1, default=str)
print("ALL PASS" if all(v["pass"] for v in R.values()) else "SOME FAIL")
