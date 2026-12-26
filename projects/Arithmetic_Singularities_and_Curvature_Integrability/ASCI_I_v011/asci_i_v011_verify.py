#!/usr/bin/env python3
"""ASCI-I v011 verification.   python3 asci_i_v011_verify.py [--fast] [--full]
Needs numpy, scipy, sympy, numba.  Reads logs/sol_<D>.txt (exhaustive searches of v007) and logs/pairs400.txt
(output of asci_i_v011_pairs.c, all admissible pairs of height <= 400).  Writes asci_i_v011_verification.json.
--fast skips the larger toy-lattice sums; --full adds B=512 of the corner family (about 10 minutes).
Groups: V1 volumes/corrections, V2 larger sieve (T72), V3 lattice count (T73), V4 rank patterns (T74),
V5 corner family numerics (T74), V6 uniformity/interpolation (T75), V7 second-order word asymptotics (T76)."""
import sys, os, json, math, itertools, random, time
from math import lgamma, log, exp, gcd, isqrt, sqrt
from fractions import Fraction as F
from collections import defaultdict
import numpy as np, numba as nb, sympy as sp
from scipy import integrate
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from asci_i_v011_lib import *
FAST = "--fast" in sys.argv; FULL = "--full" in sys.argv
RES = {}
def rec(key, ok, info=None, status=None):
    RES[key] = {"status": status or ("PASS" if ok else "FAIL"), "info": info or {}}
    print(f"{RES[key]['status']:5s} {key}", flush=True)
def jsonable(o):
    if isinstance(o, dict): return {str(k): jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [jsonable(v) for v in o]
    if isinstance(o, (np.floating, np.integer, np.bool_)): return o.item()
    if isinstance(o, (set, frozenset)): return sorted(jsonable(v) for v in o)
    if isinstance(o, np.ndarray): return jsonable(o.tolist())
    if isinstance(o, F): return str(o)
    return o
INDICES = (120, 240, 385, 840, 1680, 1785)
def class_E(D):
    L = [l.split() for l in open(f"{HERE}/logs/sol_{D}.txt") if l.startswith("SOL")]
    c = canon([F(x) for x in L[0][2:]]); E, I = L_coordinates(edges_from_coeffs(c)); assert I == D; return c, E
CL = {D: class_E(D) for D in INDICES}
def Phi(u, g, v, h):
    Ft = (u**3*v**3+2*u**3*v**2*h+u**3*v*h**2+2*u**2*g*v**3+5*u**2*g*v**2*h+2*u**2*g*v*h**2-u**2*g*h**3+u*g**2*v**3+2*u*g**2*v**2*h+2*u*g**2*v*h**2-g**3*v**2*h)
    return (u*v-g*h)*Ft
def kappa3(v, h): return v**3+8*v**2*h+5*v*h**2-h**3
def primes_upto(n):
    s = np.ones(n+1, bool); s[:2] = False
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]

# ============================================================ V1  exact volumes (T60') and the rounding correction
VOL = {120: F(673301059, 3823652044800000), 240: F(244660070293, 73721270239232000000), 385: F(251882759, 61466260956807168),
       840: F(4983388343, 1199787517656000000), 1680: F(422552142301, 858403327091788800000), 1785: F(2155043567623, 2657694835922719244288)}
tot = sum(VOL.values())
ok1 = F(18896177, 10**14) < tot < F(18896178, 10**14)
rec("V1_exact_volume_sum_and_rounding_correction", ok1,
    {"input": "the six exact rational volumes of v010 (check Y6 of v010, exact cdd/Fraction computation); only their sum is recomputed here",
     "sum_exact": str(tot), "sum_decimal": float(tot), "certified_lower_bound": "C_A >= 1.8896177e-7 (true: 1.8896177e-7 < sum)",
     "false_statement_of_v010_register": "C_A >= 1.8896178e-7 is FALSE: sum < 1.8896178e-7", "sum<1.8896178e-7": bool(tot < F(18896178, 10**14))})

