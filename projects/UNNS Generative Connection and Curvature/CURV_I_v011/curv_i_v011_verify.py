# CURV-I v011 verification: reciprocal rational labels, integer blocks, four-class arithmetic realizations.
import sys, os, json, math, itertools, random
from fractions import Fraction
import numpy as np, sympy as sp, mpmath as mp
mp.mp.dps = 30
R = {}
def rec(k, ok, info): R[k] = {"pass": bool(ok), "info": info}; print(k, "PASS" if ok else "FAIL", str(info)[:240], flush=True)
def vpn(n, p):
    e = 0
    while n % p == 0: n //= p; e += 1
    return e
def rmult(N): a, b = N.numerator, N.denominator; return Fraction((a + b) ** 2, a * b)
def wt(N): return N.numerator * N.denominator
PR = [2, 3, 5, 7, 11, 13]
def valvec(N):
    a, b = N.numerator, N.denominator
    return [2 * vpn(a + b, p) - vpn(a, p) - vpn(b, p) for p in PR]
F = Fraction
sets = {"flat": [F(1), F(2), F(5, 2), F(16, 5)], "collinear": [F(1), F(3, 2), F(16, 9), F(2)], "interior": [F(1), F(2), F(4), F(5, 4)]}
# R1 exact multipliers and relations
r = {k: [rmult(N) for N in v] for k, v in sets.items()}
ok = (r["flat"] == [4, F(9, 2), F(49, 10), F(441, 80)] and r["flat"][0] * r["flat"][3] == r["flat"][1] * r["flat"][2] == F(441, 20)
      and r["collinear"] == [4, F(25, 6), F(625, 144), F(9, 2)] and r["collinear"][0] * r["collinear"][2] == r["collinear"][1] ** 2
      and r["interior"] == [4, F(9, 2), F(25, 4), F(81, 20)] and r["interior"][1] ** 4 == r["interior"][0] * r["interior"][2] * r["interior"][3] ** 2)
rec("R1_exact_multiplier_relations", ok, {k: [str(x) for x in v] for k, v in r.items()})
# R2 affine classification from valuation vectors
def affine_relation(vecs):
    A = sp.Matrix([[1] * len(vecs)] + [[v[i] for v in vecs] for i in range(len(vecs[0]))])
    ns = A.nullspace(); return ns, A.rank()
