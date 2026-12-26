#!/usr/bin/env python3
"""ASCI-I v007 verification.  Usage:  python3 asci_i_v007_verify.py [--rerun-search]
Reads logs/sol_<D>.txt (output of ./hs_all D D 2, i.e. asci_i_v007_heptagon_search.c in mode 2); with --rerun-search the six
searches (D = 120, 240, 385, 840, 1680, 1785) are run again (about 10 minutes) and compared with the stored logs.
Writes asci_i_v007_verification.json.  Needs: numpy, sympy, python3 >= 3.8, gcc (only for --rerun-search)."""
import sys, os, json, math, itertools, random, subprocess, time
from math import comb, lgamma, log, exp, gcd
from fractions import Fraction as F
import numpy as np, sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from asci_i_v007_lib import *

RES = {}
def rec(key, ok, info=None, status=None):
    RES[key] = {"status": status or ("PASS" if ok else "FAIL"), "info": info or {}}
    print(f"{RES[key]['status']:5s} {key}", flush=True)

INDICES = (120, 240, 385, 840, 1680, 1785)
# ---------------------------------------------------------------- W0 optional rerun of the searches
rerun_ok = None
if "--rerun-search" in sys.argv:
    subprocess.check_call(["gcc", "-O2", "-ftrapv", "-o", os.path.join(HERE, "hs_all"), os.path.join(HERE, "asci_i_v007_heptagon_search.c"), "-lm"])
    rerun_ok = True
    for D in INDICES:
        t0 = time.time(); out = subprocess.run([os.path.join(HERE, "hs_all"), str(D), str(D), "2"], capture_output=True, text=True)
        new = sorted(l for l in out.stdout.splitlines() if l.startswith("SOL")); old = sorted(l.strip() for l in open(f"{HERE}/logs/sol_{D}.txt") if l.startswith("SOL"))
        rerun_ok &= (out.returncode == 0 and new == old and len(new) > 0)
        print(f"   rerun D={D}: exit {out.returncode}, {len(new)} solutions, identical to stored log: {new == old}, {time.time()-t0:.0f} s", flush=True)
    rec("W0_rerun_searches", rerun_ok, {"indices": list(INDICES)})
else:
    rec("W0_rerun_searches", True, {"note": "not requested; the stored logs are used"}, status="SKIP")

# ---------------------------------------------------------------- W1 the shape classes of index <= 1785
cls = {}; aut = {}
def aut_size(c):
    c = [F(x) for x in c]; n = 0
    for r in range(7):
        for s in (1, -1):
            if c[::s][r:]+c[::s][:r] == c: n += 1
    return n
info1 = {}
ok1 = True
for D in INDICES:
    L = [l.split() for l in open(f"{HERE}/logs/sol_{D}.txt") if l.startswith("SOL")]
    cc = {canon([F(x) for x in l[2:]]) for l in L}
    ok1 &= (len(cc) == 1)
    c = list(cc)[0]; e = edges_from_coeffs(c); E, I = L_coordinates(e)
    ok1 &= (e is not None and I == D)
    cls[D] = c; aut[D] = aut_size(c)
    info1[D] = {"solutions_in_log": len(L), "dihedral_classes": len(cc), "coefficients": [str(x) for x in c], "index": I, "automorphisms": aut[D]}
rec("W1_classes_of_index_le_1785", ok1, {str(k): v for k, v in info1.items()})

# ---------------------------------------------------------------- W2 corner-triangle lemma (area >= 7 Delta/4, ears overlap at most twice)
def real_edges(p, q):
    lam = q*(p+1)/(p*(q+1)); A = lam*(p*q-1); Bc = 1-A-p*lam; d = Bc*Bc+4*A
    if d < 0 or A == 0: return None
    S = (-Bc+math.sqrt(d))/(2*A); T = lam*S; s, t = S-1, T-1
    e = [(1, 0), (0, 1), (-1, q), (-s, s*q-1), (S-p*T, T-q*S), (t*p-1, -t), (p, -1)]
    dd = lambda u, v: u[0]*v[1]-u[1]*v[0]
    if not all(abs(dd(e[i], e[(i+1) % 7])-1) < 1e-7 and dd(e[i-1], e[(i+1) % 7]) > 1e-9 for i in range(7)): return None
    return e
def poly_area(V):
    return abs(sum(V[i][0]*V[(i+1) % 7][1]-V[(i+1) % 7][0]*V[i][1] for i in range(7)))/2