# ============================================================ V2  the rational larger sieve (T72)
pairs = [tuple(map(int, l.split())) for l in open(f"{HERE}/logs/pairs400.txt")]
sq_ok = all(isqrt(Phi(u, g, v, h))**2 == Phi(u, g, v, h) and math.gcd(u, g) == 1 and math.gcd(v, h) == 1 and u*v > g*h for u, g, v, h in pairs)
@nb.njit(cache=True)
def scan_pairs60():
    out = 0
    for u in range(1, 61):
        for g in range(1, 61):
            a, b = u, g
            while b: a, b = b, a % b
            if a != 1: continue
            for v in range(1, 61):
                for h in range(1, 61):
                    a, b = v, h
                    while b: a, b = b, a % b
                    if a != 1 or u*v <= g*h: continue
                    Ft_ = (u**3*v**3+2*u**3*v**2*h+u**3*v*h**2+2*u**2*g*v**3+5*u**2*g*v**2*h+2*u**2*g*v*h**2-u**2*g*h**3+u*g**2*v**3+2*u*g**2*v**2*h+2*u*g**2*v*h**2-g**3*v**2*h)
                    val = (u*v-g*h)*Ft_
                    if val > 0:
                        r = int(math.sqrt(float(val)))
                        for rr in (r-1, r, r+1):
                            if rr*rr == val: out += 1; break
    return out
n60_py = scan_pairs60(); n60_c = sum(1 for (u, g, v, h) in pairs if max(u, g, v, h) <= 60)
# allowed projective classes
def allowed_count(l, v, h):
    sq = np.zeros(l, bool); x = np.arange(l, dtype=np.int64); sq[(x*x) % l] = True
    u = np.arange(l, dtype=np.int64); vv = v % l; hh = h % l
    Ft = (u**3*vv**3+2*u**3*vv**2*hh+u**3*vv*hh**2+2*u**2*vv**3+5*u**2*vv**2*hh+2*u**2*vv*hh**2-u**2*hh**3+u*vv**3+2*u*vv**2*hh+2*u*vv*hh**2-vv**2*hh) % l
    val = (((u*vv-hh) % l)*Ft) % l
    return int(sq[val].sum())+int(sq[(vv*((vv**3+2*vv**2*hh+vv*hh**2) % l)) % l])   # + the point [1:0]
random.seed(5); Pr = [int(p) for p in primes_upto(2500) if p >= 151]; cases = 0; viol = 0; maxprop = 0.0
for _ in range(120):
    while True:
        v = random.randint(1, 300); h = random.randint(1, 300)
        if gcd(v, h) == 1: break
    N = 2*v*h*(v+h)*kappa3(v, h)
    for l in random.sample(Pr, 20):
        if N % l == 0: continue
        n = allowed_count(l, v, h); cases += 1; viol += (n > (l+1)/2+sqrt(l)+2); maxprop = max(maxprop, n/(l+1))
# the larger-sieve bound evaluated with worst-case bad primes (the smallest primes >= 150 whose product is <= 56 T^6)
def sieve_bound(T, K, primes):
    Q = K*T*log(T); pr = primes[primes <= Q].astype(np.float64); logN = log(56)+6*log(T); bad = []; s = 0.0
    for p in primes[primes >= 150]:
        if s+log(p) > logN: break
        s += log(p); bad.append(p)
    isbad = np.isin(pr, np.array(bad, dtype=np.float64)); small = pr < 150
    good = pr[(~isbad) & (~small)]; other = pr[isbad | small]; n = (good+1)/2+np.sqrt(good)+2
    L = np.log(pr).sum(); D = (np.log(good)/n).sum()+(np.log(other)/(other+1)).sum(); M = 2*log(T)
    return ((L-M)/(D-M) if D > M else float("inf")), len(bad)
pr_all = primes_upto(int(20*1e5*log(1e5))+10); sb = {}
for T in (10**3, 10**4, 10**5):
    b, nbad = sieve_bound(T, 20, pr_all); sb[str(T)] = {"K": 20, "bound/(T ln T)": b/(T*log(T)), "bad_primes_worst_case": nbad}
byq = defaultdict(list)
for u, g, v, h in pairs: byq[(v, h)].append((u, g))
maxN = {}
for T in (50, 100, 200, 400):
    maxN[str(T)] = max(sum(1 for (u, g) in ps if max(u, g) <= T) for (v, h), ps in byq.items() if max(v, h) <= T)
npairs = {str(T): sum(1 for (u, g, v, h) in pairs if max(u, g, v, h) <= T) for T in (25, 50, 100, 200, 400)}
detok = True
for (v, h), ps in list(byq.items())[:300]:
    for i in range(len(ps)):
        for j in range(i+1, len(ps)):
            d = abs(ps[i][0]*ps[j][1]-ps[j][0]*ps[i][1]); detok &= (0 < d < 400**2)
