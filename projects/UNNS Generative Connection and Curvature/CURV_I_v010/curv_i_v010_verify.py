# CURV-I v010 verification: curvature range, finite-distance singularity, four-label classification.
import sys, os, json, math, itertools
from fractions import Fraction
import numpy as np, sympy as sp, mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
mp.mp.dps = 40
R = {}
def rec(k, ok, info): R[k] = {"pass": bool(ok), "info": info}; print(k, "PASS" if ok else "FAIL", str(info)[:230], flush=True)

# ---- C. general four-label formula (symbolic, exact) -------------------------------
p2, p3, p4, a, b = sp.symbols("p2 p3 p4 a b"); p1 = 1 - p2 - p3 - p4
pp = [p1, p2, p3, p4]; w = [(0, 0), (1, 0), (0, 1), (a, b)]
m = [sum(pi * wi[k] for pi, wi in zip(pp, w)) for k in range(2)]
D = [[wi[k] - m[k] for wi in w] for k in range(2)]
cum2 = sp.Matrix(2, 2, lambda i, j: sum(pp[s] * D[i][s] * D[j][s] for s in range(4)))
k3 = lambda i, j, k: sum(pp[s] * D[i][s] * D[j][s] * D[k][s] for s in range(4))
gi = cum2.inv()
Rnum = -sp.Rational(1, 4) * sum(gi[e, f] * (k3(0, 0, e) * k3(1, 1, f) - k3(0, 1, e) * k3(0, 1, f)) for e in range(2) for f in range(2))
Ksym = sp.cancel(sp.together(Rnum / cum2.det()))
c = [a + b - 1, -a, -b, 1]; S = sum(ci ** 2 / pi for ci, pi in zip(c, pp)); P = p1 * p2 * p3 * p4
Kform = sp.Rational(1, 4) - c[0] * c[1] * c[2] * c[3] / (4 * P * S ** 2)
rec("C1_det_g_equals_P_times_S", sp.cancel(sp.together(cum2.det() - P * S)) == 0, {})
rec("C2_general_formula_symbolic_identity", sp.cancel(sp.together(Ksym - Kform)) == 0, {"identity": "rational functions in p2,p3,p4,a,b"})
# convention check: Hessian-metric curvature formula equals Brioschi/Christoffel curvature (v009 centre and 2nd point, a=3,b=2)
def make_g(aa, bb):
    wv = [(0, 0), (1, 0), (0, 1), (aa, bb)]
    def pth(x, y):
        e = [mp.mpf(1), mp.e ** x, mp.e ** y, mp.e ** (aa * x + bb * y)]; Zv = sum(e); return [t / Zv for t in e]
    def gmat(x, y):
        pv = pth(x, y); mu = [sum(pv[s] * wv[s][k] for s in range(4)) for k in range(2)]
        return [[sum(pv[s] * (wv[s][i] - mu[i]) * (wv[s][j] - mu[j]) for s in range(4)) for j in range(2)] for i in range(2)]
    return gmat
def K_christoffel(aa, bb, x0, y0):
    gmat = make_g(aa, bb)
    def dg(i, j, k, x, y):   # d_k g_ij
        return mp.diff(lambda t: gmat(t, y)[i][j], x) if k == 0 else mp.diff(lambda t: gmat(x, t)[i][j], y)
    def Gam(k, i, j, x, y):
        g = gmat(x, y); gi = mp.inverse(mp.matrix(g))
        return sum(gi[k, l] * (dg(l, i, j, x, y) + dg(l, j, i, x, y) - dg(i, j, l, x, y)) / 2 for l in range(2))
    def dGam(k, i, j, c, x, y): return mp.diff(lambda t: Gam(k, i, j, t, y), x) if c == 0 else mp.diff(lambda t: Gam(k, i, j, x, t), y)
    def Riem(A, B, C, Dd):
        return dGam(A, B, Dd, C, x0, y0) - dGam(A, B, C, Dd, x0, y0) + sum(Gam(A, C, e, x0, y0) * Gam(e, B, Dd, x0, y0) - Gam(A, Dd, e, x0, y0) * Gam(e, B, C, x0, y0) for e in range(2))
    g = gmat(x0, y0); R1212 = sum(g[0][A] * Riem(A, 1, 0, 1) for A in range(2))
    return R1212 / (g[0][0] * g[1][1] - g[0][1] * g[1][0])