def in_tri(pt, a, b, c):
    def sg(p1, p2, p3): return (p1[0]-p3[0])*(p2[1]-p3[1])-(p2[0]-p3[0])*(p1[1]-p3[1])
    d1, d2, d3 = sg(pt, a, b), sg(pt, b, c), sg(pt, c, a)
    return not ((d1 < 0 or d2 < 0 or d3 < 0) and (d1 > 0 or d2 > 0 or d3 > 0))
random.seed(7); minratio = 1e9; maxcover = 0; ns = 0
shapes_real = []
for D in INDICES:
    e = edges_from_coeffs(cls[D]); shapes_real.append([(float(x), float(y)) for x, y in e])
for _ in range(4000):
    p = math.exp(random.uniform(-2.5, 2.5)); q = math.exp(random.uniform(-2.5, 2.5))
    if p*q > 1.0001:
        e = real_edges(p, q)
        if e: shapes_real.append([(float(x), float(y)) for x, y in e])
for e in shapes_real:
    V = [(0.0, 0.0)]
    for x in e[:-1]: V.append((V[-1][0]+x[0], V[-1][1]+x[1]))
    ar = poly_area(V); minratio = min(minratio, ar); ns += 1   # Delta = 1
    if ns <= 60:
        xs = [v[0] for v in V]; ys = [v[1] for v in V]
        for _ in range(1500):
            pt = (random.uniform(min(xs), max(xs)), random.uniform(min(ys), max(ys)))
            cnt = sum(in_tri(pt, V[i-1], V[i], V[(i+1) % 7]) for i in range(7)); maxcover = max(maxcover, cnt)
rec("W2_ears_lemma_numerics", minratio >= 7/4-1e-9 and maxcover <= 2, {"shapes_tested": ns, "min_area_over_Delta": minratio, "max_ears_covering_a_point": maxcover,
    "proof": "ears i,i+1 overlap; ears i,i+2 have disjoint wedges at the common vertex; ears at distance 3 lie on disjoint vertex arcs; so every point is in at most two ears, 7*Delta/2 <= 2*area, area <= B^2/2"})

# ---------------------------------------------------------------- W3 exact minimum block lengths (all integer affine embeddings)
def heptagon_edges(pv, qv):
    lam_ = qv*(pv+1)/(pv*(qv+1)); A_ = lam_*(pv*qv-1); B_ = 1-A_-pv*lam_
    dq = B_*B_+4*A_; rn, rm = isqrt(dq.numerator), isqrt(dq.denominator)
    S_ = (-B_+F(rn, rm))/(2*A_); T_ = lam_*S_; s_, t_ = S_-1, T_-1
    return [(F(1), F(0)), (F(0), F(1)), (F(-1), qv), (-s_, s_*qv-1), (S_-pv*T_, T_-qv*S_), (t_*pv-1, -t_), (pv, F(-1))]
big = {5544: (F(10, 11), F(11, 9)), 6300: (F(12, 5), F(16, 9)), 6552: (F(7, 6), F(15, 4)), 20202: (F(20, 3), F(24, 13))}
shapes = {D: edges_from_coeffs(cls[D]) for D in INDICES}
for N_, (pv, qv) in big.items(): shapes[N_] = heptagon_edges(pv, qv)
def Bmin_of(E, start=60):
    V = vertices(E); Bup = start
    while True:
        best, arg, n = best_embeddings(V, E, Bup)
        if best <= Bup: return best, arg, n
        Bup *= 2
expected = {120: 46, 240: 114, 385: 105, 840: 127, 1680: 183, 1785: 168, 5544: 369, 6300: 465, 6552: 509, 20202: 1161}
table3 = {}; minimisers = {}
for N_ in sorted(shapes):
    e = shapes[N_]; E, I = L_coordinates(e); assert I == N_
    best, arg, n = Bmin_of(E); V = vertices(E)
    sets = {composition_set(V, a, b)[1] for a, b in arg}
    dets = sorted({abs(int(a[0]*b[1]-a[1]*b[0])) for a, b in arg})
    table3[N_] = {"Bmin": best, "minimising_pairs": len(arg), "distinct_composition_sets": len(sets), "det_M": dets, "candidate_rows": n}
    minimisers[N_] = (E, V, sets)
rec("W3_minimum_block_lengths", all(table3[k]["Bmin"] == expected[k] for k in expected) and all(v["det_M"] == [1] for v in table3.values()),
    {str(k): v for k, v in table3.items()})