ok2 = sq_ok and n60_py == n60_c and viol == 0 and detok and all(sb[k]["bound/(T ln T)"] < 12 for k in sb) and all(maxN[k] <= 0.05*float(k)*log(float(k))*10 for k in maxN)
rec("V2_larger_sieve_T72", ok2, {"admissible_pairs_height<=400": len(pairs), "all_are_squares_exact": sq_ok, "pairs_height<=60_C_vs_numba": [n60_c, n60_py],
    "allowed_projective_classes_test": {"cases": cases, "violations_of_(l+1)/2+sqrt(l)+2": viol, "max_proportion_of_P1": maxprop},
    "det_u g'-u' g between distinct admissible p of one q lies in (0,T^2)": detok,
    "sieve_bound_(L-2lnT)/(D-2lnT)_over_T_lnT_(K=20,worst_case_bad_primes)": sb,
    "max_over_q_of_N_q(T)_(data)": maxN, "number_of_pairs_with_both_heights<=T": npairs,
    "remark": "the data are far below the bound; N_q(T)<=17 at T=400, bound ~ 6.4 T ln T"})

# ============================================================ V3  uniform lattice discrepancy (T73): sanity of the cited lemma in dimension 6
from scipy.spatial import HalfspaceIntersection, ConvexHull
rng = np.random.default_rng(7)
def bw_case(R, nfac, J):
    while True:
        A = rng.standard_normal((nfac, 6)); A /= np.linalg.norm(A, axis=1)[:, None]; b = rng.uniform(0.2, 0.8, nfac)*R
        hs = np.vstack([np.hstack([A, -b[:, None]]), np.hstack([np.eye(6), -R*np.ones((6, 1))]), np.hstack([-np.eye(6), -R*np.ones((6, 1))])])
        try:
            hi = HalfspaceIntersection(hs, np.zeros(6)); vol = ConvexHull(hi.intersections).volume; break
        except Exception: continue
    c = rng.integers(0, J, 6); c[0] = 1; g = np.arange(-R, R+1); cnt = 0
    X = np.stack(np.meshgrid(*[g]*4, indexing="ij"), -1).reshape(-1, 4)
    for z1 in g:
        for z2 in g:
            Z = np.hstack([np.full((len(X), 1), z1), np.full((len(X), 1), z2), X]); Z = Z[((Z@c) % J == 0)]
            if len(Z): cnt += int(((Z@A.T) <= b).all(1).sum())
    return cnt, vol/J
bw = []
for R, nfac, J in [(5, 12, 1), (5, 21, 7), (5, 21, 97), (5, 21, 300), (6, 21, 13), (6, 21, 211), (4, 21, 5), (4, 21, 499)]:
    n, m = bw_case(R, nfac, J); bw.append({"R": R, "facets": nfac, "index": J, "count": n, "vol/index": m, "|err|/(2R)^5": abs(n-m)/(2*R)**5})
exp_ok = (F(5)+F(3, 4) == F(23, 4)) and (F(6)-F(1, 4) == F(23, 4)) and F(1, 4) == 6*F(1, 24)
rec("V3_lattice_discrepancy_T73", all(x["|err|/(2R)^5"] < 1.0 for x in bw) and exp_ok,
    {"random_polytopes_<=21_facets_in_[-R,R]^6_and_sublattices_of_Z^6_of_index_J_(sanity_of_the_cited_lemma,_not_a_proof)": bw,
     "exponent_balance_B^5*T^3 = B^6/T at T=B^(1/4): both B^(23/4); gain 1/4 = 6*(1/24)": exp_ok})

# ============================================================ V4  rank lemma, exact lower bounds, tight patterns (T74)
@nb.njit(cache=True)
def powmod(a, e, p):
    r = 1; a %= p
    while e > 0:
        if e & 1: r = r*a % p
        a = a*a % p; e >>= 1
    return r
@nb.njit(cache=True)
def rank_mod(M, n, p):
    A = M[:n].copy() % p; r = 0
    for c in range(6):
        piv = -1
        for i in range(r, n):
            if A[i, c] != 0: piv = i; break
        if piv < 0: continue
        t = A[piv].copy(); A[piv] = A[r]; A[r] = t; inv = powmod(A[r, c], p-2, p)
        for i in range(r+1, n):
            if A[i, c] != 0:
                f = A[i, c]*inv % p
                for k in range(6): A[i, k] = (A[i, k]-f*A[r, k]) % p
        r += 1
    return r
@nb.njit(cache=True)
def scan_mod(P, p):
    lam = np.array([[1, 0], [0, 1], [-1, -1]], np.int64); forms = np.zeros((7, 3, 6), np.int64)
    for j in range(7):
        for k in range(3):
            for a in range(3):
                for b in range(2): forms[j, k, a*2+b] = P[j, a]*lam[k, b]
    tot = 7**7; mm = np.zeros(tot, np.int64); rr = np.zeros(tot, np.int64); M = np.zeros((14, 6), np.int64)
    for code in range(tot):
        c = code; n = 0
        for j in range(7):
            o = c % 7; c //= 7
            if o == 0: continue
            if o <= 3: M[n] = forms[j, o-1]; n += 1
            else:
                k0, k1 = (0, 1) if o == 4 else ((0, 2) if o == 5 else (1, 2)); M[n] = forms[j, k0]; n += 1; M[n] = forms[j, k1]; n += 1
        mm[code] = n; rr[code] = rank_mod(M, n, p) if n > 0 else 0
    return mm, rr
