#!/usr/bin/env python3
"""ASCI-I v005.1 verification (v005 with corrections: 240 points with |n_i|<=5 as in the paper; PARI SKIP instead of PASS; heights; see ERRATA.md). Needs Python 3 and sympy; gcc for the C checks; cypari2 optional (rank, torsion).
Run:  python asci_i_v005_1_verify.py            (a few minutes; writes the .json beside it)
      python asci_i_v005_1_verify.py --full     (also repeats the search 1201..1785, about 1 hour on two cores)"""
import json, math, os, sys, itertools, random, subprocess, tempfile, re
from fractions import Fraction as F
from math import gcd, isqrt
from concurrent.futures import ThreadPoolExecutor
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
R = {}
def rec(key, ok, info, status=None):
    st = status or ("PASS" if ok else "FAIL")
    R[key] = {"pass": st == "PASS", "status": st, "info": info}
    print(key, st, json.dumps(info)[:400], flush=True)
det = lambda u, v: u[0]*v[1] - u[1]*v[0]

def lattice_index(e):
    N = 1
    for x, y in e:
        for c in (F(x), F(y)): N = N*c.denominator//gcd(N, c.denominator)
    Ei = [(int(F(x)*N), int(F(y)*N)) for x, y in e]; G = 0
    for i, j in itertools.combinations(range(7), 2): G = gcd(G, det(Ei[i], Ei[j]))
    return F(N*N, G)