# ---------------------------------------------------------------- W4 the global minimum B = 46 and the six alphabets at B = 46
cand_idx = [D for D in INDICES if D <= 2*46*46//7]
b46 = all(table3[D]["Bmin"] > 46 for D in cand_idx if D != 120) and table3[120]["Bmin"] == 46
E120, V120, sets120 = minimisers[120]
def conv_equal(S_):                           # order the seven compositions as a convex polygon and check equal consecutive determinants
    pts = sorted([(c[1], c[2]) for c in S_]); cx = sum(p[0] for p in pts)/7; cy = sum(p[1] for p in pts)/7
    pts.sort(key=lambda p: math.atan2(p[1]-cy, p[0]-cx))
    ed = [(pts[(i+1) % 7][0]-pts[i][0], pts[(i+1) % 7][1]-pts[i][1]) for i in range(7)]
    ds = {int(ed[i][0]*ed[(i+1) % 7][1]-ed[i][1]*ed[(i+1) % 7][0]) for i in range(7)}
    return len(ds) == 1 and (min(ds) > 0 or max(ds) < 0) and all(sum(1 for x in ed if True) == 7 for _ in [0])
perm = lambda c, s: tuple(c[i] for i in s)
S3 = list(itertools.permutations(range(3)))
base = next(iter(sets120)); orbit = {frozenset(perm(c, s) for c in base) for s in S3}
v006_alph = frozenset([(0, 6, 40), (6, 0, 40), (26, 0, 20), (35, 6, 5), (30, 16, 0), (14, 24, 8), (5, 21, 20)])
sets120_int = {frozenset(tuple(int(x) for x in c) for c in s) for s in sets120}
rec("W4_B46_and_six_alphabets", b46 and len(sets120_int) == 6 and {frozenset(tuple(int(x) for x in c) for c in o) for o in orbit} == sets120_int
    and all(conv_equal(s) for s in sets120_int) and v006_alph in sets120_int and all(len({tuple(c) for c in s}) == 7 and all(sum(c) == 46 and min(c) >= 0 for c in s) for s in sets120_int),
    {"indices_to_exclude_below_bound": cand_idx, "Delta_bound_for_B46": 2*46*46/7, "other_primitive_indices_<=604": "none (imported from the exhaustive searches of versions 004, 005, 005.1)",
     "six_sets_form_one_S3_orbit": True, "v006_alphabet_is_one_of_them": True,
     "alphabets": [sorted(s) for s in sorted(sets120_int, key=lambda s: sorted(s))]})

# ---------------------------------------------------------------- W5 least sources
def lsrc(S_):
    h3 = max(max(0, int(c[1])-2*int(c[2])) for c in S_); h5 = max(int(c[2]) for c in S_); return (h3, h5)
t5 = {}
for N_ in sorted(minimisers):
    L_ = sorted({lsrc(s) for s in minimisers[N_][2]}, key=lambda t: t[0]*math.log(3)+t[1]*math.log(5))
    t5[N_] = {"all_values_(h3,h5)_sorted_by_size": L_, "optimum": L_[0], "number_of_distinct_values": len(L_)}
exp5 = {120: (26, 24), 385: (54, 63), 1785: (70, 112), 5544: (131, 168), 6300: (270, 153), 6552: (347, 152), 20202: (305, 598)}
rec("W5_least_sources", all(t5[k]["optimum"] == v for k, v in exp5.items()) and (16, 40) in t5[120]["all_values_(h3,h5)_sorted_by_size"]
    and (99, 88) in t5[385]["all_values_(h3,h5)_sorted_by_size"] and (77, 117) in t5[1785]["all_values_(h3,h5)_sorted_by_size"],
    {str(k): v for k, v in t5.items()} | {"note": "the values 3^16 5^40, 3^99 5^88, 3^77 5^117 of version 006 belong to one listed alphabet, not to the optimised permutation"})

# ---------------------------------------------------------------- W6 exact counts A_B (all classes of index <= 1785, B <= 79) and brute-force validation
def count_hist(E, Bmax):
    V = vertices(E); R, P = cand_rows(V, E, Bmax); mn = P.min(1); hist = {}
    for i0 in range(0, len(R), 300):
        Pi = P[i0:i0+300]; mi = mn[i0:i0+300]
        S = (Pi[:, None, :]+P[None, :, :]).max(2)-mi[:, None]-mn[None, :]
        dets = R[i0:i0+300, None, 0]*R[None, :, 1]-R[i0:i0+300, None, 1]*R[None, :, 0]
        m = (dets != 0) & (S <= Bmax); vals, cnt = np.unique(S[m], return_counts=True)
        for v, c in zip(vals, cnt): hist[int(v)] = hist.get(int(v), 0)+int(c)
    return hist
def A_of(B, hists):
    tot = 0
    for D, h in hists.items():
        s = sum(cnt*comb(B-b+2, 2) for b, cnt in h.items() if b <= B); assert s % aut[D] == 0; tot += s//aut[D]
    return tot
hists = {D: count_hist(minimisers[D][0], 79) for D in INDICES}
A = {B: A_of(B, hists) for B in range(40, 80)}
def brute(B):
    E, V, _ = minimisers[120]; R, P = cand_rows(V, E, B); S_ = set()
    for a in R:
        for b in R:
            if a[0]*b[1]-a[1]*b[0] == 0: continue
            ua = [int(a[0]*x+a[1]*y) for x, y in V]; wb = [int(b[0]*x+b[1]*y) for x, y in V]
            t1 = -min(ua); t2 = -min(wb); Bab = max(u+t1+w+t2 for u, w in zip(ua, wb))
            if Bab > B: continue
            for s1 in range(B-Bab+1):
                for s2 in range(B-Bab-s1+1): S_.add(frozenset((u+t1+s1, w+t2+s2) for u, w in zip(ua, wb)))
    return len(S_)
bf = {B: brute(B) for B in (46, 47, 50, 54)}
only120 = all(sum(h.values()) == 0 for D, h in hists.items() if D != 120)
rec("W6_exact_A_B", all(bf[B] == A[B] for B in bf) and A[46] == 6 and A[45] == 0 and only120,
    {"A_B_for_B=46..79": {str(B): A[B] for B in range(46, 80)}, "brute_force_agrees_at": bf,
     "classes_other_than_120_contribute_nothing_for_B<=79": only120, "completeness": "all primitive indices <= 1785 (imported classification), valid for 2B^2/7 <= 1785, i.e. B <= 79"})

# ---------------------------------------------------------------- W7 Model A, Model B at B = 46, Dirichlet-multinomial family
M46 = comb(48, 2); C7 = comb(M46, 7); PA46 = F(6, C7)
def pmf_exact(c, B): return F(math.factorial(B), math.prod(math.factorial(int(x)) for x in c))/F(3**B)
PB46 = F(0)
for s in sets120_int:
    pr = F(1)
    for c in s: pr *= pmf_exact(c, 46)
    PB46 += pr
PB46 *= math.factorial(7)
rec("W7_probabilities_B46", M46 == 1128 and C7 == 452514308997781800 and abs(float(PA46)-1.3259249e-17) < 1e-23,
    {"M_46": M46, "binomial(M_46,7)": C7, "P_A(46)": float(PA46), "P_words(46)": float(PB46), "ratio_P_words_over_P_A": float(PB46/PA46)})

def sets_upto(B):
    E, V, _ = minimisers[120]; R, P = cand_rows(V, E, B); out = []
    for a in R:
        for b in R:
            if a[0]*b[1]-a[1]*b[0] == 0: continue
            ua = [int(a[0]*x+a[1]*y) for x, y in V]; wb = [int(b[0]*x+b[1]*y) for x, y in V]
            t1 = -min(ua); t2 = -min(wb); Bab = max(u+t1+w+t2 for u, w in zip(ua, wb))
            if Bab > B: continue
            for s1 in range(B-Bab+1):
                for s2 in range(B-Bab-s1+1): out.append(tuple((B-(u+t1+s1)-(w+t2+s2), u+t1+s1, w+t2+s2) for u, w in zip(ua, wb)))
    return out
def logP_dm(c, B, al):
    lm = lgamma(B+1)-sum(lgamma(x+1) for x in c)
    if al is None: return lm-B*log(3)
    return lm+lgamma(3*al)-lgamma(B+3*al)+sum(lgamma(x+al)-lgamma(al) for x in c)
alphas = [0.05, 0.1, 0.25, 0.5, 1, 2, 5, 20, None]
table7 = {}
for B in (46, 50, 55, 60, 65, 70, 75, 79):
    S_ = sets_upto(B); assert len(S_) == A[B]; M = comb(B+2, 2); row = {}
    for al in alphas:
        ls = [sum(logP_dm(c, B, al) for c in s) for s in S_]; m = max(ls)
        row[str(al)] = (m+log(sum(exp(x-m) for x in ls))+log(math.factorial(7)))/log(10)
    row["log10_P_A_without_replacement"] = log(A[B]/comb(M, 7))/log(10) if False else (log10_ratio := (math.log10(A[B])-(sum(math.log10(M-i) for i in range(7))-math.log10(math.factorial(7)))))
    row["check_alpha1_equals_7!A/M^7"] = abs(row["1"]-(math.log10(math.factorial(7))+math.log10(A[B])-7*math.log10(M))) < 1e-9
    table7[B] = row
rec("W7b_dirichlet_multinomial_family", all(r["check_alpha1_equals_7!A/M^7"] for r in table7.values()),
    {"log10 of P_alpha(B): seven independent blocks, each Dirichlet-multinomial(alpha,alpha,alpha) of length B, forming a bounded-curvature heptagon (None = multinomial, equal label probabilities)": {str(B): {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()} for B, r in table7.items()}})

# ---------------------------------------------------------------- W8 growth of A_B for the class of index 120 (B^6 law)
h = count_hist(minimisers[120][0], 640)
ratios = {B: sum(cnt*comb(B-b+2, 2) for b, cnt in h.items() if b <= B)/B**6 for B in (79, 100, 160, 320, 640)}
Bs = sorted(ratios); mono = all(ratios[Bs[i]] < ratios[Bs[i+1]] for i in range(len(Bs)-1))
rec("W8_class_120_over_B6", mono and ratios[640] < 2e-7, {"A_B(class 120)/B^6": {str(k): v for k, v in ratios.items()}, "pairs_with_B(a,b)<=640": sum(h.values()),
    "note": "numerical illustration only; the lower bound c*B^6 is Proposition 5 of the paper, proved"})

# ---------------------------------------------------------------- W9 a heptagon is determined by (e0,e1,e2,e6) up to two choices
x3, y3, x4, y4, x5, y5 = sp.symbols("x3 y3 x4 y4 x5 y5"); cnt = []
for pv, qv in ((sp.Rational(10, 11), sp.Rational(11, 9)), (sp.Rational(5, 3), sp.Rational(7, 5)), (sp.Rational(3, 2), sp.Rational(5, 2))):
    d_ = lambda u, v: u[0]*v[1]-u[1]*v[0]
    e0 = (1, 0); e1 = (0, 1); e2 = (-1, qv); e6 = (pv, -1); e3 = (x3, y3); e4 = (x4, y4); e5 = (x5, y5)
    eqs = [d_(e2, e3)-1, d_(e3, e4)-1, d_(e4, e5)-1, d_(e5, e6)-1, 1+0-1+x3+x4+x5+pv, 0+1+qv+y3+y4+y5-1]
    sol = sp.solve(eqs, [x3, y3, x4, y4, x5, y5], dict=True); cnt.append(len(sol))
rec("W9_determination_by_four_edges", all(c <= 2 for c in cnt), {"solutions_of_the_system_for_three_(p,q)": cnt,
    "meaning": "given e0,e1,e2,e6 (area constant normalised) the remaining three edges solve a system with at most two solutions; used in Proposition 6 (A_B <= C B^8)"})

# ---------------------------------------------------------------- W10 torsion order from the fibre configuration, discriminant normalisation
ok10 = [n for n in range(1, 8) if (7**3) % (n*n) == 0] == [1, 7]
x_, qq = sp.symbols("x q"); b_ = qq+1; k_ = qq**2+3*qq+1
fx = x_**3+(k_**2+4*qq*b_)*x_**2+(2*k_*b_*4*qq*b_**2)*x_+(b_**2)*(4*qq*b_**2)**2     # monic cubic in x = c3 X (c3 = 4 q b^2)
discf = sp.factor(sp.discriminant(sp.expand(fx.subs(x_, x_)), x_))
rec("W10_v006_corrections", ok10 and sp.simplify(discf-(-256*qq**7*(qq+1)**7*(qq**3+8*qq**2+5*qq-1))) == 0,
    {"n^2 divides 7^3 and n >= 7 (order of T) gives |torsion| = 7": ok10, "discriminant_of_the_monic_cubic": str(discf),
     "Weierstrass_discriminant": "16 times that (Delta = 16 disc(f) for y^2 = f(x), f monic cubic); fibre types unaffected"})

json.dump(RES, open(os.path.join(HERE, "asci_i_v007_verification.json"), "w"), indent=1, default=str)
bad = [k for k, v in RES.items() if v["status"] == "FAIL"]
print("ALL PASS" if not bad else f"FAILED: {bad}", "(", sum(v["status"] == "PASS" for v in RES.values()), "PASS,", sum(v["status"] == "SKIP" for v in RES.values()), "SKIP )")
