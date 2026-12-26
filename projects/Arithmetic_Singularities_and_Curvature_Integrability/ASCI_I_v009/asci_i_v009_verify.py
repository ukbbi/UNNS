#!/usr/bin/env python3
"""ASCI-I v009 verification.   python3 asci_i_v009_verify.py [--fast]
Needs numpy, scipy, sympy, numba.  Reads logs/sol_<D>.txt (outputs of the exhaustive searches of v007, mode 2).
Writes asci_i_v009_verification.json.  Runtime of the default run: about 4 minutes (--fast skips the Monte Carlo and B=3200 sums)."""
import sys, os, json, math, itertools, random, time
from math import comb, lgamma, log, exp, gcd, isqrt
from fractions import Fraction as F
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from asci_i_v009_lib import *
FAST = "--fast" in sys.argv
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
def ccw(S):
    pts = [(c[1], c[2]) for c in S]; cx = sum(p[0] for p in pts)/7; cy = sum(p[1] for p in pts)/7
    return sorted(pts, key=lambda p: math.atan2(p[1]-cy, p[0]-cx))
def comp_sets(B, D):
    c, E = CL[D]; V = vertices(E); R, P = cand_rows(V, E, B); out = set()
    for i in range(len(R)):
        S = (P[i][None, :]+P).max(1)-P[i].min()-P.min(1); dets = R[i, 0]*R[:, 1]-R[i, 1]*R[:, 0]
        for j in np.nonzero((dets != 0) & (S <= B))[0]:
            ua = P[i]; wb = P[j]; t1 = -ua.min(); t2 = -wb.min(); Bab = int(S[j])
            for s1 in range(B-Bab+1):
                for s2 in range(B-Bab-s1+1):
                    out.add(frozenset((int(B-(u+t1+s1)-(w+t2+s2)), int(u+t1+s1), int(w+t2+s2)) for u, w in zip(ua, wb)))
    return out
def count_hist(E, Bmax):
    V = vertices(E); R, P = cand_rows(V, E, Bmax); mn = P.min(1); hist = {}
    for i0 in range(0, len(R), 300):
        Pi = P[i0:i0+300]; mi = mn[i0:i0+300]
        S = (Pi[:, None, :]+P[None, :, :]).max(2)-mi[:, None]-mn[None, :]
        dets = R[i0:i0+300, None, 0]*R[None, :, 1]-R[i0:i0+300, None, 1]*R[None, :, 0]
        m = (dets != 0) & (S <= Bmax); vals, c_ = np.unique(S[m], return_counts=True)
        for v, k in zip(vals, c_): hist[int(v)] = hist.get(int(v), 0)+int(k)
    return hist