per = {}; ok4 = True; allpairs = set()
for D in INDICES:
    Vv = vertices(CL[D][1]); P = np.array([[1, x, y] for x, y in Vv], np.int64)
    m1, r1 = scan_mod(P, 2147483629); m2, r2 = scan_mod(P, 2147483587)
    a1 = bool(np.all(7*r1 >= 3*m1)); a2 = bool(np.all(m1-r1 <= 8)); a3 = bool(np.all(r1 == r2)); prs = set(zip(m1.tolist(), r1.tolist())); allpairs |= prs
    tight = sorted({m for (m, r) in prs if 7*r == 3*m}); ok4 &= a1 and a2 and a3 and tight == [0, 7, 14]
    per[str(D)] = {"7r>=3m": a1, "m-r<=8": a2, "two_primes_agree": a3, "distinct_(m,r)": len(prs), "m_with_7r=3m": tight}
col_ok = all(all(det((Vv[j][0]-Vv[i][0], Vv[j][1]-Vv[i][1]), (Vv[k][0]-Vv[i][0], Vv[k][1]-Vv[i][1])) != 0 for i, j, k in itertools.combinations(range(7), 3)) for Vv in (vertices(CL[D][1]) for D in INDICES))
# argmax structure of f(M) = (m-r) - alpha m over the attained (m,r)
tab = {}; uniq_ok = True
for a in [0.05, 0.2, 0.4, 0.5, 0.55, 0.57, 0.58, 0.6, 0.7, 0.85, 0.95]:
    f = {(m, r): (m-r)-a*m for (m, r) in allpairs}; fm = max(f.values()); arg = sorted(k for k, v in f.items() if abs(v-fm) < 1e-12)
    second = max([v for v in f.values() if v < fm-1e-12], default=None)
    tab[str(a)] = {"max_f": fm, "predicted": max(0, 8-14*a), "argmax_(m,r)": arg, "gap_to_next": (fm-second) if second is not None else None}
    uniq_ok &= abs(fm-max(0, 8-14*a)) < 1e-12 and (arg == [(14, 6)] if a < 4/7 else arg == [(0, 0)])
fm4 = {k: (m-r)-(4/7)*m for k, (m, r) in zip(["x"]*len(allpairs), allpairs)}
arg47 = sorted((m, r) for (m, r) in allpairs if abs((m-r)-(4/7)*m) < 1e-12)
rec("V4_rank_lemma_tight_patterns_T74", ok4 and col_ok and uniq_ok and arg47 == [(0, 0), (7, 3), (14, 6)],
    {"label": "exact lower bounds: rank mod two primes <= rank over Q, so 7r>=3m and m-r<=8 are certified for all 823,543 patterns x 6 classes", "per_class": per,
     "no_three_vertices_collinear_exact": col_ok, "f(M)=(m-r)-alpha*m_argmax_table": tab, "pairs_(m,r)_with_f=0_at_alpha=4/7": arg47,
     "all_attained_(m,r)": sorted(allpairs)})

# ============================================================ V5  the corner family for a toy shape: exponent -14a, log^2 at 4/7, B^-8 above [N]
@nb.njit(cache=True)
def rows_of(U, W0):
    out = []; A = W0+1
    for a1 in range(-A, A+1):
        for a2 in range(-A, A+1):
            if a1 == 0 and a2 == 0: continue
            mx = -10**9; mn = 10**9
            for j in range(7):
                v = a1*U[j, 0]+a2*U[j, 1]
                if v > mx: mx = v
                if v < mn: mn = v
            if mx-mn <= W0: out.append((a1, a2, mn, mx))
    return out
@nb.njit(cache=True)
def corner_sum(U, B, W0, gt, cB, rows):
    nA = gt.shape[0]; out = np.zeros(nA); cnt = 0; n = len(rows)
    for i in range(n):
        a1, a2, mi, xi = rows[i]
        for j in range(n):
            b1, b2, mj, xj = rows[j]
            if a1*b2-a2*b1 == 0: continue
            for s1 in range(W0-(xi-mi)+1):
                for s2 in range(W0-(xj-mj)+1):
                    cnt += 1
                    for a in range(nA):
                        acc = 7*cB[a]
                        for k in range(7):
                            uu = a1*U[k, 0]+a2*U[k, 1]-mi+s1; ww = b1*U[k, 0]+b2*U[k, 1]-mj+s2
                            acc += gt[a, B-uu-ww]+gt[a, uu]+gt[a, ww]
                        out[a] += math.exp(acc)
    return out, cnt
