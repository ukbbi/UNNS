#!/usr/bin/env python3
"""ASCI-I v008 verification.   python3 asci_i_v008_verify.py [--long]
Needs numpy, scipy, sympy, mpmath, numba (the crossover check X5 is recorded as SKIP, never PASS, without numba).
Reads logs/sol_<D>.txt (outputs of the exhaustive searches of v007, mode 2).  --long adds B = 4800, 6400 to X5 (about 7 minutes).
Writes asci_i_v008_verification.json.  Runtime of the default run: a few minutes."""
import sys, os, json, math, itertools, random, time
from math import comb, lgamma, log, exp, gcd, isqrt
from fractions import Fraction as F
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from asci_i_v008_lib import *
RES = {}
def rec(key, ok, info=None, status=None):
    RES[key] = {"status": status or ("PASS" if ok else "FAIL"), "info": info or {}}
    print(f"{RES[key]['status']:5s} {key}", flush=True)
INDICES = (120, 240, 385, 840, 1680, 1785)
def class_E(D):
    L = [l.split() for l in open(f"{HERE}/logs/sol_{D}.txt") if l.startswith("SOL")]
    c = canon([F(x) for x in L[0][2:]]); E, I = L_coordinates(edges_from_coeffs(c)); assert I == D
    return c, E
CL = {D: class_E(D) for D in INDICES}
BASE = [(0,6,40),(6,0,40),(26,0,20),(35,6,5),(30,16,0),(14,24,8),(5,21,20)]       # a bounded-curvature alphabet at B = 46 (v006)
def ccw(S):
    pts = [(c[1], c[2]) for c in S]; cx = sum(p[0] for p in pts)/7; cy = sum(p[1] for p in pts)/7
    return sorted(pts, key=lambda p: math.atan2(p[1]-cy, p[0]-cx))