# ------------------------------------------------------------ Z1  uniform height bound (T58)
SETS60 = comp_sets(60, 120); ok_div = True; ok_w = True; checked = 0
for S in SETS60:
    h = ccw(S); e = [(h[(i+1) % 7][0]-h[i][0], h[(i+1) % 7][1]-h[i][1]) for i in range(7)]
    Dl = e[0][0]*e[1][1]-e[0][1]*e[1][0]
    for i in range(7):
        a = F(e[i-1][0]*e[(i+1) % 7][1]-e[i-1][1]*e[(i+1) % 7][0], Dl); u, g_ = a.numerator, a.denominator
        ok_div &= e[i][0] % g_ == 0 and e[i][1] % g_ == 0
        w = (e[i][0]//g_, e[i][1]//g_); Hh = max(u, g_); ok_w &= max(abs(w[0]), abs(w[1])) <= 2*60/Hh; checked += 1
def Hgt(x): return max(x.numerator, x.denominator)
best_mark = {}
for D in INDICES:
    a = CL[D][0]; best_mark[D] = min((Hgt(a[i])*Hgt(a[(i+1) % 7]))**2 for i in range(7))
HIST = {D: count_hist(CL[D][1], 300 if D != 120 else 1000) for D in INDICES}
Cunif = 2500; tab = {}; bound_ok = True
for D in INDICES:
    Bs = (100, 200, 300) if D != 120 else (100, 300, 1000)
    for B in Bs:
        A = sum(k*comb(B-b+2, 2) for b, k in HIST[D].items() if b <= B); bd = Cunif*B**6/best_mark[D]
        tab[f"{D}@{B}"] = [A, bd, A/bd]; bound_ok &= A <= bd
rec("Z1_uniform_height_bound", len(SETS60) == 1572 and ok_div and ok_w and bound_ok,
    {"alphabets_B60": len(SETS60), "edge_divisible_by_denominator_of_a_i_(all_7_edges_all_alphabets)": ok_div, "primitive_part_bounded_by_2B/H(a_i)": ok_w, "edges_checked": checked,
     "best_marking_(H(p)H(q))^2": {str(k): v for k, v in best_mark.items()}, "A_B^(c),_bound_2500B^6/(H(p)H(q))^2,_ratio": tab})

# ------------------------------------------------------------ Z2  the rationality polynomial and the local density of the sieve (T59)
import sympy as sp
ps, qs = sp.symbols("p q")
lam_ = qs*(ps+1)/(ps*(qs+1)); A_ = lam_*(ps*qs-1); B_ = 1-A_-ps*lam_; Dsym = sp.factor(sp.together(B_**2+4*A_))
Fp = ps**3*qs**3+2*ps**3*qs**2+ps**3*qs+2*ps**2*qs**3+5*ps**2*qs**2+2*ps**2*qs-ps**2+ps*qs**3+2*ps*qs**2+2*ps*qs-qs**2
Gp = sp.expand((ps*qs-1)*Fp)
f1 = sp.simplify(Dsym-Gp/(ps**2*(qs+1)**2)) == 0
sw = sp.factor(sp.simplify(Dsym/Dsym.subs({ps: qs, qs: ps}, simultaneous=True)))
disc = sp.factor(sp.discriminant(Gp, ps)); lead = sp.factor(sp.Poly(Gp, ps).LC()); cst = sp.factor(Gp.subs(ps, 0))
Gt = sp.Poly(Gp, ps); coeffs = [sp.Poly(c, qs) for c in Gt.all_coeffs()]
def dens(l, qv):
    cs = [int(c.eval(qv)) % l for c in coeffs]; sq = {(x*x) % l for x in range(l)}; cnt = 0
    for x in range(l):
        val = ((((cs[0]*x+cs[1])*x+cs[2])*x+cs[3])*x+cs[4]) % l
        cnt += val in sq
    cnt += cs[0] % l in sq
    return cnt/(l+1)
random.seed(1); dens_tab = {}; dens_ok = True
for l in (53, 97, 193, 389, 769, 1543):
    ds = []
    for qv in random.sample(range(1, l), min(l-1, 120)):
        if (qv*(qv+1)*(qv**3+8*qv**2+5*qv-1)) % l == 0: continue
        ds.append(dens(l, qv))
    bound = 0.5+(math.sqrt(l)+4)/(l+1); dens_tab[l] = [min(ds), max(ds), sum(ds)/len(ds), bound]; dens_ok &= max(ds) <= bound
rec("Z2_rationality_polynomial_and_local_densities", f1 and sw == (qs**2*(ps+1)**2/(ps**2*(qs+1)**2)) and sp.simplify(disc+256*qs**7*(qs+1)**7*(qs**3+8*qs**2+5*qs-1)) == 0 and dens_ok
    and sp.simplify(lead-qs**2*(qs+1)**2) == 0,
    {"D(p,q)": str(Dsym), "D(p,q)/D(q,p)": str(sw), "disc_p(G)": str(disc), "leading_coefficient": str(lead), "constant_term": str(cst),
     "densities_[min,max,mean,Hasse_bound]": {str(k): v for k, v in dens_tab.items()}})

# admissible pairs by brute force (necessary condition: G square, pq>1) up to height 45: partial sums of 1/(H(p)H(q))^2 by dyadic shell
def rationals(T): return [(u, g_) for u in range(1, T+1) for g_ in range(1, T+1) if gcd(u, g_) == 1]
T = 45; R_ = rationals(T); pairs = []
for (u, g_) in R_:
    for (v, h) in R_:
        if u*v <= g_*h: continue
        pv, qv = F(u, g_), F(v, h)
        val = (pv*qv-1)*(pv**3*qv**3+2*pv**3*qv**2+pv**3*qv+2*pv**2*qv**3+5*pv**2*qv**2+2*pv**2*qv-pv**2+pv*qv**3+2*pv*qv**2+2*pv*qv-qv**2)
        n_, d_ = val.numerator, val.denominator
        if n_ > 0 and isqrt(n_)**2 == n_ and isqrt(d_)**2 == d_: pairs.append((pv, qv))
shell = Counter(); wsum = Counter()
for pv, qv in pairs:
    m = max(Hgt(pv), Hgt(qv)).bit_length(); shell[m] += 1; wsum[m] += 1.0/(Hgt(pv)*Hgt(qv))**2
tot_all = {}
for m in sorted(shell):
    npair = sum(1 for (u, g_) in R_ if max(u, g_).bit_length() <= m)
rec("Z2b_admissible_pairs_small_heights", len(pairs) > 0,
    {"height_bound": T, "pairs_with_G_square_and_pq>1": len(pairs), "shell_by_bit_length_of_larger_height_[count,sum_of_1/(HH)^2]": {str(k): [shell[k], wsum[k]] for k in sorted(shell)},
     "total_partial_sum": sum(wsum.values()), "note": "only the necessary condition (D(p,q) a rational square, pq>1) is tested; strict convexity of the completion is not tested"})

# ------------------------------------------------------------ Z3  Gaussian leading constants (T61)
import sympy as sp2
def detG(V):
    G = sp.zeros(3, 3)
    for (x, y) in V:
        v = sp.Matrix([x, y, 1]); G += v*v.T
    return int(G.det())
claims = {120: 4597157, 240: 340028581, 385: 248441508, 840: 188549544, 1680: 1844878728, 1785: 994181188}
dG = {D: detG(vertices(CL[D][1])) for D in INDICES}
CW = {D: math.factorial(7)*729/((2*math.pi)**4*dG[D]) for D in INDICES}
def heptagon_edges(pv, qv):
    lam = qv*(pv+1)/(pv*(qv+1)); A = lam*(pv*qv-1); Bq = 1-A-pv*lam; dq = Bq*Bq+4*A; rn, rm = isqrt(dq.numerator), isqrt(dq.denominator)
    S_ = (-Bq+F(rn, rm))/(2*A); T_ = lam*S_; s_, t_ = S_-1, T_-1
    return [(F(1), F(0)), (F(0), F(1)), (F(-1), qv), (-s_, s_*qv-1), (S_-pv*T_, T_-qv*S_), (t_*pv-1, -t_), (pv, F(-1))]
big = {5544: (F(10, 11), F(11, 9)), 6300: (F(12, 5), F(16, 9)), 6552: (F(7, 6), F(15, 4)), 20202: (F(20, 3), F(24, 13))}
for N, (pv, qv) in big.items():
    E, I = L_coordinates(heptagon_edges(pv, qv)); assert I == N; dG[N] = detG(vertices(E)); CW[N] = math.factorial(7)*729/((2*math.pi)**4*dG[N])
def reduced_V(D):
    V = np.array(vertices(CL[D][1]), dtype=np.int64); S = np.cov(V.T, bias=True)*7; c1 = np.array([1, 0]); c2 = np.array([0, 1]); q = lambda a, b: float(a@S@b)
    while True:
        if q(c1, c1) > q(c2, c2): c1, c2 = c2, c1
        mu = round(q(c1, c2)/q(c1, c1))
        if mu == 0: break
        c2 = c2-mu*c1
    V2 = V@np.stack([c1, c2], axis=1); return V2-np.rint(V2.mean(0)).astype(np.int64)
import numba as nb
@nb.njit(cache=True)
def enum_exact(V, B, lo, hi, lf):
    tot = 0.0
    for a1 in range(lo[0], hi[0]+1):
        for a2 in range(lo[1], hi[1]+1):
            for b1 in range(lo[3], hi[3]+1):
                for b2 in range(lo[4], hi[4]+1):
                    if a1*b2-a2*b1 == 0: continue
                    U = np.empty(7, np.int64); W = np.empty(7, np.int64)
                    for i in range(7):
                        U[i] = a1*V[i, 0]+a2*V[i, 1]; W[i] = b1*V[i, 0]+b2*V[i, 1]
                    t1lo = max(lo[2], -U.min()); t1hi = min(hi[2], B-U.max()); t2lo = max(lo[5], -W.min()); t2hi = min(hi[5], B-W.max())
                    for t1 in range(t1lo, t1hi+1):
                        for t2 in range(t2lo, t2hi+1):
                            acc = 0.0; ok = True
                            for i in range(7):
                                n3 = U[i]+t1; n5 = W[i]+t2; n1 = B-n3-n5
                                if n1 < 0 or n3 < 0 or n5 < 0: ok = False; break
                                acc += lf[B]-lf[n1]-lf[n3]-lf[n5]
                            if ok: tot += math.exp(acc-7*B*math.log(3))
    return tot
@nb.njit(cache=True)
def enum_gauss(lo, hi, Hm, mu):
    tot = 0.0; z = np.empty(6)
    for a1 in range(lo[0], hi[0]+1):
        for a2 in range(lo[1], hi[1]+1):
            for t1 in range(lo[2], hi[2]+1):
                for b1 in range(lo[3], hi[3]+1):
                    for b2 in range(lo[4], hi[4]+1):
                        for t2 in range(lo[5], hi[5]+1):
                            if a1*b2-a2*b1 == 0: continue
                            z[0] = a1-mu[0]; z[1] = a2-mu[1]; z[2] = t1-mu[2]; z[3] = b1-mu[3]; z[4] = b2-mu[4]; z[5] = t2-mu[5]; q = 0.0
                            for i in range(6):
                                for j in range(6): q += z[i]*Hm[i, j]*z[j]
                            tot += math.exp(-0.5*q)
    return tot
def Hmat(Vr, B):
    Vt = np.hstack([Vr.astype(float), np.ones((7, 1))]); G = Vt.T@Vt; return (3.0/B)*np.kron(np.array([[2, 1], [1, 2]], float), G), G
def lattice_sums(B, K=7.0):
    Vr = reduced_V(120); H, G = Hmat(Vr, B); sd = np.sqrt(np.diag(np.linalg.inv(H))); mu = np.array([0, 0, B/3, 0, 0, B/3.0])
    lo = np.floor(mu-K*sd).astype(np.int64); hi = np.ceil(mu+K*sd).astype(np.int64); lf = np.array([lgamma(k+1) for k in range(B+1)])
    ex = math.factorial(7)*enum_exact(Vr.astype(np.int64), B, lo, hi, lf)
    gs = math.factorial(7)*(math.sqrt(27)/(2*math.pi*B))**7*enum_gauss(lo, hi, H, mu)
    return ex*B**4, gs*B**4
def mc(B, N=400000, seed=1):
    from scipy.special import gammaln
    Vr = reduced_V(120).astype(float); H, G = Hmat(Vr, B); mu = np.array([0, 0, B/3, 0, 0, B/3.0]); L = np.linalg.cholesky(np.linalg.inv(H)); rng = np.random.default_rng(seed); sld = np.linalg.slogdet(H)[1]; ws = []
    for _ in range(N//100000):
        z = mu+rng.standard_normal((100000, 6))@L.T; zi = np.rint(z); dz = zi-mu
        logpdf = -0.5*np.einsum("ij,jk,ik->i", dz, H, dz)+0.5*sld-3*math.log(2*math.pi)
        a = zi[:, 0:2]; t1 = zi[:, 2]; b = zi[:, 3:5]; t2 = zi[:, 5]; n3 = a@Vr.T+t1[:, None]; n5 = b@Vr.T+t2[:, None]; n1 = B-n3-n5
        ok = (n3 >= 0).all(1) & (n5 >= 0).all(1) & (n1 >= 0).all(1) & ((a[:, 0]*b[:, 1]-a[:, 1]*b[:, 0]) != 0)
        c1 = np.where(ok[:, None], n1, 1.0); c3 = np.where(ok[:, None], n3, 1.0); c5 = np.where(ok[:, None], n5, 1.0)
        lp = (gammaln(B+1)-gammaln(c1+1)-gammaln(c3+1)-gammaln(c5+1)-B*math.log(3)).sum(1)
        ws.append(np.where(ok, np.exp(np.minimum(lp-logpdf, 700)), 0.0))
    w = np.concatenate(ws); f = math.factorial(7)*B**4; return w.mean()*f, w.std()/math.sqrt(len(w))*f
sum6 = sum(CW[D] for D in INDICES); sum10 = sum(CW.values()); info3 = {"det_G": {str(k): v for k, v in dG.items()}, "C_W(c)": {str(k): v for k, v in CW.items()}, "sum_of_six": sum6, "sum_of_ten": sum10}
ok3 = all(dG[D] == claims[D] for D in INDICES) and abs(sum10-5.45688e-4) < 5e-9
ls = {}
for B in ((1600,) if FAST else (1600, 3200)):
    ex, gs = lattice_sums(B); ls[B] = [ex, gs, ex/gs]; ok3 &= abs(ex/gs-1) < 2e-3
info3["B^4*P_words_class_120:_exact_multinomial_lattice_sum,_Gaussian_lattice_sum,_ratio"] = {str(k): v for k, v in ls.items()}
if not FAST:
    mcr = {}
    for B in (10**6, 10**7):
        m_, s_ = mc(B); mcr[B] = [m_, s_, m_/CW[120]]; ok3 &= abs(m_/CW[120]-1) < 0.02
    info3["Monte_Carlo_importance_sampling_B^4*P_words_class_120_[value,se,ratio_to_C_W]"] = {str(k): v for k, v in mcr.items()}
rec("Z3_gaussian_leading_constants", ok3, info3)

# ------------------------------------------------------------ Z4  corner-localised Dirichlet lower bound (T62)
def lw_dm(k, B, al): return lgamma(B+1)-sum(lgamma(x+1) for x in k)+lgamma(3*al)-lgamma(B+3*al)+sum(lgamma(x+al)-lgamma(al) for x in k)
Vr = reduced_V(120); Vc = Vr-Vr.min(0)+np.array([1, 1]); corner_ok = True; slopes = {}; lim = {}
for al in (0.25, 0.4, 0.5, 4/7, 0.7, 1.0):
    vals = {}
    for B in (10**4, 10**5, 10**6):
        s = sum(lw_dm((B-int(x)-int(y), int(x), int(y)), B, al) for x, y in Vc); vals[B] = s+math.log(math.factorial(7))
    sl1 = (vals[10**5]-vals[10**4])/math.log(10); sl2 = (vals[10**6]-vals[10**5])/math.log(10); slopes[al] = [sl1, sl2, -14*al]; corner_ok &= abs(sl2+14*al) < 0.05
    lim[al] = lw_dm((10**6-5, 2, 3), 10**6, al)+2*al*log(10**6)
rec("Z4_corner_dirichlet_lower_bound", corner_ok,
    {"log_P_corner(B)=log(7!*prod w_alpha) slopes_in_log10B_[10^4->10^5,10^5->10^6,-14alpha]": {str(k): v for k, v in slopes.items()},
     "log(w_alpha(B-5,2,3)*B^(2alpha))_at_B=1e6 (finite limit)": {str(k): v for k, v in lim.items()}, "heptagon": "class 120, reduced basis, translated into the corner (n3,n5) in [1,~60]"})

# ------------------------------------------------------------ Z5  integral nine-block counterexample (T65)
e9 = [(70, 0), (-49, 84), (-84, 24), (0, -70), (84, -35), (24, 60), (-70, 70), (-35, -49), (60, -84)]; n9 = 9; d9 = lambda a, b: a[0]*b[1]-a[1]*b[0]
V9 = [(0, 0)]
for x in e9[:-1]: V9.append((V9[-1][0]+x[0], V9[-1][1]+x[1]))
cons = [d9(e9[i], e9[(i+1) % n9]) for i in range(n9)]; skip = [d9(e9[i-1], e9[(i+1) % n9]) for i in range(n9)]
ang = [(math.atan2(e9[(i+1) % n9][1], e9[(i+1) % n9][0])-math.atan2(e9[i][1], e9[i][0])+math.pi) % (2*math.pi)-math.pi for i in range(n9)]
col = [t for t in itertools.combinations(range(n9), 3) if d9((V9[t[1]][0]-V9[t[0]][0], V9[t[1]][1]-V9[t[0]][1]), (V9[t[2]][0]-V9[t[0]][0], V9[t[2]][1]-V9[t[0]][1])) == 0]
pts = sorted(set(V9)); cr = lambda o, a, b: (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]); lo9 = []
for pt in pts:
    while len(lo9) >= 2 and cr(lo9[-2], lo9[-1], pt) <= 0: lo9.pop()
    lo9.append(pt)
up9 = []
for pt in reversed(pts):
    while len(up9) >= 2 and cr(up9[-2], up9[-1], pt) <= 0: up9.pop()
    up9.append(pt)
hull9 = lo9[:-1]+up9[:-1]; a9 = [F(skip[i], cons[i]) for i in range(n9)]
rec("Z5_integral_nine_block_example", sum(x for x, _ in e9) == 0 and sum(y for _, y in e9) == 0 and set(cons) == {5880} and skip == [924, 1680, 3430]*3 and round(sum(ang)/(2*math.pi)) == 2 and not col and len(hull9) == 6,
    {"consecutive_dets": sorted(set(cons)), "skip_dets": skip[:3], "a_i": [str(x) for x in a9[:3]], "winding_number": sum(ang)/(2*math.pi), "collinear_triples": len(col), "vertices": V9,
     "convex_hull_of_the_nine_vertices_has_vertices": len(hull9), "meaning": "three of the nine vertices are interior to the hull, so no ordering of them is a strictly convex nonagon"})

# ------------------------------------------------------------ Z6  endpoint distinguishability (T63, T64) with controls and replication
def occ(L, n=7):
    out = []
    def rr(i, left, cur):
        if i == n-1: out.append(cur+[left]); return
        for k in range(left+1): rr(i+1, left-k, cur+[k])
    rr(0, L, []); return np.array(out, dtype=np.int64)
OCC = {L: occ(L) for L in range(2, 13)}
def fcol(S, Lmax=12):
    P = np.array([(c[1], c[2]) for c in S], dtype=np.int64)
    for L in range(2, Lmax+1):
        ends = OCC[L]@P; key = ends[:, 0]*1000003+ends[:, 1]
        if len(np.unique(key)) < len(key): return L
    return Lmax+1
BASE = [(0,6,40),(6,0,40),(26,0,20),(35,6,5),(30,16,0),(14,24,8),(5,21,20)]
def profile_class(S0):
    cnt = Counter(sorted(tuple(sorted(c)) for c in S0)); ch = [list(itertools.combinations(sorted(set(itertools.permutations(t))), m)) for t, m in cnt.items()]; conv = []; n = 0
    for combo in itertools.product(*ch):
        S = [c for g in combo for c in g]; n += 1; h = hull7(S)
        if h is None: continue
        conv.append((S, len(set(corner_dets(h))) == 1))
    return n, conv
n46, conv46 = profile_class(BASE); fc46 = [fcol(S) for S, _ in conv46]
surv = {L: sum(1 for x in fc46 if x > L) for L in range(1, 9)}; bsurv = {L: sum(1 for x, (S, b) in zip(fc46, conv46) if b and x > L) for L in range(1, 9)}
bl = [fcol([tuple(c[i] for i in s) for c in BASE]) for s in itertools.permutations(range(3))]
padk = [fcol([(a+k, b+k, c+k) for a, b, c in BASE]) for k in (1, 2, 3)]
def area2(h): return abs(sum(h[i][0]*h[(i+1) % 7][1]-h[(i+1) % 7][0]*h[i][1] for i in range(7)))
areas = np.array([area2(hull7(S)) for S, _ in conv46], float); bnd = np.array([b for _, b in conv46]); L46 = np.array(fc46)
rank_corr = float(np.corrcoef(np.argsort(np.argsort(areas)), np.argsort(np.argsort(L46)))[0, 1])
BMIN = {120: 46, 240: 114, 385: 105, 840: 127, 1680: 183, 1785: 168}; rep = {}; pvals = []
for D in INDICES:
    sets = comp_sets(BMIN[D], D); S0 = sorted(next(iter(sets))); bL = sorted(set(fcol(S) for S in sets)); n_, cv = profile_class(S0); f = [fcol(S) for S, _ in cv]
    p_ = sum(1 for x in f if x >= max(bL))/len(f); pvals.append(p_)
    rep[D] = {"B": BMIN[D], "alphabets_at_B_min": len(sets), "profile_sets": n_, "strictly_convex": len(cv), "bounded_in_profile": sum(b for _, b in cv), "first_collision_of_the_bounded": bL, "fraction_of_convex_with_first_collision_>=_bounded": p_}
from scipy.stats import chi2
fisher_stat = -2*sum(math.log(p_) for p_ in pvals); fisher_p = float(chi2.sf(fisher_stat, 2*len(pvals)))
rec("Z6_endpoint_distinguishability", n46 == 116640 and len(conv46) == 1776 and surv == {1: 1776, 2: 1770, 3: 1512, 4: 1056, 5: 498, 6: 204, 7: 30, 8: 0} and bsurv[6] == 6 and bsurv[7] == 0
    and set(bl) == {7} and set(padk) == {7} and abs(pvals[0]-204/1776) < 1e-9,
    {"survivors_through_L_(no_collision_at_resolution_L)": surv, "bounded_survivors": bsurv, "first_collision_of_the_six_bounded_(global_S3_images)": bl, "first_collision_after_padding_k=1,2,3": padk,
     "enrichment_at_L=6": (6/204)/(6/1776), "Spearman_(hull_area,first_collision)_at_B=46": rank_corr,
     "fraction_of_convex_sets_with_area>=bounded": float((areas >= areas[bnd][0]).mean()),
     "replication_over_the_six_classes": {str(k): v for k, v in rep.items()}, "one_sided_pvalues": pvals, "Fisher_chi2_(df=12)": fisher_stat, "Fisher_p": fisher_p,
     "reading": "first collision is an affine invariant of the 7-point configuration: the six bounded alphabets of a class are one orbit, so each class is ONE observation"})

json.dump(RES, open(os.path.join(HERE, "asci_i_v009_verification.json"), "w"), indent=1, default=str)
print("ALL PASS" if all(v["status"] == "PASS" for v in RES.values()) else "SOME FAILED", "(", sum(v["status"] == "PASS" for v in RES.values()), "PASS )")