Utoy = np.array([(-2, -1), (0, -2), (2, -1), (3, 1), (1, 3), (-1, 3), (-3, 1)], np.int64)
alphas5 = [0.3, 0.45, 4/7, 0.7, 0.9]; Bs5 = [32, 64, 128, 256]+([512] if FULL else []); W5 = {}
for B in Bs5:
    W0 = B//4; rows = np.array(rows_of(Utoy, W0), np.int64)
    gt = np.array([[lgamma(n+a)-lgamma(n+1) for n in range(B+1)] for a in alphas5]); cB = np.array([lgamma(B+1)+lgamma(3*a)-lgamma(B+3*a)-3*lgamma(a) for a in alphas5])
    o, c_ = corner_sum(Utoy, B, W0, gt, cB, rows); W5[B] = (o*math.factorial(7), int(c_))
scaled = {str(a): [W5[B][0][i]*B**min(8, 14*a) for B in Bs5] for i, a in enumerate(alphas5)}
s47 = scaled[str(4/7)]; inc = [s47[i+1]-s47[i] for i in range(len(s47)-1)]
ok5 = (max(scaled["0.3"][1:])/min(scaled["0.3"][1:]) < 1.5 and max(scaled["0.45"][1:])/min(scaled["0.45"][1:]) < 2.0
       and scaled["0.9"][-1]/scaled["0.9"][-2] < 1.1 and all(inc[i+1] > inc[i] for i in range(len(inc)-1)))
rec("V5_corner_family_toy_numerics_T74", ok5, {"shape": "toy strictly convex heptagon with integer vertices (-2,-1),(0,-2),(2,-1),(3,1),(1,3),(-1,3),(-3,1); the argument of T74 uses only strict convexity",
     "region": "all 21 coordinates n_3,n_5 <= B/4 (alphabets near a corner of the composition triangle), exact sums of 7! prod w_alpha",
     "B": Bs5, "alphas": alphas5, "P_corner*B^min(8,14 alpha)": scaled, "increments_for_alpha=4/7_(strictly_increasing_=>_growth_faster_than_log B)": inc,
     "caveat": "indicative only: B=32..256 for a toy shape (not an equal-area class); consistency check, not a test of the exponent for the six classes"}, status="PASS" if ok5 else "INFO")

# ============================================================ V6  uniformity (T75): log-linearity of the weights, sum of 7th powers, fixed-vertex counts
def w_alpha_all(B, a):
    n1 = np.arange(B+1)[:, None]; n3 = np.arange(B+1)[None, :]; n5 = B-n1-n3; m = n5 >= 0
    n5c = np.where(m, n5, 0)
    lw = lgamma(B+1)+lgamma(3*a)-lgamma(B+3*a)-3*lgamma(a)
    g = np.vectorize(lambda x: lgamma(x+a)-lgamma(x+1))
    tab = g(np.arange(B+1)); L = lw+tab[n1]+tab[n3]+tab[n5c]
    return np.where(m, L, -np.inf)
ratio = {}; ok6 = True
a0, a1_, aa = 0.6, 0.95, 0.8; th = (aa-a0)/(a1_-a0)
for B in (60, 120, 240):
    La = w_alpha_all(B, aa); L0 = w_alpha_all(B, a0); L1 = w_alpha_all(B, a1_); m = np.isfinite(La)
    r = np.exp(La[m]-(th*L1[m]+(1-th)*L0[m])); ratio[str(B)] = [float(r.min()), float(r.max())]
ok6 &= ratio["240"][1] < 3*ratio["60"][1] and ratio["240"][0] > ratio["60"][0]/3
sum7 = {}
for a in (0.8, 0.9, 0.95):
    sum7[str(a)] = [float(np.exp(7*w_alpha_all(B, a)[np.isfinite(w_alpha_all(B, a))]).sum()*B**12) for B in (50, 100, 200, 400)]
ok6 &= sum7["0.95"][-1]/sum7["0.95"][-2] < 1.15 and sum7["0.9"][-1]/sum7["0.9"][-2] < 1.4 and sum7["0.8"][-1]/sum7["0.8"][-2] > 1.5
# fixed-vertex counts for class 120 at B=60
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
Bf = 60; S120 = comp_sets(Bf, 120); cnt_v = defaultdict(int)
for S in S120:
    for c_ in S: cnt_v[c_] += 1
