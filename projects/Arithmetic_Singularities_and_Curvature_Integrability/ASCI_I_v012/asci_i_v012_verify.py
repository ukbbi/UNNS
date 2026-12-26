#!/usr/bin/env python3
"""ASCI-I v012 verification.   python3 asci_i_v012_verify.py [--fast]
Exact integer/rational computations (numba).  Groups: W1 exhaustive spectrum of four-point configurations in T_B (T77, T78),
W2 lemmas of the proof of T77, W3 relation parametrisation and the T80 algorithm against brute force, W4 T79 bounds,
W5 counting lemma behind T79, W6 checks for the corrections to v011.  --fast: smaller ranges (about 1.5 min); default about 6 min.
Writes asci_i_v012_verification.json."""
import sys, os, json, math, random, time
from math import gcd, sqrt
from fractions import Fraction as F
import numpy as np, numba as nb
HERE = os.path.dirname(os.path.abspath(__file__))
FAST = "--fast" in sys.argv
BMAX = 16 if FAST else 24        # exhaustive spectrum range (W1, W3)
SMAX = 60 if FAST else 260       # T80 algorithm versus brute force, all reduced eta=r/s with s<=SMAX
RES = {}
def rec(key, ok, info=None, status=None):
    RES[key] = {"status": status or ("PASS" if ok else "FAIL"), "info": info or {}}; print(f"{RES[key]['status']:5s} {key}", flush=True)
def phi(n):
    r = n; p = 2; x = n
    while p*p <= x:
        if x % p == 0:
            while x % p == 0: x //= p
            r -= r//p
        p += 1
    if x > 1: r -= r//x
    return r
@nb.njit(cache=True)
def g(a, b):
    while b: a, b = b, a % b
    return a