def hull7(S):
    pts = sorted(set((c[1], c[2]) for c in S))
    if len(pts) < 7: return None
    cr = lambda o, a, b: (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo = []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    up = []
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    h = lo[:-1]+up[:-1]
    return h if len(h) == 7 else None
def corner_dets(h):
    e = [(h[(i+1) % 7][0]-h[i][0], h[(i+1) % 7][1]-h[i][1]) for i in range(7)]
    return [e[i][0]*e[(i+1) % 7][1]-e[i][1]*e[(i+1) % 7][0] for i in range(7)]

# ------------------------------------------------------------ Y1  matched-profile control at B = 46 (review, section 4)
prof = sorted(tuple(sorted(c)) for c in BASE); cnt = Counter(prof)
choices = [list(itertools.combinations(sorted(set(itertools.permutations(t))), m)) for t, m in cnt.items()]
contacts = lambda S: tuple(sum(1 for c in S if c[k] == 0) for k in range(3))
c0 = contacts(BASE); tot = conv = bnd = cm = cb = 0
for combo in itertools.product(*choices):
    S = [c for g in combo for c in g]; tot += 1
    h = hull7(S)
    if h is None: continue
    conv += 1; b = len(set(corner_dets(h))) == 1; bnd += b
    if contacts(S) == c0: cm += 1; cb += b
CTRL = [(20,0,26),(24,8,14),(20,21,5),(16,30,0),(5,35,6),(0,6,40),(6,0,40)]
hc = hull7(CTRL); dc = corner_dets(hc)
rec("Y1_matched_profile_control", (tot, conv, bnd, cm, cb) == (116640, 1776, 6, 266, 2) and sorted(dc) == sorted([112,84,16,79,344,204,84]) and len(set(dc)) > 1
    and sorted(tuple(sorted(c)) for c in CTRL) == prof and contacts(CTRL) == c0 and all(sum(c) == 46 for c in CTRL),
    {"sets_with_the_same_sorted_profile": tot, "strictly_convex": conv, "bounded_curvature": bnd, "bounded_fraction": bnd/conv,
     "same_number_of_contacts_with_each_side": {"convex": cm, "bounded": cb}, "explicit_control_corner_determinants_ccw_from_first_vertex": dc})

# ------------------------------------------------------------ Y2  neutrality (T52)
def lw(c, B, al):
    base = lgamma(B+1)-sum(lgamma(x+1) for x in c)
    return base-B*log(3) if al is None else base+lgamma(3*al)-lgamma(B+3*al)+sum(lgamma(x+al)-lgamma(al) for x in c)
neut = True; worst = 0.0
for al in (0.05, 0.5, 1.0, 2.0, 20.0, None):
    a1 = sum(lw(c, 46, al) for c in BASE); a2 = sum(lw(c, 46, al) for c in CTRL); worst = max(worst, abs(a1-a2)/abs(a1)); neut &= abs(a1-a2) < 1e-9*abs(a1)
rnd = random.Random(1); sig_ok = True
for _ in range(2000):                                     # blockwise permutation of labels leaves every symmetric weight unchanged
    c = tuple(rnd.randrange(0, 20) for _ in range(3)); s = rnd.choice(list(itertools.permutations(range(3))))
    sig_ok &= abs(lw(c, sum(c), 0.37)-lw(tuple(c[i] for i in s), sum(c), 0.37)) < 1e-9
M46 = comb(48, 2)
sets6 = {frozenset(tuple(c[i] for i in s) for c in BASE) for s in itertools.permutations(range(3))}
P_half = sum(math.factorial(7)*exp(sum(lw(c, 46, 0.5) for c in S)) for S in sets6)
PA46 = 6/comb(M46, 7); Pind = math.factorial(7)*6/M46**7
rec("Y2_reinforcement_neutrality_and_normalisation", neut and sig_ok and len(sets6) == 6 and abs(P_half/PA46-7.4871) < 5e-4 and abs(P_half/Pind-7.6281) < 5e-4,
    {"max_relative_log_weight_difference_base_vs_control": worst, "blockwise_permutation_invariance_checked": sig_ok,
     "Jeffreys_enrichment_B46_relative_to_uniform_distinct_sets": P_half/PA46, "relative_to_independent_uniform_draws": P_half/Pind})

# ------------------------------------------------------------ Y3  counting: structural lemma, five-block determination, explicit bound
def comp_sets_upto(B, D=120):
    c, E = CL[D]; V = vertices(E); R, P = cand_rows(V, E, B); out = set(); idx = np.arange(len(R))
    for i in range(len(R)):
        S = (P[i][None, :]+P).max(1)-P[i].min()-P.min(1)
        dets = R[i, 0]*R[:, 1]-R[i, 1]*R[:, 0]
        for j in np.nonzero((dets != 0) & (S <= B))[0]:
            ua = P[i]; wb = P[j]; t1 = -ua.min(); t2 = -wb.min(); Bab = int(S[j])
            for s1 in range(B-Bab+1):
                for s2 in range(B-Bab-s1+1):
                    out.add(frozenset((int(B-(u+t1+s1)-(w+t2+s2)), int(u+t1+s1), int(w+t2+s2)) for u, w in zip(ua, wb)))
    return out
SETS60 = comp_sets_upto(60)
struct_ok = True; keys = {}; collide = 0
for S in SETS60:
    h = ccw(S); e = [(h[(i+1) % 7][0]-h[i][0], h[(i+1) % 7][1]-h[i][1]) for i in range(7)]
    for i in range(7):
        s_ = (e[i-1][0]+e[(i+1) % 7][0], e[i-1][1]+e[(i+1) % 7][1]); g = gcd(abs(e[i][0]), abs(e[i][1])); w = (e[i][0]//g, e[i][1]//g)
        par = s_[0]*e[i][1]-s_[1]*e[i][0] == 0
        m = (s_[0]//w[0] if w[0] else s_[1]//w[1]) if par else None
        struct_ok &= par and m is not None and m*w[0] == s_[0] and m*w[1] == s_[1] and m > 0
    for r in range(7):
        k = tuple(h[(r+j) % 7] for j in range(5))
        if k in keys and keys[k] != S: collide += 1
        keys[k] = S
def S_B(B): return sum(8*r*(B//r)*(1+(4*B)//r) for r in range(1, B+1))
Aexact = {}
for B in (46, 50, 60):
    Aexact[B] = len(SETS60 if B == 60 else comp_sets_upto(B))
bound_ok = all(Aexact[B] <= (B+1)**2*S_B(B)**2 for B in Aexact)
Ucoef = {B: (B+1)**2*S_B(B)**2/B**6/(1+math.log(B)+0.5772)**2 for B in (100, 1000, 10000)}
rec("Y3_counting_lemmas", struct_ok and collide == 0 and bound_ok and len(SETS60) == 1572,
    {"alphabets_B60_checked": len(SETS60), "e_{i-1}+e_{i+1}_is_a_positive_multiple_of_the_primitive_part_of_e_i": struct_ok,
     "distinct_alphabets_sharing_five_consecutive_vertices": collide, "A_B_exact": Aexact, "explicit_upper_bound_(B+1)^2*S_B^2_exceeds_A_B": bound_ok,
     "bound/(B^6*(ln B+gamma)^2)": Ucoef, "S_B": "sum_r 8 r floor(B/r) (1+floor(4B/r))"})


# ------------------------------------------------------------ Y3b  at most one strictly convex completion of (e0, e1, e2, e6)
import sympy as sp
x3, y3, x4, y4, x5, y5 = sp.symbols("x3 y3 x4 y4 x5 y5"); d_ = lambda u, v: u[0]*v[1]-u[1]*v[0]; comp = []
for pv, qv in ((sp.Rational(10,11), sp.Rational(11,9)), (sp.Rational(5,3), sp.Rational(7,5)), (sp.Rational(3,2), sp.Rational(5,2)), (sp.Rational(10,7), sp.Rational(8,5)), (sp.Rational(1,3), sp.Rational(7,2))):
    e2_ = (-1, qv); e6_ = (pv, -1); e3_ = (x3, y3); e4_ = (x4, y4); e5_ = (x5, y5)
    sols = sp.solve([d_(e2_, e3_)-1, d_(e3_, e4_)-1, d_(e4_, e5_)-1, d_(e5_, e6_)-1, x3+x4+x5+pv, qv+y3+y4+y5], [x3, y3, x4, y4, x5, y5], dict=True); nconv = 0
    for so in sols:
        ef = [complex(sp.N(a)) for a in (1, 0, 0, 1, -1, qv, so[x3], so[y3], so[x4], so[y4], so[x5], so[y5], pv, -1)]
        ee = [(ef[2*i], ef[2*i+1]) for i in range(7)]
        nconv += all(abs(ee[i][0].imag)+abs(ee[i][1].imag) < 1e-12 for i in range(7)) and all(abs(d_(ee[i], ee[(i+1) % 7])-1) < 1e-9 and d_(ee[i-1], ee[(i+1) % 7]).real > 0 for i in range(7))
    comp.append((len(sols), nconv))
rec("Y3b_unique_convex_completion", all(a == 2 and b == 1 for a, b in comp), {"(solutions of the algebraic system, strictly convex ones) for five (p,q)": comp})

# ------------------------------------------------------------ Y4  leading constants vol(P_c) of the six classes
from scipy.spatial import HalfspaceIntersection, ConvexHull
from scipy.optimize import linprog
def volume(E):
    V = vertices(E); rows = []
    for (x, y) in V:
        rows += [[-x, -y, 0, 0, -1, 0, 0], [0, 0, -x, -y, 0, -1, 0], [x, y, x, y, 1, 1, -1]]
    H = np.array(rows, float); A = H[:, :6]; b = -H[:, 6]; nrm = np.linalg.norm(A, axis=1)
    cost = np.zeros(7); cost[6] = -1
    ip = linprog(cost, A_ub=np.hstack([A, nrm[:, None]]), b_ub=b, bounds=[(None, None)]*6+[(0, None)]).x[:6]
    sc = np.array([200, 200, 200, 200, 1, 1], float); H2 = H.copy(); H2[:, :6] = H[:, :6]/sc
    hs = HalfspaceIntersection(H2, ip*sc)
    return ConvexHull(hs.intersections, qhull_options="Q12").volume/np.prod(sc)
VOL = {D: volume(CL[D][1]) for D in INDICES}
def count_hist(E, Bmax):
    V = vertices(E); R, P = cand_rows(V, E, Bmax); mn = P.min(1); hist = {}
    for i0 in range(0, len(R), 300):
        Pi = P[i0:i0+300]; mi = mn[i0:i0+300]
        S = (Pi[:, None, :]+P[None, :, :]).max(2)-mi[:, None]-mn[None, :]
        dets = R[i0:i0+300, None, 0]*R[None, :, 1]-R[i0:i0+300, None, 1]*R[None, :, 0]
        m = (dets != 0) & (S <= Bmax); vals, c_ = np.unique(S[m], return_counts=True)
        for v, k in zip(vals, c_): hist[int(v)] = hist.get(int(v), 0)+int(k)
    return hist
H120 = count_hist(CL[120][1], 1000)
Af = lambda B: sum(k*comb(B-b+2, 2) for b, k in H120.items() if b <= B)
ratios = {B: Af(B)/B**6 for B in (79, 160, 320, 640, 1000)}
rec("Y4_leading_constants", abs(VOL[120]-1.7608847539e-7) < 1e-12 and 0.97 < ratios[1000]/VOL[120] < 1.0 and all(ratios[a] < ratios[b] for a, b in [(79,160),(160,320),(320,640),(640,1000)]),
    {"vol(P_c)_(A_B^{(c)}~vol*B^6)": {str(k): v for k, v in VOL.items()}, "sum_over_the_six_classes": sum(VOL.values()),
     "A_B(120)/B^6": {str(k): v for k, v in ratios.items()}, "ratio_B1000_to_limit": ratios[1000]/VOL[120]})

# ------------------------------------------------------------ Y5  P_words versus P_A for the class of index 120
try:
    import numba as nb
    HAVE_NB = True
except ImportError:
    HAVE_NB = False
if HAVE_NB:
    @nb.njit(cache=True)
    def pair_sum(U0, W0, B, lp, t1lo, t1hi, t2lo, t2hi):
        s = 0.0; mx = 0
        for i in range(7):
            if U0[i]+W0[i] > mx: mx = U0[i]+W0[i]
        for t1 in range(t1lo, t1hi+1):
            for t2 in range(t2lo, t2hi+1):
                if mx+t1+t2 > B: continue
                acc = 0.0
                for i in range(7): acc += lp[U0[i]+t1, W0[i]+t2]
                s += math.exp(acc)
        return s
    def lp_table(B):
        lp = np.full((B+1, B+1), -1e300); lf = np.array([lgamma(k+1) for k in range(B+1)])
        for u in range(B+1):
            w = np.arange(0, B-u+1); lp[u, w] = lf[B]-lf[u]-lf[w]-lf[B-u-w]-B*log(3)
        return lp
    E120 = CL[120][1]; V120 = vertices(E120)
    def P_words(B, K=7.0):
        sig = math.sqrt(2*B/9); Wmax = min(B, int(2*K*sig)+1) if K < 1e8 else B
        R, P = cand_rows(V120, E120, Wmax); mn = P.min(1); lp = lp_table(B); total = 0.0
        for i in range(len(R)):
            S = (P[i][None, :]+P).max(1)-mn[i]-mn; dets = R[i, 0]*R[:, 1]-R[i, 1]*R[:, 0]
            for j in np.nonzero((dets != 0) & (S <= B))[0]:
                U0 = (P[i]-mn[i]).astype(np.int64); W0 = (P[j]-mn[j]).astype(np.int64)
                lo1 = max(int(math.floor(B/3-K*sig-U0.min())), 0) if K < 1e8 else 0; hi1 = int(math.ceil(B/3+K*sig-U0.max())) if K < 1e8 else B
                lo2 = max(int(math.floor(B/3-K*sig-W0.min())), 0) if K < 1e8 else 0; hi2 = int(math.ceil(B/3+K*sig-W0.max())) if K < 1e8 else B
                if hi1 < lo1 or hi2 < lo2: continue
                total += pair_sum(U0, W0, B, lp, lo1, hi1, lo2, hi2)
        return math.factorial(7)*total
    PA120 = lambda B: Af(B)/comb(comb(B+2, 2), 7)
    ref = {B: (P_words(B, K=1e9), P_words(B, K=7.0)) for B in (79, 100, 150)}
    prune_ok = all(abs(a-b) < 1e-5*a for a, b in ref.values())
    k9 = (P_words(232, K=9.0), P_words(232, K=7.0))
    prune_ok &= abs(k9[0]-k9[1]) < 1e-6*k9[0]
    w79 = P_words(79)
    ratio = {B: P_words(B)/PA120(B) for B in range(224, 240)}
    Bx = min(B for B in ratio if ratio[B] > 1)
    peak = {B: P_words(B) for B in (400, 600, 800, 1000, 1200, 1600, 2400, 3200)+((4800, 6400) if "--long" in sys.argv else ())}
    b4 = {B: peak[B]*B**4 for B in peak if B >= 1600}
    rec("Y5_crossover_class_120", prune_ok and abs(log(w79)/log(10)+35.31) < 0.02 and Bx == 232 and all(ratio[B] < 1 for B in ratio if B < Bx),
        {"pruned_window_agrees_with_unpruned_sum_at_B=79,100,150": {str(k): list(v) for k, v in ref.items()}, "K9_vs_K7_at_232": k9,
         "log10_P_words(79)_(v007_gave_-35.31)": log(w79)/log(10), "first_B_with_P_words>P_A_within_the_class_of_index_120": Bx,
         "ratio_P_words_over_P_A": {str(k): v for k, v in ratio.items()}, "P_words_class_120": {str(k): v for k, v in peak.items()},
         "B^4*P_words": {str(k): v for k, v in b4.items()}, "scope": "class of index 120 only; for B>79 the classification of heptagons of index >1785 is not available, so P_A of all classes is not known"})
else:
    rec("Y5_crossover_class_120", False, {"reason": "numba not installed"}, status="SKIP")

# ------------------------------------------------------------ Y6  Dirichlet estimates
def lw1(k, L, al): return lgamma(L+1)-sum(lgamma(x+1) for x in k)+lgamma(3*al)-lgamma(L+3*al)+sum(lgamma(x+al)-lgamma(al) for x in k)
rng_ = {}
for al in (0.25, 0.5, 2.0, 5.0):
    mn_, mx_ = 1e300, 0.0
    for L in (20, 50, 100, 200):
        Mx = comb(L+2, 2)
        for k1 in range(0, L+1, max(1, L//30)):
            for k2 in range(0, L-k1+1, max(1, L//30)):
                k = (k1, k2, L-k1-k2); r = exp(lw1(k, L, al))*Mx/math.prod(((x+1)/L)**(al-1) for x in k); mn_ = min(mn_, r); mx_ = max(mx_, r)
    rng_[al] = (mn_, mx_)
holder_ok = True; sums = {}
for L in (10, 40, 160, 640):
    s1 = sum(1.0/((k1+1)*(k2+1)*(L-k1-k2+1)) for k1 in range(L+1) for k2 in range(L-k1+1))
    Hn = sum(1.0/j for j in range(1, L+2)); holder_ok &= s1 <= 9/L*Hn**2
    ER2 = sum(exp(2*lw1((k1, k2, L-k1-k2), L, 0.5))*comb(L+2, 2) for k1 in range(L+1) for k2 in range(L-k1+1))
    sums[L] = {"sum_1/prod(k_i+1)": s1, "bound_9H^2/L": 9/L*Hn**2, "E_uniform_R^2_alpha_1/2": ER2}
rec("Y6_dirichlet_density_and_holder", holder_ok and all(0 < a and b < 1e12 for a, b in rng_.values()),
    {"R_alpha/prod((k_i+1)/L)^(alpha-1)_min_max_over_grid": {str(k): v for k, v in rng_.items()}, "lattice_sum_bound_and_E_R^2": {str(k): v for k, v in sums.items()},
     "exponents": "P_alpha <= C B^{-8 alpha} (log B)^{14-12 alpha} for alpha<1; = Theta(B^{-8}) up to log^2 for alpha>=1; Jeffreys: (log B)^8 B^{-4}"})

# ------------------------------------------------------------ Y7  torsion orbit law and symmetry
def ops(qv):
    bb = qv+1; kk = qv**2+3*qv+1; C3 = 4*qv*bb**2; C2 = kk**2+4*qv*bb; C1 = 2*kk*bb
    def add(P1, P2):
        if P1 is None: return P2
        if P2 is None: return P1
        if P1[0] == P2[0]:
            if P1[1] != P2[1] or P1[1] == 0: return None
            l = (3*C3*P1[0]**2+2*C2*P1[0]+C1)/(2*P1[1])
        else: l = (P2[1]-P1[1])/(P2[0]-P1[0])
        x3 = (l*l-C2)/C3-P1[0]-P2[0]
        return (x3, -(l*(x3-P1[0])+P1[1]))
    neg = lambda P: None if P is None else (P[0], -P[1])
    def mul(P, n):
        if n < 0: P, n = neg(P), -n
        out = None; acc = P
        while n:
            if n & 1: out = add(out, acc)
            acc = add(acc, acc); n >>= 1
        return out
    return add, neg, mul
qq = F(8, 5); add, neg, mul = ops(qq); a27 = 27040
to = lambda P: (F(P[0])/a27, F(P[1])/(a27*25))
G1 = to((-18200, 1266200)); G2 = to((-6760, 534040)); T = (F(0), qq+1)
viol = 0
for n1, n2 in itertools.product(range(-5, 6), range(-5, 6)):
    base = add(mul(G1, n1), mul(G2, n2))
    pos = [k for k in range(7) if (lambda P: P is not None and P[0] > 0)(add(base, mul(T, k)))]
    viol += len(pos) != (0 if (n1, n2) == (0, 0) else 2)
def point_from(p, q):
    z = p*q; D = ((z-1)*(p+q+z)+2*z)**2-4*z; rn, rd = isqrt(D.numerator), isqrt(D.denominator); assert rn*rn == D.numerator and rd*rd == D.denominator
    X = 1/(z-1); return X, q*X*X*F(rn, rd)
tests = [(F(10,7),F(8,5)),(F(10,11),F(11,9)),(F(12,5),F(16,9)),(F(7,6),F(15,4)),(F(20,3),F(24,13))]
for D in (120, 385, 1785):
    c_ = CL[D][0]; tests += [(c_[i], c_[(i+1) % 7]) for i in range(7)]
cnts = set(); refl = 0
for p, q in tests:
    add_, neg_, mul_ = ops(q); T_ = (F(0), q+1); Q = point_from(p, q)
    cnts.add(sum(1 for k in range(7) if (lambda P: P is not None and P[0] > 0)(add_(Q, mul_(T_, k)))))
    TQ = add_(T_, neg_(Q)); refl += (TQ[0] == Q[0])           # reflection symmetry would need x(T-Q) = x(Q)
from mpmath import mp, mpf, sqrt as msqrt, exp as mexp
mp.dps = 60; rr = random.Random(5); mc = Counter()
for _ in range(500):
    q = mexp(mpf(rr.uniform(-4, 4))); bb = q+1; kk = q*q+3*q+1; C3 = 4*q*bb*bb; C2 = kk*kk+4*q*bb; C1 = 2*kk*bb; C0 = bb*bb
    def addm(P1, P2):
        if P1 is None: return P2
        if P2 is None: return P1
        if abs(P1[0]-P2[0]) < mpf(10)**-40*max(1, abs(P1[0])):
            if abs(P1[1]+P2[1]) < mpf(10)**-30*max(1, abs(P1[1])): return None
            l = (3*C3*P1[0]**2+2*C2*P1[0]+C1)/(2*P1[1])
        else: l = (P2[1]-P1[1])/(P2[0]-P1[0])
        x3 = (l*l-C2)/C3-P1[0]-P2[0]; return (x3, -(l*(x3-P1[0])+P1[1]))
    X0 = mexp(mpf(rr.uniform(-5, 5))); R0 = (X0, msqrt(C3*X0**3+C2*X0**2+C1*X0+C0)); Tm = (mpf(0), bb)
    m = rr.randrange(2, 40); Q = None
    for _ in range(m): Q = addm(Q, R0)                      # a generic point m*R0 of the identity component (X of either sign)
    P = Q; c_ = 0
    for k in range(7):
        if P is not None and P[0] > 0: c_ += 1
        P = addm(P, Tm)
    mc[c_] += 1
rec("Y7_torsion_orbit_law", viol == 0 and cnts == {2} and set(mc) == {2} and refl == 0,
    {"q=8/5_cosets_(n1,n2)_checked_exactly": 121, "violations": viol, "exact_(p,q)_points_checked": len(tests), "counts_of_X>0_per_coset": sorted(cnts),
     "mpmath_60_digits_random_q_and_points_m*R0_(identity_component)": dict(mc), "points_with_x(T-Q)=x(Q)_(would_mean_a_reflection_symmetry)": refl,
     "proof": "{X>0} u {+-T} is an arc of the identity circle containing O; the only torsion points on it are O, +-T; hence its Haar length is 2/7; a coset of <T> has spacing 1/7"})

# ------------------------------------------------------------ Y8  multiplicative nesting criterion (T56)
def edges_ccw(S):
    h = ccw(S); return h, [(h[(i+1) % 7][0]-h[i][0], h[(i+1) % 7][1]-h[i][1]) for i in range(7)]
sets120 = {frozenset(tuple(c[i] for i in s) for c in BASE) for s in itertools.permutations(range(3))}
mult = lambda c: F(4)**c[0]*F(16, 3)**c[1]*F(36, 5)**c[2]
crit_ok = True; neg_ok = False; ncase = 0
for S in sets120:
    h, e = edges_ccw(S); Rm = [mult(c) for c in sorted(S, key=lambda c: h.index((c[1], c[2])))]
    U = [Rm[(i+1) % 7]/Rm[i] for i in range(7)]
    for i in range(7):
        a = F(e[i-1][0]*e[(i+1) % 7][1]-e[i-1][1]*e[(i+1) % 7][0], e[i][0]*e[(i+1) % 7][1]-e[i][1]*e[(i+1) % 7][0]); r, s = a.numerator, a.denominator
        crit_ok &= (a > 0 and (U[i-1]*U[(i+1) % 7])**s == U[i]**r); ncase += 1
hC, eC = edges_ccw(CTRL); RmC = [mult(c) for c in sorted(CTRL, key=lambda c: hC.index((c[1], c[2])))]; UC = [RmC[(i+1) % 7]/RmC[i] for i in range(7)]
# the relation with a_i = e_{i-1}^e_{i+1}/e_i^e_{i+1} holds for every convex heptagon (it is just the 3-term relation); what the bounded-curvature criterion adds is that the SAME a_i
# makes e_{i-1}+e_{i+1}=a_i e_i: for the control this fails because the two wedge ratios differ
asym = sum(1 for i in range(7) if F(eC[i-1][0]*eC[i][1]-eC[i-1][1]*eC[i][0]) != F(eC[i][0]*eC[(i+1) % 7][1]-eC[i][1]*eC[(i+1) % 7][0]))
th = 4*math.pi/9; a9 = 2*math.cos(th); st = [(math.cos(th*k), math.sin(th*k)) for k in range(9)]
ed9 = [(st[(k+1) % 9][0]-st[k][0], st[(k+1) % 9][1]-st[k][1]) for k in range(9)]
rel9 = all(abs(ed9[k-1][0]+ed9[(k+1) % 9][0]-a9*ed9[k][0]) < 1e-12 and abs(ed9[k-1][1]+ed9[(k+1) % 9][1]-a9*ed9[k][1]) < 1e-12 for k in range(9))
rec("Y8_multiplicative_criterion", crit_ok and ncase == 42 and asym > 0 and a9 > 0 and rel9,
    {"six_alphabets_x_7_relations_(U_{i-1}U_{i+1})^s=U_i^r_hold_exactly": ncase, "control_has_unequal_corner_determinants_at_positions": asym,
     "n=9_star_polygon_{9/2}_satisfies_the_same_positive_recurrence_with_a=2cos(4pi/9)": a9, "recurrence_verified": rel9,
     "convexity_proof": "sum of the 2-step turning angles = 2*(total turning) = 4 pi k < n pi, so k <= 1 for n <= 8"})

# ------------------------------------------------------------ Y9  does arithmetic admissibility select curvature inside the matched-profile class?
def src(S): return (max(max(0, c[1]-2*c[2]) for c in S), max(c[2] for c in S))
size = lambda s: s[0]*log(3)+s[1]*log(5)
allS = []
for combo in itertools.product(*choices):
    S = [c for g in combo for c in g]; h = hull7(S)
    allS.append((src(S), h is not None, h is not None and len(set(corner_dets(h))) == 1))
cv = sorted([t for t in allS if t[1]], key=lambda t: size(t[0]))
ranks = [sum(1 for u in cv if size(u[0]) < size(t[0]))+1 for t in cv if t[2]]
srcs = np.array([t[0] for t in allS]); isb = np.array([t[2] for t in allS]); isc = np.array([t[1] for t in allS]); best = (0, None)
for N3 in range(0, 121, 4):
    for N5 in range(0, 121, 4):
        ok = (srcs[:, 0] <= N3) & (srcs[:, 1] <= N5); n_c = int((ok & isc).sum())
        if n_c >= 30 and (ok & isb).sum()/n_c > best[0]: best = ((ok & isb).sum()/n_c, (N3, N5, int((ok & isb).sum()), n_c))
rec("Y9_source_admissibility_vs_curvature", len(allS) == 116640 and len(ranks) == 6,
    {"least_sources_of_the_6_bounded_sets_(h3,h5)": sorted(t[0] for t in allS if t[2]), "their_ranks_among_the_1776_strictly_convex_profile_matched_sets_by_source_size": sorted(ranks),
     "best_bounded_fraction_under_a_source_cap_(cap_grid_step_4,_at_least_30_convex_sets_admissible)": [float(best[0]), best[1]], "baseline_fraction": 6/1776})

json.dump(RES, open(os.path.join(HERE, "asci_i_v008_verification.json"), "w"), indent=1, default=str)
bad = [k for k, v in RES.items() if v["status"] == "FAIL"]
print("ALL PASS" if not bad else f"FAILED: {bad}", "(", sum(v["status"] == "PASS" for v in RES.values()), "PASS,", sum(v["status"] == "SKIP" for v in RES.values()), "SKIP )")