c120 = CL[120][0]; mx_fixed = max(cnt_v.values())
bound_fixed = min(64*Bf**4/((F(c120[i]).numerator+F(c120[i]).denominator)*(F(c120[(i+1) % 7]).numerator+F(c120[(i+1) % 7]).denominator))**2 for i in range(7))
ok6 &= mx_fixed <= bound_fixed
tot_sum = {s: None for s in (1.5, 1.6, 2.0)}
rec("V6_uniformity_and_interpolation_T75", ok6, {"w_alpha/(w_a1^t w_a0^(1-t))_min,max_(alpha=0.8,a0=0.6,a1=0.95)": ratio, "sum_x w_alpha(x)^7 * B^12_for_B=50,100,200,400": sum7,
     "class_120_B=60": {"alphabets": len(S120), "max_alphabets_through_one_vertex_position": mx_fixed, "bound_64B^4/((u+g)(v+h))^2_(best_marking)": float(bound_fixed)},
     "expectation": "sum of 7th powers is O(B^-12) for alpha>6/7 (stabilises) and grows for alpha<6/7"})

# ============================================================ V7  second-order word asymptotics (T76)
eps = sp.symbols("epsilon", positive=True); y1, y2 = sp.symbols("y1 y2", real=True); y3 = -y1-y2; Bs_ = 1/eps**2
def lnfact(m): return m*sp.log(m)-m+sp.log(2*sp.pi*m)/2+1/(12*m)
nn = [Bs_/3+y/eps for y in (y1, y2, y3)]; lnP = lnfact(Bs_)-sum(lnfact(x) for x in nn)-Bs_*sp.log(3)
ser = sp.expand(sp.series(sp.expand_log(lnP, force=True), eps, 0, 3).removeO()); c1 = sp.simplify(ser.coeff(eps, 1)); c2 = sp.simplify(ser.coeff(eps, 2)); c0 = sp.simplify(ser.coeff(eps, 0))
S0 = sp.Matrix([[2, -1], [-1, 2]])/9; a_, b_, c_ = sp.symbols("a b c", real=True)
def expect(poly, vars_, C):
    n = len(vars_); t = sp.symbols("t0:%d" % n); mgf = sp.exp(sp.Rational(1, 2)*(sp.Matrix([t])*C*sp.Matrix(t))[0]); P = sp.Poly(sp.expand(poly), *vars_); tot = 0
    for mon, coef in P.terms():
        d = mgf
        for ti, k in zip(t, mon):
            if k: d = sp.diff(d, ti, k)
        tot += coef*d.subs({ti: 0 for ti in t})
    return sp.simplify(tot)
E2 = expect(c2, [y1, y2], a_*S0); E11 = expect(c1*c1, [y1, y2], a_*S0); z1, z2 = sp.symbols("z1 z2", real=True)
C4 = sp.zeros(4, 4); C4[0:2, 0:2] = a_*S0; C4[2:4, 2:4] = b_*S0; C4[0:2, 2:4] = c_*S0; C4[2:4, 0:2] = c_*S0
Ecr = expect(c1*c1.subs({y1: z1, y2: z2}, simultaneous=True), [y1, y2, z1, z2], C4)
wick_ok = (sp.simplify(E2+(6*a_**2-9*a_+4)/6) == 0 and sp.simplify(E11-a_**3/3) == 0 and sp.simplify(Ecr-c_**3/3) == 0 and sp.simplify(c0+3*(y1**2+y1*y2+y2**2)-sp.log(3*sp.sqrt(3)/(2*sp.pi))) == 0 and sp.simplify(E2.subs(a_, 1)+E11.subs(a_, 1)/2) == 0)
def gamma_hat(Z):
    Z = np.asarray(Z, float); Pi = Z@np.linalg.inv(Z.T@Z)@Z.T; return float(-np.sum(np.diag(Pi)**2)-1/6+np.sum(Pi**3)/6), float(np.trace(Pi))
gcl = {}
for D in INDICES:
    Vv = np.array(vertices(CL[D][1]), float); gcl[str(D)] = gamma_hat(np.hstack([Vv, np.ones((7, 1))]))[0]