@nb.njit(cache=True)
def det3(x0, y0, x1, y1, x2, y2): return (x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
# ------------------------------------------------------------------ W1 exhaustive spectrum
@nb.njit(cache=True)
def spectrum(B, TS):
    N = (B+1)*(B+2)//2; X = np.empty(N, np.int64); Y = np.empty(N, np.int64); t = 0
    for x in range(B+1):
        for y in range(B+1-x): X[t] = x; Y[t] = y; t += 1
    mask = TS-1; keys = np.zeros(TS, np.int64); cnt = 0; ngen = 0; ninf = 0; nint = 0
    minn = 0; mind = 1; maxn = 0; maxd = 1; minc = np.zeros(4, np.int64); maxc = np.zeros(4, np.int64); first = True
    maxint_n = 0; maxint_d = 1; a = np.zeros(4, np.int64)
    for i in range(N):
        for j in range(i+1, N):
            for k in range(j+1, N):
                d3 = det3(X[i], Y[i], X[j], Y[j], X[k], Y[k])
                if d3 == 0: continue
                for l in range(k+1, N):
                    a[0] = det3(X[j], Y[j], X[k], Y[k], X[l], Y[l]); a[1] = -det3(X[i], Y[i], X[k], Y[k], X[l], Y[l])
                    a[2] = det3(X[i], Y[i], X[j], Y[j], X[l], Y[l]); a[3] = -d3
                    if a[0] == 0 or a[1] == 0 or a[2] == 0: continue
                    ngen += 1; en = -1; ed = 1; npos = 0
                    for p in range(4):
                        if a[p] > 0: npos += 1
                        for q in range(4):
                            if p != q and (a[p] > 0) != (a[q] > 0):
                                n_ = abs(a[p]); d_ = abs(a[q])
                                if en < 0 or n_*ed < en*d_: en = n_; ed = d_
                    gg = g(en, ed); en //= gg; ed //= gg
                    if en == ed: ninf += 1; continue
                    qn = 2*ed-en; qd = 2*(ed-en); gg = g(qn, qd); qn //= gg; qd //= gg
                    if npos != 2:
                        nint += 1
                        if qn*maxint_d > maxint_n*qd: maxint_n = qn; maxint_d = qd
                    key = qn*(1 << 31)+qd; h = (key*0x9E3779B97F4A7C15) & 0x7fffffffffffffff; h = (h >> 20) & mask
                    while True:
                        if keys[h] == 0: keys[h] = key; cnt += 1; break
                        if keys[h] == key: break
                        h = (h+1) & mask
                    if first:
                        first = False; minn = qn; mind = qd; maxn = qn; maxd = qd
                        minc[0] = i; minc[1] = j; minc[2] = k; minc[3] = l; maxc[0] = i; maxc[1] = j; maxc[2] = k; maxc[3] = l
                    else:
                        if qn*mind < minn*qd: minn = qn; mind = qd; minc[0] = i; minc[1] = j; minc[2] = k; minc[3] = l
                        if qn*maxd > maxn*qd: maxn = qn; maxd = qd; maxc[0] = i; maxc[1] = j; maxc[2] = k; maxc[3] = l
    return cnt, ngen, ninf, nint, minn, mind, maxn, maxd, minc, maxc, X, Y, keys, maxint_n, maxint_d
t0 = time.time(); SPEC = {}; ok1 = True; rows1 = {}; first_eta = {}
for B in range(2, BMAX+1):
    cnt, ngen, ninf, nint, mn, md, xn, xd, minc, maxc, X, Y, keys, min_n, min_d = spectrum(B, 1 << 24)
    mnF = F(int(mn), int(md)); xF = F(int(xn), int(xd)); pm = 1+F(1, 2*(B*(B-1)-1)); px = F(B+1, 2)
    ok1 &= (mnF == pm and xF == px and (F(int(min_n), int(min_d)) <= F(5, 4)))
    cf = lambda c: [(int(X[i]), int(Y[i])) for i in c]
    rows1[B] = {"distinct": cnt, "general_position": ngen, "parallelograms": ninf, "min": str(mnF), "max": str(xF), "a_min_config": cf(minc), "a_max_config": cf(maxc), "max_over_interior_configs": str(F(int(min_n), int(min_d)))}
    for kk in keys[keys > 0].tolist():
        qn, qd = kk >> 31, kk & ((1 << 31)-1); eta = F(2*(qn-qd), 2*qn-qd)
        if (eta.numerator, eta.denominator) not in first_eta: first_eta[(eta.numerator, eta.denominator)] = B
    SPEC[B] = cnt
ratios = {B: SPEC[B]/B**4 for B in SPEC}
nfrac = {B: sum(1 for s in range(2, B*B+1) for r in range(1, s) if gcd(r, s) == 1) for B in range(2, min(BMAX, 14)+1)}
ok1b = all(SPEC[B] <= nfrac[B] for B in nfrac) and SPEC[9] == 438 if BMAX >= 9 else True
rec("W1_spectrum_exhaustive_T77_T78", ok1 and ok1b, {"B_range": [2, BMAX], "rows": rows1, "count/B^4": ratios, "number_of_reduced_fractions_r/s_with_s<=B^2_(upper_bound_for_the_count)": nfrac,
    "review_chart_B=2..9": [1, 5, 14, 36, 77, 145, 270, 438], "ours_B=2..9": [SPEC[B] for B in range(2, 10) if B in SPEC],
    "time_s": time.time()-t0})
# ------------------------------------------------------------------ W2 lemmas used in the proof of T77
@nb.njit(cache=True)
def max_nonfull_triangle(B):
    best = 0
    N = (B+1)*(B+2)//2; X = np.empty(N, np.int64); Y = np.empty(N, np.int64); t = 0
    for x in range(B+1):
        for y in range(B+1-x): X[t] = x; Y[t] = y; t += 1
    for i in range(N):
        for j in range(i+1, N):
            for k in range(j+1, N):
                d = abs(det3(X[i], Y[i], X[j], Y[j], X[k], Y[k]))
                full = (d == B*B)
                if (not full) and d > best: best = d
    return best
@nb.njit(cache=True)
def convex_checks(B):
    N = (B+1)*(B+2)//2; X = np.empty(N, np.int64); Y = np.empty(N, np.int64); t = 0
    for x in range(B+1):
        for y in range(B+1-x): X[t] = x; Y[t] = y; t += 1
    bad = 0; nconv = 0; worst = 0.0; viol_id = 0; P = np.zeros((4, 2), np.int64)
    for i in range(N):
        for j in range(i+1, N):
            for k in range(j+1, N):
                for l in range(k+1, N):
                    P[0, 0] = X[i]; P[0, 1] = Y[i]; P[1, 0] = X[j]; P[1, 1] = Y[j]; P[2, 0] = X[k]; P[2, 1] = Y[k]; P[3, 0] = X[l]; P[3, 1] = Y[l]
                    for perm in range(3):   # three cyclic orders of 4 points: check each for strict convex position
                        if perm == 0: o0, o1, o2, o3 = 0, 1, 2, 3
                        elif perm == 1: o0, o1, o2, o3 = 0, 1, 3, 2
                        else: o0, o1, o2, o3 = 0, 2, 1, 3
                        c0 = det3(P[o0, 0], P[o0, 1], P[o1, 0], P[o1, 1], P[o2, 0], P[o2, 1]); c1 = det3(P[o1, 0], P[o1, 1], P[o2, 0], P[o2, 1], P[o3, 0], P[o3, 1])
                        c2 = det3(P[o2, 0], P[o2, 1], P[o3, 0], P[o3, 1], P[o0, 0], P[o0, 1]); c3 = det3(P[o3, 0], P[o3, 1], P[o0, 0], P[o0, 1], P[o1, 0], P[o1, 1])
                        if (c0 > 0 and c1 > 0 and c2 > 0 and c3 > 0) or (c0 < 0 and c1 < 0 and c2 < 0 and c3 < 0):
                            nconv += 1
                            # vertices in ccw order q0..q3 with corner determinants c; start at the smallest corner
                            sgn = 1 if c0 > 0 else -1
                            cs = np.array([c0, c1, c2, c3])*sgn   # corner determinants at vertices o1,o2,o3,o0 (index shifted)
                            idx = np.array([o1, o2, o3, o0]); m0 = 0
                            for s_ in range(4):
                                if cs[s_] < cs[m0]: m0 = s_
                            Dm = cs[m0]; a_ = cs[(m0+1) % 4]-Dm; b_ = cs[(m0+3) % 4]-Dm
                            if a_ < 0 or b_ < 0: bad += 1
                            M = max(a_, b_)
                            if M > 0 and Dm > M*(B-1): bad += 1
                            if M > 0 and Dm >= 0:
                                v_ = Dm/(M*(B-1.0))
                                if v_ > worst: worst = v_
                            # sum rule D_0 + D_2 = D_1 + D_3
                            if cs[0]+cs[2] != cs[1]+cs[3]: bad += 1
    return nconv, bad, worst
mx = {B: int(max_nonfull_triangle(B)) for B in range(2, 31 if not FAST else 21)}
tri_ok = all(mx[B] == B*(B-1) for B in mx)
cc = {B: convex_checks(B) for B in range(3, 12 if not FAST else 9)}
cc_ok = all(v[1] == 0 for v in cc.values())
trap_ok = True
def eta_of(rel):
    best = None
    for i in range(4):
        for j in range(4):
            if i != j and (rel[i] > 0) != (rel[j] > 0):
                v = F(abs(rel[i]), abs(rel[j]))
                if best is None or v < best: best = v
    return best
def relation(P):
    def d3(p, q, r): return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    return [d3(P[1], P[2], P[3]), -d3(P[0], P[2], P[3]), d3(P[0], P[1], P[3]), -d3(P[0], P[1], P[2])]
for B in range(3, 80):
    eta = eta_of(relation([(0, 0), (0, B-1), (1, B-2), (B, 0)])); q = 1+eta/(2*(1-eta)); trap_ok &= (q == 1+F(1, 2*(B*(B-1)-1)))
    eta = eta_of(relation([(0, 0), (B, 0), (B-1, 1), (0, 1)])); q = 1+eta/(2*(1-eta)); trap_ok &= (q == F(B+1, 2))
rec("W2_lemmas_of_T77", tri_ok and cc_ok and trap_ok, {"max_2area_of_non_full_lattice_triangle_in_T_B_equals_B(B-1)_for_B": [min(mx), max(mx)], "all_equal": tri_ok,
    "convex_4_point_configs_checked_(count,violations,max_D/(M(B-1)))": cc, "(D_i,D_i+a,D_i+b,D_i+a+b)_structure_and_D<=M(B-1)": cc_ok,
    "min_config_(0,0),(0,B-1),(1,B-2),(B,0)_and_trapezoid_(0,0),(B,0),(B-1,1),(0,1)_exact_for_B=3..79": trap_ok})
# ------------------------------------------------------------------ W3 relation parametrisation, T80 algorithm vs brute force
@nb.njit(cache=True)
def best_for_relation(a, Bcap):
    p = 0; q = 0
    for i in range(4):
        if abs(a[i]) < abs(a[p]): p = i
        if abs(a[i]) > abs(a[q]): q = i
    if q == p: q = (p+1) % 4
    i1 = -1; i2 = -1
    for i in range(4):
        if i != p and i != q:
            if i1 < 0: i1 = i
            else: i2 = i
    nv = 0; V = np.zeros(((2*Bcap+1)*(2*Bcap+1), 4), np.int64)
    for x1 in range(-Bcap, Bcap+1):
        for x2 in range(-Bcap, Bcap+1):
            num = -(a[i1]*x1+a[i2]*x2)
            if num % a[q] != 0: continue
            xq = num//a[q]
            if abs(xq) > Bcap: continue
            V[nv, i1] = x1; V[nv, i2] = x2; V[nv, q] = xq; V[nv, p] = 0
            mx_ = max(max(x1, x2), max(xq, 0)); mn_ = min(min(x1, x2), min(xq, 0))
            if mx_-mn_ <= Bcap and (x1 != 0 or x2 != 0): nv += 1
    best = Bcap+1
    for u in range(nv):
        for v in range(nv):
            ind = False
            for i in range(4):
                for j in range(i+1, 4):
                    if V[u, i]*V[v, j]-V[u, j]*V[v, i] != 0: ind = True
            if not ind: continue
            mxs = -10**9; mnx = 10**9; mny = 10**9
            for i in range(4):
                if V[u, i]+V[v, i] > mxs: mxs = V[u, i]+V[v, i]
                if V[u, i] < mnx: mnx = V[u, i]
                if V[v, i] < mny: mny = V[v, i]
            f = mxs-mnx-mny
            if f < best: best = f
    return best
@nb.njit(cache=True)
def bmin_alg(r, s, Bcap):
    m = s-r; best = Bcap+1; k = 1; a = np.zeros(4, np.int64)
    while s*k <= Bcap*Bcap:
        for d in range(r*k, s*k+1):
            if g(d, k) != 1: continue
            a[0] = r*k; a[1] = d+m*k; a[2] = -s*k; a[3] = -d
            b = best_for_relation(a, min(Bcap, best-1))
            if b < best: best = b
        for c in range(r*k, m*k-r*k+1):
            if g(c, k) != 1: continue
            a[0] = c; a[1] = m*k-c; a[2] = r*k; a[3] = -s*k
            b = best_for_relation(a, min(Bcap, best-1))
            if b < best: best = b
        k += 1
    return best
t0 = time.time(); mism = []; tot = 0; rows3 = []
for s in range(2, SMAX+1):
    for r in range(1, s):
        if gcd(r, s) != 1: continue
        b = bmin_alg(r, s, BMAX); bf = first_eta.get((r, s), BMAX+1); tot += 1
        if b != bf: mism.append((r, s, b, bf))
        rows3.append((r, s, bf))
# parametrisation: every general-position configuration (B<=10) has a primitive relation of the stated form
@nb.njit(cache=True)
def param_check(B):
    N = (B+1)*(B+2)//2; X = np.empty(N, np.int64); Y = np.empty(N, np.int64); t = 0
    for x in range(B+1):
        for y in range(B+1-x): X[t] = x; Y[t] = y; t += 1
    bad = 0; n = 0; a = np.zeros(4, np.int64)
    for i in range(N):
        for j in range(i+1, N):
            for k in range(j+1, N):
                d3 = det3(X[i], Y[i], X[j], Y[j], X[k], Y[k])
                if d3 == 0: continue
                for l in range(k+1, N):
                    a[0] = det3(X[j], Y[j], X[k], Y[k], X[l], Y[l]); a[1] = -det3(X[i], Y[i], X[k], Y[k], X[l], Y[l]); a[2] = det3(X[i], Y[i], X[j], Y[j], X[l], Y[l]); a[3] = -d3
                    if a[0] == 0 or a[1] == 0 or a[2] == 0: continue
                    gg = g(g(abs(a[0]), abs(a[1])), g(abs(a[2]), abs(a[3])))
                    pa = a//gg; n += 1
                    npos = 0
                    for p in range(4):
                        if pa[p] > 0: npos += 1
                    if npos == 2:
                        # find (i,j) = minimising opposite pair; others one positive one negative
                        en = -1; ed = 1; pi = 0; pj = 0
                        for p in range(4):
                            for q in range(4):
                                if p != q and (pa[p] > 0) != (pa[q] > 0):
                                    n_ = abs(pa[p]); d_ = abs(pa[q])
                                    if en < 0 or n_*ed < en*d_: en = n_; ed = d_; pi = p; pj = q
                        gg2 = g(en, ed); r = en//gg2; s = ed//gg2; kk = abs(pa[pi])//r
                        if abs(pa[pj]) != s*kk: bad += 1; continue
                        d = 0
                        for p in range(4):
                            if p != pi and p != pj and (pa[p] > 0) != (pa[pi] > 0): d = abs(pa[p])
                        if not (r*kk <= d and d <= s*kk and g(d, kk) == 1 and s*kk <= B*B): bad += 1
                    else:
                        # 3 vs 1: the single sign is the large one
                        sgn1 = 0
                        for p in range(4):
                            cnt_same = 0
                            for q in range(4):
                                if (pa[q] > 0) == (pa[p] > 0): cnt_same += 1
                            if cnt_same == 1: sgn1 = p
                        sk = abs(pa[sgn1]); mn = 10**9
                        for p in range(4):
                            if p != sgn1 and abs(pa[p]) < mn: mn = abs(pa[p])
                        if sk > B*B or sk <= 0: bad += 1
    return n, bad
pc = {B: param_check(B) for B in range(3, 11 if not FAST else 8)}
rec("W3_T80_relation_parametrisation_and_algorithm", len(mism) == 0 and all(v[1] == 0 for v in pc.values()),
    {"reduced_eta=r/s_checked_(algorithm_equals_brute_force_B_min_or_'>BMAX')": tot, "s_range": [2, SMAX], "BMAX": BMAX, "mismatches": mism[:10], "n_mismatches": len(mism),
     "primitive_relation_form_(rk,d+mk,-sk,-d)_with_rk<=d<=sk,gcd(d,k)=1_and_sk<=B^2_checked_on_all_general_position_configs": pc, "time_s": time.time()-t0})
# ------------------------------------------------------------------ W4 T79 bounds
lowviol = 0; ratios4 = []; unreal = 0
for r, s, b in rows3:
    m = s-r; lb = max(sqrt(s), s/m)
    if b > BMAX: unreal += 1; continue
    if b < lb-1e-9: lowviol += 1
    ratios4.append(b/max(s/m, sqrt(s*m/phi(m))))
m1 = [(r, s, b) for r, s, b in rows3 if s-r == 1 and s <= BMAX]
m1_ok = all(b == s for r, s, b in m1)
random.seed(11); samp = []; t0 = time.time()
for trial in range(8 if FAST else 30):
    s = random.randint(300, 1200)
    while True:
        r = random.randint(1, s-1)
        if gcd(r, s) == 1: break
    m = s-r; ub = max(s/m, sqrt(s*m/phi(m))); lb = max(sqrt(s), s/m); cap = int(4*ub)+4; best = cap+1; arr = np.zeros(4, np.int64)
    for d in range(r, s):
        arr[:] = (r, d+m, -s, -d); b = best_for_relation(arr, min(cap, best-1))
        if b < best: best = b
    samp.append({"s": s, "r": r, "m": m, "lower_bound": round(lb, 2), "upper_bound_expression": round(ub, 2), "B_best_k=1_convex": int(best), "B/ub": round(best/ub, 3), "B/lb": round(best/lb, 3)})
ok4 = lowviol == 0 and m1_ok and all(x["B_best_k=1_convex"] <= cap_ for x, cap_ in [(x, int(4*x["upper_bound_expression"])+4) for x in samp])
rec("W4_T79_bounds", ok4, {"lower_bound_B>=max(sqrt s, s/m)_violations_over_all_s<=SMAX": lowviol, "pairs_realized_by_BMAX": len(ratios4), "pairs_not_realized_by_BMAX": unreal,
    "max_over_realized_of_B_min/max(s/m,sqrt(s m/phi(m)))": max(ratios4), "mean": sum(ratios4)/len(ratios4), "m=1_gives_B_min=s_(exact)": m1_ok,
    "random_pairs_s_in_[300,1200]_(k=1_convex_relations_only)": samp, "max_B/ub": max(x["B/ub"] for x in samp), "max_B/lb": max(x["B/lb"] for x in samp), "time_s": time.time()-t0})
# ------------------------------------------------------------------ W5 counting lemma (bad j) behind T79
def bad_js(s, m, L):
    r = s-m; bad = set()
    for j in range(1, m+1):
        if gcd(j, m) != 1: continue
        # shortest vector of Gamma_j = {(u,v): j u + m v = 0 mod s} in sup norm <= L ?
        found = False
        for u in range(-L, L+1):
            # v with m v == -j u mod s  (gcd(m,s)=1)
            v0 = (-j*u*pow(m, -1, s)) % s
            for v in (v0, v0-s):
                if abs(v) <= L and (u != 0 or v != 0): found = True
            if found: break
        if found: bad.add(j)
    return len(bad)
random.seed(3); lem_ok = True; lem_rows = []
for trial in range(40 if FAST else 200):
    s = random.randint(30, 400); m = random.randint(2, s-1)
    if gcd(m, s) != 1: continue
    for L in range(1, min(m, 40)):
        nb_ = bad_js(s, m, L)
        if nb_ > 8*m*L*L/s+1e-9: lem_ok = False; lem_rows.append((s, m, L, nb_, 8*m*L*L/s))
rec("W5_counting_lemma_for_T79", lem_ok, {"statement": "for gcd(m,s)=1 and L<m the number of j in [1,m], gcd(j,m)=1, for which {(u,v): ju+mv=0 mod s} has a nonzero vector of sup-norm <= L is <= 8 m L^2/s", "violations": lem_rows[:5]})
# ------------------------------------------------------------------ W6 checks for the corrections to v011
from math import lgamma
B_ = 3000; n_ = B_//3; lnP = lgamma(B_+1)-3*lgamma(n_+1)-B_*math.log(3); pred = -math.log(B_)+math.log(3*sqrt(3)/(2*math.pi))-2/3/B_
w6a = abs(lnP-pred) < 1e-6
def prim_count(S, X):
    Si = np.linalg.inv(S); r1 = int(sqrt(X*Si[0, 0]))+2; r2 = int(sqrt(X*Si[1, 1]))+2; cnt = 0
    for d1 in range(0, r1+1):
        d2 = np.arange(-r2, r2+1); Q = S[0, 0]*d1*d1+2*S[0, 1]*d1*d2+S[1, 1]*d2.astype(float)**2
        m = (Q <= X) & ((d1 > 0) | (d2 > 0)); d2 = d2[m]
        cnt += int((np.gcd(d1, d2) == 1).sum()) if d1 > 0 else int((np.abs(d2) == 1).sum())
    return cnt
S2 = np.array([[2.0, 0.6], [0.6, 1.3]]); dS = np.linalg.det(S2); errs = {}
for X in (1e3, 1e4, 1e5, 1e6):
    c = prim_count(S2, X); main = 3*X/(math.pi*sqrt(dS))   # number mod +-: count of (d1>0 or d1=0,d2>0) = half of all primitive vectors
    errs[str(int(X))] = {"E": c-main, "E/X^(1/3)": (c-main)/X**(1/3), "E/sqrt(X)": (c-main)/sqrt(X)}
w6b = all(abs(v["E/X^(1/3)"]) < 5 for v in errs.values())
rec("W6_checks_for_v011_corrections", w6a and w6b, {"ln P_mult(B/3,B/3,B/3) = -ln B + ln(3 sqrt3/(2 pi)) - 2/(3B) + ...  (B=3000, abs diff < 1e-6)": w6a,
    "primitive_lattice_points_in_ellipse_Q<=X_modulo_+-: E(X)=N-3X/(pi sqrt(det S)) (S=[[2,.6],[.6,1.3]])": errs})
json.dump(RES, open(f"{HERE}/asci_i_v012_verification.json", "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
print("SUMMARY:", {k: v["status"] for k, v in RES.items()})