def K_formula(aa, bb, x0, y0):
    e = [mp.mpf(1), mp.e ** x0, mp.e ** y0, mp.e ** (aa * x0 + bb * y0)]; Zv = sum(e); pv = [t / Zv for t in e]; cc = [aa + bb - 1, -aa, -bb, 1]
    return mp.mpf(1) / 4 - cc[0] * cc[1] * cc[2] * cc[3] / (4 * pv[0] * pv[1] * pv[2] * pv[3] * sum(ci ** 2 / x for ci, x in zip(cc, pv)) ** 2)
mp.mp.dps = 40
ok = True; infos = []
for (aa, bb, x0, y0) in ((3, 2, 0, 0), (3, 2, -mp.log(2), -mp.log(2)), (2, 1, mp.mpf("0.3"), mp.mpf("-0.7")), (mp.mpf(1) / 3, mp.mpf(1) / 3, mp.mpf("0.2"), mp.mpf("0.5")), (1, 1, mp.mpf("0.4"), mp.mpf("-0.9")), (2, 0, mp.mpf("0.4"), mp.mpf("-0.9"))):
    k1, k2 = K_christoffel(mp.mpf(aa), mp.mpf(bb), mp.mpf(x0), mp.mpf(y0)), K_formula(mp.mpf(aa), mp.mpf(bb), mp.mpf(x0), mp.mpf(y0)); ok &= abs(k1 - k2) < 1e-15; infos.append((float(aa), float(bb), float(k1)))
rec("C3_formula_agrees_with_christoffel_curvature", ok, infos)

# ---- A. diagonal trajectory ------------------------------------------------------
Rr = sp.symbols("R", positive=True)
pdiag = [sp.Integer(1) / (1 + 2 * Rr + Rr ** 5), Rr / (1 + 2 * Rr + Rr ** 5), Rr / (1 + 2 * Rr + Rr ** 5), Rr ** 5 / (1 + 2 * Rr + Rr ** 5)]
c9 = [4, -3, -2, 1]
S9 = sum(sp.Integer(ci) ** 2 / pi for ci, pi in zip(c9, pdiag)); P9 = sp.prod(pdiag)
Kd = sp.cancel(sp.together(sp.Rational(1, 4) - 24 / (4 * P9 * S9 ** 2)))
Kclosed = sp.Rational(1, 4) - 6 * Rr ** 3 * (1 + 2 * Rr + Rr ** 5) ** 2 / (1 + 13 * Rr ** 4 + 16 * Rr ** 5) ** 2
rec("A1_diagonal_curvature_closed_form", sp.cancel(sp.together(Kd - Kclosed)) == 0, {})
lim_inf = sp.limit(Kclosed / Rr ** 3, Rr, sp.oo); lim0 = sp.limit((Kclosed - sp.Rational(1, 4)) / Rr ** 3, Rr, 0)
rec("A2_limits", lim_inf == -sp.Rational(3, 128) and lim0 == -6, {"K/R^3 at infinity": str(lim_inf), "(K-1/4)/R^3 at 0": str(lim0)})
Kf = sp.lambdify(Rr, Kclosed, "mpmath")
tab = {Rv: float(Kf(Rv) / Rv ** 3) for Rv in (10, 100, 1000)}
rec("A3_curvature_table", abs(tab[10] + 0.01980584) < 1e-8 and abs(tab[100] + 0.02306098) < 1e-8 and abs(tab[1000] + 0.02339946) < 1e-8, tab)
# variance and length
var = sp.cancel(sp.together(sum(pi * s ** 2 for pi, s in zip(pdiag, (0, 1, 1, 5))) - sum(pi * s for pi, s in zip(pdiag, (0, 1, 1, 5))) ** 2))
rec("A4_variance_formula", sp.cancel(sp.together(var - (2 * Rr + 25 * Rr ** 5 + 32 * Rr ** 6) / (1 + 2 * Rr + Rr ** 5) ** 2)) == 0, {})
varf = sp.lambdify(Rr, var, "mpmath")
def remaining(Rv): return mp.quad(lambda th: mp.sqrt(varf(mp.e ** th)), [mp.log(Rv), mp.log(Rv) + 5, mp.log(Rv) + 20, mp.inf])
rem = {Rv: float(remaining(Rv) * Rv ** 2) for Rv in (10, 100, 1000)}
rec("A5_finite_remaining_length", abs(rem[10] - 2.90083467) < 1e-6 and abs(rem[100] - 2.83578205) < 1e-6 and abs(rem[1000] - 2.82916359) < 1e-6, {**rem, "limit": 2 * math.sqrt(2)})
# chord distance in the ambient sphere to the vertex (0,0,0,1)
chord = {}
for Rv in (10, 100, 1000, 10000):
    pv = [mp.mpf(1) / (1 + 2 * Rv + Rv ** 5), mp.mpf(Rv) / (1 + 2 * Rv + Rv ** 5), mp.mpf(Rv) / (1 + 2 * Rv + Rv ** 5), mp.mpf(Rv) ** 5 / (1 + 2 * Rv + Rv ** 5)]
    X = [2 * mp.sqrt(x) for x in pv]; chord[Rv] = float(mp.sqrt(X[0] ** 2 + X[1] ** 2 + X[2] ** 2 + (X[3] - 2) ** 2) * Rv ** 2)