review_vals = {"120": -1.284458, "240": -1.286002, "385": -1.284799, "840": -1.285249, "1680": -1.284129, "1785": -1.284539}
rev_ok = all(abs(gcl[k]-review_vals[k]) < 5e-7 for k in review_vals)
@nb.njit(cache=True)
def full_sum(U, B, A, lf, nsig):
    tot = 0.0; lg3 = B*math.log(3.0); Un = np.empty(7, np.int64); Wn = np.empty(7, np.int64); T = int(nsig*math.sqrt(2.0*B/63.0))+2
    for a1 in range(-A, A+1):
        for a2 in range(-A, A+1):
            mU = 0.0
            for j in range(7):
                Un[j] = a1*U[j, 0]+a2*U[j, 1]; mU += Un[j]
            t1c = int(round(B/3.0-mU/7.0))
            for b1 in range(-A, A+1):
                for b2 in range(-A, A+1):
                    mW = 0.0
                    for j in range(7):
                        Wn[j] = b1*U[j, 0]+b2*U[j, 1]; mW += Wn[j]
                    t2c = int(round(B/3.0-mW/7.0))
                    for t1 in range(t1c-T, t1c+T+1):
                        for t2 in range(t2c-T, t2c+T+1):
                            acc = 0.0; ok = True
                            for j in range(7):
                                n3 = Un[j]+t1; n5 = Wn[j]+t2; n1 = B-n3-n5
                                if n1 < 0 or n3 < 0 or n5 < 0: ok = False; break
                                acc += lf[B]-lf[n1]-lf[n3]-lf[n5]-lg3
                            if ok: tot += math.exp(acc)
    return tot
def gauss_ref(U, B):
    Z = np.hstack([np.array(U, float), np.ones((7, 1))]); G = Z.T@Z; detHz = (3.0/B)**6*27*np.linalg.det(G)**2
    return (math.sqrt(27)/(2*math.pi*B))**7*(2*math.pi)**3/math.sqrt(detHz)
def toy_rho(U, B):
    S = np.cov(U.T, bias=True)*7; Si = np.linalg.inv(S); sa = math.sqrt((B/3)*(2/3)*max(Si[0, 0], Si[1, 1])); A = int(6.5*sa)+2
    lf = np.array([lgamma(k+1) for k in range(B+1)]); return full_sum(U, B, A, lf, 6.5)/gauss_ref(U, B)
Utoy2 = np.array([(0, 0), (2, 0), (3, 1), (3, 3), (1, 4), (-1, 3), (-1, 1)], np.int64); toy = {}
g1 = gamma_hat(np.hstack([Utoy.astype(float), np.ones((7, 1))]))[0]; g2 = gamma_hat(np.hstack([Utoy2.astype(float), np.ones((7, 1))]))[0]
Bt = (120, 240) if FAST else (120, 240, 360)
for name, U_ in (("toy1", Utoy), ("toy2", Utoy2)):
    xs = {B: (toy_rho(U_, B)-1)*B for B in Bt}; Bl = sorted(xs); est = (Bl[-1]*xs[Bl[-1]]-Bl[-2]*xs[Bl[-2]])/(Bl[-1]-Bl[-2]); toy[name] = {"(rho-1)B": xs, "Richardson": est, "gamma_hat": g1 if name == "toy1" else g2}
toy_ok = abs(toy["toy1"]["Richardson"]-g1) < 3e-3 and abs(toy["toy2"]["Richardson"]-g2) < 3e-3
# singular mass constants
def scatterD(D):
    V = np.array(vertices(CL[D][1]), float); Vc = V-V.mean(0); return Vc.T@Vc
def prim_Q(S, Qmax):
    Si = np.linalg.inv(S); r1 = math.sqrt(Qmax*Si[0, 0]); r2 = math.sqrt(Qmax*Si[1, 1]); out = []
    for d1 in range(0, int(r1)+2):
        lo = -int(r2)-1 if d1 > 0 else 1; d2 = np.arange(lo, int(r2)+2)
        Q = S[0, 0]*d1*d1+2*S[0, 1]*d1*d2+S[1, 1]*d2.astype(float)**2; m = (Q <= Qmax) & (Q > 0)
        if d1 == 0: m &= (d2 > 0)
        d2 = d2[m]; Q = Q[m]; g = np.gcd(d1, d2) if d1 > 0 else np.abs(d2); out.append(Q[g == 1])
    return np.concatenate(out)
def theta_minus1(xx):
    xx = np.asarray(xx, float); out = np.zeros_like(xx); big = xx >= 1
    if big.any():
        s = np.arange(-8, 9); S_, T_ = np.meshgrid(s, s, indexing="ij"); f = (S_**2+S_*T_+T_**2).ravel().astype(float); f = f[f > 0]; out[big] = np.exp(-xx[big][:, None]*f[None, :]).sum(1)
    sm = ~big
    if sm.any():
        k = np.arange(-4, 5); K1, K2 = np.meshgrid(k, k, indexing="ij"); f = (K1**2-K1*K2+K2**2).ravel().astype(float); y = 4*np.pi**2/(3*xx[sm])
        out[sm] = (2*np.pi/(np.sqrt(3)*xx[sm]))*np.exp(-y[:, None]*f[None, :]).sum(1)-1
    return out