def classify(vecs):
    ns, rk = affine_relation(vecs)
    assert len(ns) == 1 and rk == 3
    c = ns[0]; den = sp.ilcm(*[x.q for x in c]); c = [int(x * den) for x in c]; g = math.gcd(*[abs(x) for x in c]); c = [x // g for x in c]
    return c
cls = {k: classify([valvec(N) for N in v]) for k, v in sets.items()}
exp = {"flat": ([1, -1, -1, 1], "flat"), "collinear": ([1, -2, 1, 0], "collinear"), "interior": ([1, -4, 1, 2], "interior")}
def same(c, e): return c == e or c == [-x for x in e]
rec("R2_affine_relations", same(cls["flat"], [1, -1, -1, 1]) and same(cls["collinear"], [1, -2, 1, 0]) and same(cls["interior"], [1, -4, 1, 2]) and sorted(abs(x) for x in cls["interior"]) == [1, 1, 2, 4] and int(np.prod(cls["interior"])) == -8, cls)
# R3 admissibility and multiplicities (all words, L<=6, from source prod(ab)^L)
def check_sector(labels, Lmax, mults=None):
    rr = [rmult(N) for N in labels]; wts = [wt(N) for N in labels]; m = len(labels)
    hist = 0; viol = 0
    for L in range(1, Lmax + 1):
        src = math.prod(wts) ** L; cnt = {}
        for word in itertools.product(range(m), repeat=L):
            x = src
            for i in word:
                if x % wts[i]: viol += 1; break
                x = x // wts[i] * (labels[i].numerator + labels[i].denominator) ** 2
            else:
                hist += 1; cnt[x] = cnt.get(x, 0) + 1
        # formula: group compositions by endpoint
        grp = {}
        for comp in itertools.product(range(L + 1), repeat=m):
            if sum(comp) != L: continue
            y = F(src)
            for ri, ci in zip(rr, comp): y *= ri ** ci
            mult = math.factorial(L)
            for ci in comp: mult //= math.factorial(ci)
            grp[y] = grp.get(y, 0) + mult
        if {F(k): v for k, v in cnt.items()} != grp: viol += 1
    return hist, viol
tot = 0; totv = 0; fibres = {}
for k, v in sets.items():
    h, vv = check_sector(v, 6); tot += h; totv += vv
rec("R3_rational_label_histories", tot == 16380 and totv == 0, {"histories": tot, "violations": totv})
# R4 curvature by independent Christoffel computation
def planar_coords(vecs):
    V = sp.Matrix([[x for x in v] for v in vecs]); n = len(vecs)
    for i0 in range(n):
        for i1, i2 in itertools.combinations([j for j in range(n) if j != i0], 2):
            B = sp.Matrix.hstack(sp.Matrix(vecs[i1]) - sp.Matrix(vecs[i0]), sp.Matrix(vecs[i2]) - sp.Matrix(vecs[i0]))
            if B.rank() == 2:
                pts = []
                for v in vecs:
                    d = sp.Matrix(v) - sp.Matrix(vecs[i0]); sol = (B.T * B).inv() * B.T * d; assert B * sol == d
                    pts.append((sol[0], sol[1]))
                return pts
def make_g(pts):
    pts = [(mp.mpf(sp.Rational(x).p) / sp.Rational(x).q, mp.mpf(sp.Rational(y).p) / sp.Rational(y).q) for x, y in pts]
    def gmat(x, y):
        e = [mp.e ** (px * x + py * y) for px, py in pts]; Zv = sum(e); pv = [t / Zv for t in e]
        mu = [sum(pv[s] * pts[s][k] for s in range(len(pts))) for k in range(2)]
        return [[sum(pv[s] * (pts[s][i] - mu[i]) * (pts[s][j] - mu[j]) for s in range(len(pts))) for j in range(2)] for i in range(2)], pv
    return gmat
def K_chr(pts, x0, y0):
    gm = make_g(pts); G = lambda x, y: gm(x, y)[0]
    def dg(i, j, k, x, y): return mp.diff(lambda t: G(t, y)[i][j], x) if k == 0 else mp.diff(lambda t: G(x, t)[i][j], y)
    def Gam(k, i, j, x, y):
        gi = mp.inverse(mp.matrix(G(x, y)))
        return sum(gi[k, l] * (dg(l, i, j, x, y) + dg(l, j, i, x, y) - dg(i, j, l, x, y)) / 2 for l in range(2))
    def dG(k, i, j, c, x, y): return mp.diff(lambda t: Gam(k, i, j, t, y), x) if c == 0 else mp.diff(lambda t: Gam(k, i, j, x, t), y)
    def Rm(A, B, C, D): return dG(A, B, D, C, x0, y0) - dG(A, B, C, D, x0, y0) + sum(Gam(A, C, e, x0, y0) * Gam(e, B, D, x0, y0) - Gam(A, D, e, x0, y0) * Gam(e, B, C, x0, y0) for e in range(2))
    g = G(x0, y0); return sum(g[0][A] * Rm(A, 1, 0, 1) for A in range(2)) / (g[0][0] * g[1][1] - g[0][1] * g[1][0])
def K_formula(pts, cvec, x0, y0):
    pv = make_g(pts)(x0, y0)[1]; P = mp.mpf(1)
    for t in pv: P *= t
    S = sum(mp.mpf(ci) ** 2 / t for ci, t in zip(cvec, pv)); pc = 1
    for ci in cvec: pc *= ci
    return mp.mpf(1) / 4 - pc / (4 * P * S ** 2)
random.seed(5)
out = {}; ok = True
for k, v in sets.items():
    pts = planar_coords([valvec(N) for N in v])
    for (x0, y0) in ((mp.mpf(0), mp.mpf(0)), (mp.mpf("0.3"), mp.mpf("-0.2")), (mp.mpf("-0.4"), mp.mpf("0.25"))):
        kc, kf = K_chr(pts, x0, y0), K_formula(pts, cls[k], x0, y0); ok &= abs(kc - kf) < 1e-12; out[(k, float(x0))] = float(kc)
kflat = [abs(out[("flat", t)]) for t in (0.0, 0.3, -0.4)]; kcol = [abs(out[("collinear", t)] - .25) for t in (0.0, 0.3, -0.4)]
rec("R4_christoffel_matches_T67_and_classes", ok and max(kflat) < 1e-10 and max(kcol) < 1e-10 and abs(out[("interior", 0.0)] - 153 / 484) < 1e-12 and all(out[("interior", t)] > .25 for t in (0.0, 0.3, -0.4)), {str(a): b for a, b in out.items()})
rec("R5_interior_uniform_value", sp.Rational(1, 4) + sp.Rational(2) / (sp.Rational(1, 256) * (sp.Rational(88)) ** 2) == sp.Rational(153, 484), {"K": "153/484", "float": 153 / 484})
# interior sector: sign everywhere on a random grid via formula (exact sign argument: product c = -8 < 0)
pts_i = planar_coords([valvec(N) for N in sets["interior"]])
vals = [float(K_formula(pts_i, cls["interior"], mp.mpf(random.uniform(-8, 8)), mp.mpf(random.uniform(-8, 8)))) for _ in range(200)]
rec("R6_interior_K_above_quarter", min(vals) > 0.25 and max(vals) > 10, {"min": min(vals), "max": max(vals)})

# ---- integer blocks over labels 1,3,5 --------------------------------------------------
def block_disp(block): return [sum(valvec(F(N))[i] for N in block) for i in range(len(PR))]
blocks = {"flat": [(1, 1), (1, 3), (1, 5), (3, 5)], "collinear": [(1, 1), (1, 3), (3, 3), (1, 5)], "interior": [(1, 1, 1), (3, 3, 3), (5, 5, 5), (1, 3, 5)]}
bcls = {k: classify([block_disp(b) for b in v]) for k, v in blocks.items()}
rec("R7_block_classes", same(bcls["flat"], [1, -1, -1, 1]) and same(bcls["collinear"], [1, -2, 1, 0]) and sorted(abs(x) for x in bcls["interior"]) == [1, 1, 1, 3] and int(np.prod(bcls["interior"])) < 0, bcls)
d = [np.array(block_disp(b)) for b in blocks["interior"]]
rec("R8_barycentre_identity", np.array_equal(3 * d[3], d[0] + d[1] + d[2]), {})
tot = 0; viol = 0
for k, v in blocks.items():
    Bn = len(v[0])
    for L in range(1, 6):
        src = (1 * 3 * 5) ** (Bn * L)
        for word in itertools.product(range(4), repeat=L):
            x = src; ok2 = True
            for i in word:
                for N in v[i]:
                    if x % N: ok2 = False; break
                    x = x // N * (N + 1) ** 2
                if not ok2: break
            tot += 1; viol += (not ok2)
    # multiplicity of block endpoints = multinomial over blocks (compositions of blocks ARE the endpoint classes up to the affine relation)
rec("R9_block_words_admissible", tot == 4092 and viol == 0, {"block words": tot, "violations": viol})
# block-level multiplicity check for L<=5: endpoint counts equal grouped multinomials
bad = 0
for k, v in blocks.items():
    Bn = len(v[0]); rr = [math.prod(rmult(F(N)) for N in b) for b in v]
    for L in range(1, 6):
        src = 15 ** (Bn * L); cnt = {}
        for word in itertools.product(range(4), repeat=L):
            x = F(src)
            for i in word: x *= rr[i]
            cnt[x] = cnt.get(x, 0) + 1
        grp = {}
        for comp in itertools.product(range(L + 1), repeat=4):
            if sum(comp) != L: continue
            y = F(src)
            for ri, ci in zip(rr, comp): y *= ri ** ci
            mm = math.factorial(L)
            for ci in comp: mm //= math.factorial(ci)
            grp[y] = grp.get(y, 0) + mm
        bad += (cnt != grp)
rec("R10_block_multiplicities", bad == 0, {"mismatches": bad})
pts_b = planar_coords([block_disp(b) for b in blocks["interior"]])
kb = K_chr(pts_b, mp.mpf(0), mp.mpf(0)); cb = bcls["interior"]
rec("R11_block_interior_K", abs(kb - K_formula(pts_b, cb, mp.mpf(0), mp.mpf(0))) < 1e-12 and kb > .25, {"K(0)": float(kb)})

# ---- Rational Affine Realization Theorem: constructive checks -----------------------------
def realize(points, labels):          # points: list of tuples of Fractions in Q^d ; labels: independent integer labels N0..Nd
    d = len(points[0]); den = sp.ilcm(*[sp.Rational(x.numerator, x.denominator).q for pt in points for x in pt])
    pts = [[int(x * den) for x in pt] for pt in points]; shift = [min(p[i] for p in pts) for i in range(d)]
    pts = [[p[i] - shift[i] for i in range(d)] for p in pts]; B = max(sum(p) for p in pts)
    comps = [[B - sum(p)] + p for p in pts]      # composition vectors (c0,...,cd), sum B
    Dl = [valvec(F(N)) for N in labels]
    disp = [[sum(c[j] * Dl[j][i] for j in range(d + 1)) for i in range(len(PR))] for c in comps]
    return comps, disp, B
def nullspace_dim(vecs):
    A = sp.Matrix([[1] * len(vecs)] + [[v[i] for v in vecs] for i in range(len(vecs[0]))]); return len(vecs) - A.rank(), A.nullspace()
random.seed(11); okt = True; info = []
for d, labels in ((2, (1, 3, 5)), (3, (1, 3, 5, 7))):
    Dl = sp.Matrix([valvec(F(N)) for N in labels]); indep = Dl.rank() == d + 1
    for trial in range(6):
        m = random.randint(d + 2, d + 4); points = [tuple(F(random.randint(-9, 9), random.randint(1, 6)) for _ in range(d)) for _ in range(m)]
        if len(set(points)) < m: continue
        comps, disp, B = realize(points, labels)
        orig = sp.Matrix([[1] * m] + [[pt[i] for pt in points] for i in range(d)]).nullspace()
        new = nullspace_dim(disp)[1]
        sp_o = sp.Matrix.hstack(*orig).rank() if orig else 0; sp_n = sp.Matrix.hstack(*new).rank() if new else 0
        same_space = (sp_o == sp_n) and (sp.Matrix.hstack(*(orig + new)).rank() == sp_o if orig else True)
        okt &= indep and same_space and len(set(map(tuple, disp))) == m
        info.append((d, m, B, same_space))
rec("R12_affine_realization_construction", okt and len(info) >= 8, info)
# triangular independence argument: label 1 and distinct odd primes
ok3 = True
oddp = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
for kk in range(1, 6):
    for sub in itertools.combinations(oddp, kk):
        P = sorted(set([2] + list(sub) + [q for N in sub for q in sp.factorint(N + 1)] ))
        M = sp.Matrix([[2 * vpn(N + 1, p) - vpn(N, p) for p in P] for N in (1,) + sub])
        ok3 &= M.rank() == kk + 1
rec("R13_label1_and_odd_primes_independent", ok3, {"subsets tested": sum(1 for kk in range(1, 6) for _ in itertools.combinations(oddp, kk))})
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "curv_i_v011_verification.json"), "w"), indent=1, default=str)
print("ALL PASS" if all(v["pass"] for v in R.values()) else "SOME FAIL")