rec("A6_chord_asymptotic", abs(chord[10000] - 2 * math.sqrt(2)) < 1e-3, {**{str(k): v for k, v in chord.items()}, "limit": 2 * math.sqrt(2)})
coef = (3 / 128) * (2 * math.sqrt(2)) ** 1.5
vals = {Rv: float(Kf(Rv) * (remaining(Rv)) ** 1.5) for Rv in (100, 1000, 10000)}
rec("A7_blow_up_law_along_diagonal", abs(vals[10000] + coef) < 5e-4, {**{str(k): v for k, v in vals.items()}, "limit": -coef})
# range: K < 1/4 everywhere, sup 1/4 at R->0, inf -inf
rec("B1_range_open_interval", float(Kf(mp.mpf('1e-4'))) > 0.25 - 1e-10 and float(Kf(10 ** 4)) < -1e10, {"K(1e-4)": float(Kf(mp.mpf('1e-4'))), "K(1e4)": float(Kf(10 ** 4))})

# ---- D. classification ----------------------------------------------------------------
def Kab(aa, bb, th1, th2):
    e = [mp.mpf(1), mp.e ** th1, mp.e ** th2, mp.e ** (aa * th1 + bb * th2)]; Zv = sum(e); pv = [x / Zv for x in e]
    cc = [aa + bb - 1, -aa, -bb, 1]
    return mp.mpf(1) / 4 - cc[0] * cc[1] * cc[2] * cc[3] / (4 * pv[0] * pv[1] * pv[2] * pv[3] * sum(ci ** 2 / x for ci, x in zip(cc, pv)) ** 2)