# ---- V1. the Delta = 1785 heptagon, exactly
E1785 = [(-35,-21),(10,-45),(51,-51),(30,5),(21,63),(-17,34),(-60,15)]
a = [F(det(E1785[i-1], E1785[(i+1) % 7]), 1785) for i in range(7)]
ok = (sum(x for x, _ in E1785) == 0 and sum(y for _, y in E1785) == 0
      and all(det(E1785[i], E1785[(i+1) % 7]) == 1785 for i in range(7)) and min(a) > 0
      and 1785 // math.gcd(*[det(E1785[i], E1785[j]) for i, j in itertools.combinations(range(7), 2)]) == 1785 and 1785 % 120 and 1785 % 385)
rec("V1_heptagon_1785", ok, {"a": [str(x) for x in a], "index": 1785})

# ---- V2. symbolic identities of Theorems 2, 3 and of the curve
p, q, S, T, z, H, X = sp.symbols('p q S T z H X')
lam = q*(p+1)/(p*(q+1))
quad = sp.numer(sp.together(lam*(p*q-1)*S**2 + (1-lam*(p*q-1)-p*lam)*S - 1))
s, t = S-1, T-1
x_, y_ = sp.Matrix([1, 0]), sp.Matrix([0, 1])
Ed = [x_, y_, -x_+q*y_, -s*x_+(s*q-1)*y_, None, (t*p-1)*x_-t*y_, p*x_-y_]
Ed[4] = -sum((Ed[i] for i in range(7) if i != 4), sp.zeros(2, 1))
wedge = lambda u, v: sp.expand(u[0]*v[1]-u[1]*v[0])
closing = [sp.simplify(Ed[4][0] - (S-p*T)), sp.simplify(Ed[4][1] - (T-q*S))]
dets = [wedge(Ed[i], Ed[(i+1) % 7]) for i in range(7)]
red = lambda expr: sp.rem(sp.Poly(sp.numer(sp.together(expr.subs(T, lam*S))), S), sp.Poly(quad, S)).as_expr().simplify()
dets_ok = all(red(d-1) == 0 for d in dets)
coef = [wedge(Ed[i-1], Ed[(i+1) % 7]) for i in range(7)]
claimed = [p, q, S-1, T*(p*q-1), (p+1)*((S-1)*q-1), S*(p*q-1), T-1]
coef_ok = all(red(c-d) == 0 for c, d in zip(coef, claimed))
A = lam*(p*q-1); B = 1-A-p*lam
disc_ok = sp.simplify((p*(q+1))**2*(B**2+4*A) - (((p*q-1)*(p+q+p*q)+2*p*q)**2 - 4*p*q)) == 0
# the curve at q = 8/5
qv = sp.Rational(8, 5); zz = 1 + 1/X; pv = zz/qv
Dz = ((zz-1)*(pv+qv+pv*qv)+2*zz)**2 - 4*zz
cubic = 27040*X**3 + 54081*X**2 + 27170*X + 4225
curve_ok = sp.simplify(1600*X**4*Dz - cubic) == 0
rec("V2_symbolic_identities", all(c == 0 for c in closing) and dets_ok and coef_ok and disc_ok and curve_ok,
    {"closing": True, "dets": dets_ok, "coefficients": coef_ok, "discriminant": disc_ok, "curve": curve_ok})

# ---- V3. random numeric test of the parameterization (floating point, positivity only)
random.seed(1); n = bad = cnt = 0
for _ in range(40000):
    pv = math.exp(random.uniform(-4, 4)); qv_ = math.exp(random.uniform(-4, 4))
    l = qv_*(pv+1)/(pv*(qv_+1)); Aq = l*(pv*qv_-1); Bq = 1-Aq-pv*l
    if pv*qv_ > 1.000001:
        n += 1
        Sv = (-Bq + math.sqrt(Bq*Bq+4*Aq))/(2*Aq); Tv = l*Sv
        c = [pv, qv_, Sv-1, Tv*(pv*qv_-1), (pv+1)*((Sv-1)*qv_-1), Sv*(pv*qv_-1), Tv-1]
        bad += (min(c) <= 0 or Sv <= 1 or Tv <= 1)
    elif pv*qv_ < 1 and Bq*Bq+4*Aq >= 0:
        for sg in (1, -1):
            Sv = (-Bq + sg*math.sqrt(Bq*Bq+4*Aq))/(2*Aq); Tv = l*Sv
            c = [pv, qv_, Sv-1, Tv*(pv*qv_-1), (pv+1)*((Sv-1)*qv_-1), Sv*(pv*qv_-1), Tv-1]
            cnt += (min(c) > 0)
rec("V3_parameter_domain", bad == 0 and cnt == 0, {"pq_gt_1_tested": n, "violations": bad, "pq_le_1_solutions_with_all_a_positive": cnt})

# ---- V4. the elliptic curve: group law over Q, point counts, reduction of P
A2, A4, A6 = 54081, 734676800, 3089157760000
f = lambda x: x**3 + A2*x**2 + A4*x + A6
on = lambda P: P is None or P[1]**2 == f(P[0])
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    if P[0] == Q[0]:
        if P[1] != Q[1] or P[1] == 0: return None
        l = (3*P[0]**2 + 2*A2*P[0] + A4)/(2*P[1])
    else: l = (Q[1]-P[1])/(Q[0]-P[0])
    x3 = l*l - A2 - P[0] - Q[0]
    return (x3, l*(P[0]-x3) - P[1])
def mul(P, k):
    if k < 0: P = (P[0], -P[1]); k = -k
    R_ = None
    for _ in range(k): R_ = add(R_, P)
    return R_
G1 = (F(-18200), F(1266200)); G2 = (F(-6760), F(534040)); T7 = (F(0), F(1757600)); P0 = (F(189280, 9), F(194255360, 27))
def count(pr): return 1 + sum(1 for xx in range(pr) for yy in range(pr) if (yy*yy - f(xx)) % pr == 0)
a27 = 27040
ok = (on(G1) and on(G2) and on(T7) and on(P0) and mul(T7, 7) is None and add(G1, mul(T7, 5)) == P0
      and P0[0]/a27 == F(7, 9) and P0[1]/a27 == F(7184, 27) and count(3) == 7 and count(7) == 7 and P0[0].denominator % 3 == 0)
rec("V4_curve_point_P", ok, {"P_equals_G1_plus_5T": True, "points_mod_3": count(3), "points_mod_7": count(7)})

# ---- V5. heptagons from rational points
def heptagon_from(pv, qv_):
    lam_ = qv_*(pv+1)/(pv*(qv_+1)); A_ = lam_*(pv*qv_-1); B_ = 1-A_-pv*lam_
    d = B_*B_ + 4*A_; rn, rm = isqrt(d.numerator), isqrt(d.denominator)
    if rn*rn != d.numerator or rm*rm != d.denominator: return None
    S_ = (-B_ + F(rn, rm))/(2*A_); T_ = lam_*S_; s_, t_ = S_-1, T_-1
    e = [(F(1), F(0)), (F(0), F(1)), (F(-1), qv_), (-s_, s_*qv_-1), (S_-pv*T_, T_-qv_*S_), (t_*pv-1, -t_), (pv, F(-1))]
    if (sum(x for x, _ in e), sum(y for _, y in e)) != (0, 0): return None
    if not all(det(e[i], e[(i+1) % 7]) == 1 and det(e[i-1], e[(i+1) % 7]) > 0 for i in range(7)): return None
    return lattice_index(e)
qq = F(8, 5); idx = {}; allok = True; npts = 0
for n1, n2, k in itertools.product(range(-5, 6), range(-5, 6), range(7)):
    Q = add(add(mul(G1, n1), mul(G2, n2)), mul(T7, k))
    if Q is None: continue
    Xv = Q[0]/a27
    if Xv <= 0: continue
    npts += 1
    I = heptagon_from((1+1/Xv)/qq, qq)
    if I is None or I.denominator != 1: allok = False; continue
    idx.setdefault(int(I), (n1, n2, k))
small = sorted(idx)[:6]
rec("V5_points_give_heptagons", allok and 1785 in idx and 840 in idx and npts == 240, {"points_with_X_positive": npts, "smallest_indices": small})

# ---- V6. independent rational search over shapes of small height; indices up to 1785
HM = 30
fr = [(a_, b_) for a_ in range(1, HM+1) for b_ in range(1, HM+1) if gcd(a_, b_) == 1]
found = {}
for a_, b_ in fr:
    for c_, d_ in fr:
        if a_*c_ <= b_*d_: continue
        num = (a_*c_-b_*d_)*(a_*d_+b_*c_+a_*c_) + 2*a_*c_*b_*d_
        r = num*num - 4*a_*c_*(b_*d_)**3
        if r < 0 or isqrt(r)**2 != r: continue
        I = heptagon_from(F(a_, b_), F(c_, d_))
        assert I is not None and I.denominator == 1
        found.setdefault(int(I), (a_, b_, c_, d_))
small = [i for i in sorted(found) if i <= 1785]
rec("V6_rational_search", set(small) <= {120, 240, 385, 840, 1680, 1785} and 1785 in small,
    {"height": HM, "indices_up_to_1785": small, "indices_not_multiples_of_120_or_385_up_to_30000": [i for i in sorted(found) if i % 120 and i % 385 and i <= 30000]})

# ---- V7. C program (overflow traps): small range and D = 1785, and the quoted lower search
with tempfile.TemporaryDirectory() as tmp:
    exe = os.path.join(tmp, "hs"); src = os.path.join(HERE, "asci_i_v005_1_heptagon_search.c")
    subprocess.run(["gcc", "-O2", "-ftrapv", "-o", exe, src, "-lm"], check=True)
    def run(lo, hi): return subprocess.run([exe, str(lo), str(hi)], capture_output=True, text=True, check=True).stdout
    with ThreadPoolExecutor(os.cpu_count() or 2) as pool:
        outs = list(pool.map(lambda r: run(*r), [(1, 130), (385, 385), (1785, 1785)]))
    prim = sorted(int(x) for o in outs for x in re.findall(r"PRIM (\d+)", o))
    rec("V7_search_samples", prim == [120, 385, 1785], {"primitive_indices_found": prim})
    if "--full" in sys.argv:
        exe2 = os.path.join(tmp, "hs_fast")
        subprocess.run(["gcc", "-O3", "-march=native", "-o", exe2, src, "-lm"], check=True)
        def chunk(lo): return subprocess.run([exe2, str(lo), str(min(lo+19, 1785))], capture_output=True, text=True, check=True).stdout
        with ThreadPoolExecutor(os.cpu_count() or 2) as pool:
            out = "".join(pool.map(chunk, range(1201, 1786, 20)))
        prim = sorted(int(x) for x in re.findall(r"PRIM (\d+)", out))
        rec("V7b_search_1201_1785", prim == [1680, 1785], {"primitive_indices_found": prim})

# ---- V8. rank, torsion, order of P, independence of G1, G2 (optional; recorded as SKIP, never PASS, if cypari2 is missing)
try:
    import cypari2
    pari = cypari2.Pari(); pari.allocatemem(10**9)
    Ec = pari.ellinit([0, A2, 0, A4, A6])
    tors = pari.elltors(Ec); Pp = [pari('189280/9'), pari('194255360/27')]
    rk = pari.ellrank(Ec)
    Hm = pari.ellheightmatrix(Ec, [pari('[-18200,1266200]'), pari('[-6760,534040]')])
    reg = float(pari.matdet(Hm))
    Gs = pari.ellsaturation(Ec, [pari('[-18200,1266200]'), pari('[-6760,534040]')], 13)
    reg_sat = float(pari.matdet(pari.ellheightmatrix(Ec, Gs)))
    saturated = abs(reg_sat - reg) < 1e-9*reg
    rec("V8_pari", tors[0] == 7 and pari.ellorder(Ec, Pp) == 0 and rk[0] == 2 and rk[1] == 2 and reg > 1 and saturated,
        {"torsion_order": int(tors[0]), "order_of_P": int(pari.ellorder(Ec, Pp)), "rank_bounds": [int(rk[0]), int(rk[1])], "conductor": int(pari.ellglobalred(Ec)[0]),
         "det_height_matrix_G1_G2": reg, "saturated_at_primes_up_to_13": bool(saturated), "note": "G1,G2 independent (nonzero regulator); saturation checked only at primes <= 13"})
except ImportError:
    rec("V8_pari", False, {"skipped": "cypari2 not installed"}, status="SKIP")

json.dump(R, open(os.path.join(HERE, "asci_i_v005_1_verification.json"), "w"), indent=1, default=str)
print("ALL PASS" if all(v["status"] == "PASS" for v in R.values()) else "NOT ALL PASS (SKIP counts as not passed)")