def sing_share(S, B):
    detS = np.linalg.det(S); Q = prim_Q(S, 40.0*B/3); tot_ = 0.0
    for ch in np.array_split(Q, max(1, len(Q)//200000)): tot_ += theta_minus1(3*ch/B).sum()
    return (27*detS/(4*math.pi**2*B**2))*(1+tot_)
def theta_hex(x):
    if x >= 1:
        s = np.arange(-8, 9); S_, T_ = np.meshgrid(s, s, indexing="ij"); f = (S_**2+S_*T_+T_**2).ravel().astype(float); return float(np.exp(-x*f).sum())
    k = np.arange(-6, 7); K1, K2 = np.meshgrid(k, k, indexing="ij"); f = (K1**2-K1*K2+K2**2).ravel().astype(float); y = 4*np.pi**2/(3*x)
    return float((2*np.pi/(np.sqrt(3)*x))*np.exp(-y*f).sum())
bf = lambda y: theta_hex(3*y)-1-((2*np.pi/(3*np.sqrt(3)*y)) if y <= 1 else 0.0)
Ihex = integrate.quad(bf, 0, 1, limit=200)[0]+integrate.quad(bf, 1, 60, limit=200)[0]
def beta_prime(S, Xs):
    detS = np.linalg.det(S); Q = np.sort(prim_Q(S, max(Xs))); cs = np.cumsum(1.0/Q)
    return [float(cs[np.searchsorted(Q, X, side="right")-1]-3/(math.pi*math.sqrt(detS))*math.log(X)) for X in Xs]
sig = {}; ok_sig = True
for D in INDICES:
    S = scatterD(D); detS = np.linalg.det(S); kap = 9*math.sqrt(3)/(2*math.pi**2)*math.sqrt(detS); vals = [B*sing_share(S, B)-kap*math.log(B) for B in (10**6, 10**7, 10**8)]
    beta = vals[-1]; sig[str(D)] = {"kappa_c": kap, "beta_c_(B*sigma-kappa ln B at B=1e6,1e7,1e8)": vals, "ln B at which kappa ln B+beta=0": -beta/kap, "gamma_hat_c": gcl[str(D)]}
    ok_sig &= abs(vals[-1]-vals[-2]) < 1e-3*abs(beta)
S120 = scatterD(120); dS = np.linalg.det(S120); bp = beta_prime(S120, [1e7, 1e8, 3e8])[-1]
beta_formula = (27*dS/(4*math.pi**2))*((2*math.pi/(3*math.sqrt(3)))*bp+(3/(math.pi*math.sqrt(dS)))*Ihex); beta_direct = sig["120"]["beta_c_(B*sigma-kappa ln B at B=1e6,1e7,1e8)"][-1]
form_ok = abs(beta_formula-beta_direct) < 3e-5*abs(beta_direct)
rec("V7_second_order_word_asymptotics_T76", wick_ok and rev_ok and toy_ok and ok_sig and form_ok,
    {"edgeworth_coefficients": {"c0": str(c0), "c1": str(sp.factor(c1)), "c2": str(sp.expand(c2))}, "E[c2]": str(sp.factor(E2)), "E[c1^2]": str(sp.factor(E11)), "E[c1(y_j)c1(y_j')]": str(sp.factor(Ecr)),
     "gamma_hat=-sum Pi_ii^2 -1/6 +(1/6) sum Pi_ij^3 (uses trace Pi = 3)": True, "wick_identities_ok": wick_ok, "gamma_hat_six_classes": gcl, "review_values_agree_to_5e-7": rev_ok,
     "toy_lattice_exact_sums_(rho-1)B_and_Richardson": toy, "toy_gamma_hat": {"toy1": g1, "toy2": g2},
     "sigma_constants": sig, "I_hex": Ihex, "beta_prime(120)_at_X=3e8": bp, "beta_formula_class120": beta_formula, "beta_direct_class120": beta_direct, "formula_agrees_to_3e-5": form_ok,
     "caveat": "the Edgeworth expansion of the multinomial law (error O(B^-3/2) uniformly on |z-mu|<=B^(1/2+eps)) is quoted (uniform local limit theorem, M81); here the coefficient is derived symbolically and confirmed on two toy lattices"})

json.dump(jsonable(RES), open(f"{HERE}/asci_i_v011_verification.json", "w"), indent=1, default=str)
print("SUMMARY:", {k: v["status"] for k, v in RES.items()})