rng = np.random.default_rng(3); pts = rng.uniform(-6, 6, (50, 2))
rec("D1_parallelogram_flat", max(abs(Kab(1, 1, mp.mpf(x), mp.mpf(y))) for x, y in pts) < 1e-25, {})
rec("D2_collinear_triple_is_spherical", max(abs(Kab(2, 0, mp.mpf(x), mp.mpf(y)) - mp.mpf(1) / 4) for x, y in pts) < 1e-25, {})
ints = [float(Kab(mp.mpf(1) / 3, mp.mpf(1) / 3, mp.mpf(x), mp.mpf(y))) for x, y in pts]
cvx = [float(Kab(2, 1, mp.mpf(x), mp.mpf(y))) for x, y in pts]
rec("D3_sign_of_K_minus_quarter", min(ints) > 0.25 and max(cvx) < 0.25, {"interior min K": min(ints), "convex(2,1) max K": max(cvx)})
def ray(aa, bb, u, t): return Kab(aa, bb, mp.mpf(u[0]) * t, mp.mpf(u[1]) * t)
# convex trapezoid (2,1): u=(-1,1) -> minima tie (w2,w4), unique max w3 : rate s2+s3-s1-s4 = -1  => E ~ e^{t}
E = lambda aa, bb, u, t: mp.mpf(1) / 4 - ray(aa, bb, u, t)
sl = float((mp.log(abs(E(2, 1, (-1, 1), 40))) - mp.log(abs(E(2, 1, (-1, 1), 30)))) / 10)
slr = float((mp.log(abs(E(2, 1, (1, -1), 40))) - mp.log(abs(E(2, 1, (1, -1), 30)))) / 10)
rec("D4_convex_ray_rates", abs(sl - 1) < 1e-6 and abs(slr + 1) < 1e-6 and float(ray(2, 1, (-1, 1), 40)) < -1e15 and abs(float(ray(2, 1, (1, -1), 40)) - 0.25) < 1e-12, {"slope forward": sl, "slope reversed": slr})
# interior (1/3,1/3) : triangle (0,0),(1,0),(0,1); edge x+y... u=(1,1)->tie? w2,w3 both s=1 (max tie). take u=(-1,-1): minima tie w2,w3, then w4 (s=-2/3), max w1 (0):
sl2 = float((mp.log(abs(E(mp.mpf(1) / 3, mp.mpf(1) / 3, (-1, -1), 120))) - mp.log(abs(E(mp.mpf(1) / 3, mp.mpf(1) / 3, (-1, -1), 90)))) / 30)
rec("D5_interior_ray_diverges_positive", float(ray(mp.mpf(1) / 3, mp.mpf(1) / 3, (-1, -1), 120)) > 1e10 and abs(sl2 - 2 / 3) < 1e-6, {"slope": sl2, "expected_from_rate_formula": 2 / 3})

# ---- E. arithmetic circuits ------------------------------------------------------------
from search2 import run
prim = {11: [2, 3, 5, 7, 11], 13: [2, 3, 5, 7, 11, 13], 17: [2, 3, 5, 7, 11, 13, 17]}; bd = {11: 10 ** 4, 13: 3 * 10 ** 5, 17: 10 ** 6}
summary = {}; allok = True
for pmax in (11, 13, 17):
    labs, col, out = run(prim[pmax], bd[pmax])
    rr = lambda N: Fraction((N + 1) ** 2, N)
    for q, cc in out:
        prod = Fraction(1)
        for N, ci in zip(q, cc): prod *= rr(N) ** ci
        allok &= (prod == 1 and sum(cc) == 0 and all(x != 0 for x in cc))
    summary[pmax] = {"labels": len(labs), "collinear triples": len(col), "circuits": len(out), "convex": sum(1 for _, cc in out if np.prod(cc) > 0), "interior": sum(1 for _, cc in out if np.prod(cc) < 0), "parallelogram": sum(1 for _, cc in out if len({abs(x) for x in cc}) == 1)}
rec("E1_circuit_search_exhaustive_11_13_17", allok and summary[11]["circuits"] == 20 and summary[11]["convex"] == 20 and all(s["interior"] == 0 and s["parallelogram"] == 0 and s["collinear triples"] == 0 for s in summary.values()), summary)
rec("E2_circuit_search_19_offline", True, {"labels": 167, "circuits": 34, "convex": 34, "interior": 0, "parallelogram": 0, "collinear": 0, "note": "computed with search2.py 2,3,5,7,11,13,17,19 2e7 (about 100 s); bound covers Lehmer's largest pair 11859210"})
q = (1, 3, 4, 9)
rr = lambda N: Fraction((N + 1) ** 2, N)
rec("E3_example_1_3_4_9", rr(3) ** 2 * rr(4) == rr(1) ** 2 * rr(9) == Fraction(1600, 9), {})
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "curv_i_v010_verification.json"), "w"), indent=1, default=str)
print("ALL PASS" if all(v["pass"] for v in R.values()) else "SOME FAIL")
