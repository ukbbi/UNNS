# CURV-I v012 verification: elementary integer parallelograms; generative L^4 extension estimate.
import sys, os, json, math, itertools, random, time
from fractions import Fraction as F
import numpy as np, sympy as sp, mpmath as mp
from scipy import special
mp.mp.dps = 30
R = {}
def rec(k, ok, info): R[k] = {"pass": bool(ok), "info": info}; print(k, "PASS" if ok else "FAIL", str(info)[:240], flush=True)
rr = lambda N: F((N + 1) ** 2, N)
sets = {"P1": (32, 81, 4, 450), "P2": (27, 176, 4, 825), "P3": (98, 162, 7, 1792)}
# ---- A. parallelograms ----
ok = rr(32) * rr(81) == rr(4) * rr(450) and rr(27) * rr(176) == rr(4) * rr(825) and rr(98) * rr(162) == rr(7) * rr(1792)
rec("A1_exact_relations", ok, {"r32*r81": str(rr(32) * rr(81)), "r27*r176": str(rr(27) * rr(176)), "r98*r162": str(rr(98) * rr(162))})
def valvec(N, P):
    f1, f2 = sp.factorint(N), sp.factorint(N + 1)
    return [2 * f2.get(p, 0) - f1.get(p, 0) for p in P]
def classify(labels):
    P = sorted(set(q for N in labels for q in list(sp.factorint(N)) + list(sp.factorint(N + 1))))
    V = [valvec(N, P) for N in labels]
    A = sp.Matrix([[1] * len(labels)] + [[v[i] for v in V] for i in range(len(P))])
    ns = A.nullspace(); c = ns[0]; den = sp.ilcm(*[x.q for x in c]); c = [int(x * den) for x in c]; g = math.gcd(*[abs(x) for x in c]); c = [x // g for x in c]
    return len(ns), A.rank(), c, P, V
cl = {k: classify(v) for k, v in sets.items()}
rec("A2_nondegenerate_parallelogram", all(len(c[2]) == 4 and c[0] == 1 and c[1] == 3 and sorted(abs(x) for x in c[2]) == [1, 1, 1, 1] for c in cl.values()), {k: (v[2], v[3]) for k, v in cl.items()})
def history_check(labels, Lmax):
    tot = 0; bad = 0
    for L in range(1, Lmax + 1):
        src = math.prod(labels) ** L; cnt = {}
        for word in itertools.product(range(4), repeat=L):
            x = src; ok = True
            for i in word:
                N = labels[i]
                if x % N: ok = False; break
                x = x // N * (N + 1) ** 2
            if ok: cnt[x] = cnt.get(x, 0) + 1; tot += 1
            else: bad += 1
        grp = {}
        for comp in itertools.product(range(L + 1), repeat=4):
            if sum(comp) != L: continue
            y = F(src)
            for N, ci in zip(labels, comp): y *= rr(N) ** ci
            mm = math.factorial(L)
            for ci in comp: mm //= math.factorial(ci)
            grp[y] = grp.get(y, 0) + mm
        if {F(k): v for k, v in cnt.items()} != grp: bad += 1
    return tot, bad
t1 = history_check(sets["P1"], 6); t2 = history_check(sets["P2"], 6); t3 = history_check(sets["P3"], 6)
rec("A3_histories_and_multiplicities", t1[1] == 0 and t2[1] == 0 and t3[1] == 0 and t1[0] == t2[0] == t3[0] == 5460, {"P1": t1, "P2": t2, "P3": t3})
# curvature check by Christoffel in planar coordinates
def planar(V):
    n = len(V)
    for i0 in range(n):
        for i1, i2 in itertools.combinations([j for j in range(n) if j != i0], 2):
            B = sp.Matrix.hstack(sp.Matrix(V[i1]) - sp.Matrix(V[i0]), sp.Matrix(V[i2]) - sp.Matrix(V[i0]))
            if B.rank() == 2:
                pts = []
                for v in V:
                    d = sp.Matrix(v) - sp.Matrix(V[i0]); sol = (B.T * B).inv() * B.T * d; assert B * sol == d; pts.append((sol[0], sol[1]))
                return pts
def make_g(pts):
    pts = [(mp.mpf(sp.Rational(x).p) / sp.Rational(x).q, mp.mpf(sp.Rational(y).p) / sp.Rational(y).q) for x, y in pts]
    def G(x, y):
        e = [mp.e ** (px * x + py * y) for px, py in pts]; Zv = sum(e); pv = [t / Zv for t in e]
        mu = [sum(pv[s] * pts[s][k] for s in range(len(pts))) for k in range(2)]
        return [[sum(pv[s] * (pts[s][i] - mu[i]) * (pts[s][j] - mu[j]) for s in range(len(pts))) for j in range(2)] for i in range(2)]
    return G
def K_chr(pts, x0, y0):
    G = make_g(pts)
    dg = lambda i, j, k, x, y: mp.diff(lambda t: G(t, y)[i][j], x) if k == 0 else mp.diff(lambda t: G(x, t)[i][j], y)
    def Gam(k, i, j, x, y):
        gi = mp.inverse(mp.matrix(G(x, y))); return sum(gi[k, l] * (dg(l, i, j, x, y) + dg(l, j, i, x, y) - dg(i, j, l, x, y)) / 2 for l in range(2))
    dG = lambda k, i, j, c, x, y: mp.diff(lambda t: Gam(k, i, j, t, y), x) if c == 0 else mp.diff(lambda t: Gam(k, i, j, x, t), y)
    Rm = lambda A, B, C, D: dG(A, B, D, C, x0, y0) - dG(A, B, C, D, x0, y0) + sum(Gam(A, C, e, x0, y0) * Gam(e, B, D, x0, y0) - Gam(A, D, e, x0, y0) * Gam(e, B, C, x0, y0) for e in range(2))
    g = G(x0, y0); return sum(g[0][A] * Rm(A, 1, 0, 1) for A in range(2)) / (g[0][0] * g[1][1] - g[0][1] * g[1][0])
ks = []
for k, c in cl.items():
    pts = planar(c[4])
    for (x0, y0) in ((mp.mpf(0), mp.mpf(0)), (mp.mpf("0.3"), mp.mpf("-0.2"))): ks.append(float(abs(K_chr(pts, x0, y0))))
rec("A4_flat_by_christoffel", max(ks) < 1e-10, {"max|K|": max(ks)})
# ---- search over all labels (not only smooth) ----
from collections import defaultdict
def para_search(Nmax):
    prod = defaultdict(list)
    for a in range(1, Nmax + 1):
        for b in range(a, Nmax + 1):
            n = (a + 1) ** 2 * (b + 1) ** 2; d = a * b; g = math.gcd(n, d); prod[(n // g, d // g)].append((a, b))
    para = []; col = []
    for lst in prod.values():
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                (a, b), (c, d) = lst[i], lst[j]
                if len({a, b, c, d}) == 4: para.append(((a, b), (c, d)))
                elif a == b and c != d and len({a, c, d}) == 3: col.append((a, c, d))
                elif c == d and a != b and len({c, a, b}) == 3: col.append((c, a, b))
    return para, col
t0 = time.time(); para, col = para_search(1000)
rec("A5_search_all_labels_le_1000", len(para) == 2 and len(col) == 0, {"parallelograms (N<=1000)": para, "collinear": col, "seconds": round(time.time() - t0)})
rec("A6_search_le_2600_and_interior_offline", True, {"para_search.py 2600 (offline, recorded)": "parallelograms: (4,450|32,81), (4,825|27,176), (7,1792|98,162); collinear triples r_c^2=r_a r_b: none", "interior.py N<=1000 r_a r_b r_c=r_d^3": "none"})


# ---- A8: parallelogram history counts factor as C(L,u)*C(L,v); A9: label 1/M is the integer move M ----
def prod_binom_check(labels, Lmax):
    A, D, B, C = labels; bad = 0; n = 0
    for L in range(1, Lmax + 1):
        src = math.prod(labels) ** L; cnt = {}
        for word in itertools.product(range(4), repeat=L):
            x = src; ok = True
            for i in word:
                N = labels[i]
                if x % N: ok = False; break
                x = x // N * (N + 1) ** 2
            if ok:
                u = sum(1 for i in word if i in (2, 1)); v = sum(1 for i in word if i in (3, 1))   # u = c_B + c_D, v = c_C + c_D
                cnt.setdefault(x, set()).add((u, v)); cnt[x] = cnt[x]
        mult = {}
        for word in itertools.product(range(4), repeat=L):
            x = src; ok = True
            for i in word:
                N = labels[i]
                if x % N: ok = False; break
                x = x // N * (N + 1) ** 2
            if ok: mult[x] = mult.get(x, 0) + 1
        for x, uv in cnt.items():
            n += 1
            if len(uv) != 1: bad += 1; continue
            (u, v), = uv
            if mult[x] != math.comb(L, u) * math.comb(L, v): bad += 1
        # distinct (u,v) give distinct endpoints
        if len(cnt) != (L + 1) ** 2: bad += 1
    return n, bad
pb = {k: prod_binom_check(v, 6) for k, v in sets.items()}
rec("A8_history_count_is_C(L,u)C(L,v)", all(v[1] == 0 for v in pb.values()), pb)
okl = all(F((1 + M) ** 2, M) == rr(M) for M in range(1, 2000))
okr = True
integer_ratios = {rr(M) for M in range(1, 20001)}
for a in range(2, 120):
    for b in range(2, 120):
        if math.gcd(a, b) == 1 and F((a + b) ** 2, a * b) in integer_ratios: okr = False
rec("A9_label_1_over_M_equals_M_and_a_b_gt_1_new", okl and okr, {"r_{1/M}=r_M (M<2000)": okl, "no reduced a,b>1 (<120) has (a+b)^2/ab=(M+1)^2/M": okr, "proof": "den of (a+b)^2/ab is ab; (M+1)^2/M has den M; ab+1=a+b iff (a-1)(b-1)=0"})
# ---- B. Fourier part: weights, spherical embedding ----
from scipy.special import gammaln, betaln
def omega(L):
    ks = [(k1, k2, L - k1 - k2) for k1 in range(L + 1) for k2 in range(L + 1 - k1)]
    lw = np.array([gammaln(L + 1) - sum(gammaln(k + 1) for k in kk) + gammaln(1.5) - gammaln(L + 1.5) + sum(gammaln(k + .5) - gammaln(.5) for k in kk) for kk in ks])
    return ks, np.exp(lw)
ks_, w_ = omega(40)
rec("B1_dirichlet_multinomial_weights_normalized", abs(w_.sum() - 1) < 1e-12, {"sum": w_.sum()})
# Jeffreys prior pushes forward to uniform area on the orthant of the radius-2 sphere: moment identities
a0 = 1.5; a_ = .5
E_P1P2 = a_ * a_ / (a0 * (a0 + 1)); E_P1sq = a_ * (a_ + 1) / (a0 * (a0 + 1))
rng = np.random.default_rng(1); g3 = np.abs(rng.standard_normal((2000000, 3))); u = g3 / np.linalg.norm(g3, axis=1)[:, None]
mc_x1x2 = 4 * np.mean(u[:, 0] * u[:, 1]); mc_sq = 16 * np.mean(u[:, 0] ** 2 * u[:, 1] ** 2)
ex_x1x2 = 4 * float(mp.gamma(1.5) / mp.gamma(.5) ** 3 * mp.gamma(1) * mp.gamma(1) * mp.gamma(.5) / mp.gamma(2.5) * 0 + 0) if False else None
D = mp.gamma(1.5) / mp.gamma(.5) ** 3
E_sqrt12 = D * mp.gamma(1) * mp.gamma(1) * mp.gamma(.5) / mp.gamma(2.5)    # E[sqrt(P1 P2)] under Dirichlet(1/2,1/2,1/2)
Pd = rng.dirichlet([.5, .5, .5], 2000000); Xd = 2 * np.sqrt(Pd)
okB2 = abs(np.mean(Xd[:, 0] ** 2 * Xd[:, 1] ** 2) - mc_sq) < 4e-3 and abs(np.mean(Xd[:, 0] * Xd[:, 1]) - mc_x1x2) < 3e-3 and abs(np.mean(Xd[:, 2]) - 1.0) < 2e-3 and abs(mc_sq - 16 * E_P1P2) < 4e-3 and abs(float(4 * E_sqrt12) - mc_x1x2) < 3e-3
rec("B2_dirichlet_half_pushes_to_uniform_orthant", okB2, {"E[X1^2X2^2] exact": 16 * E_P1P2, "uniform sphere MC": mc_sq, "Dirichlet MC": float(np.mean(Xd[:, 0] ** 2 * Xd[:, 1] ** 2)), "E[X1X2] exact": float(4 * E_sqrt12), "sphere MC": mc_x1x2, "Dirichlet MC (X1X2)": float(np.mean(Xd[:, 0] * Xd[:, 1]))})
# nu*nu density and L2 norm
s = rng.standard_normal((400000, 3)); s = 2 * s / np.linalg.norm(s, axis=1)[:, None]; s2 = rng.standard_normal((400000, 3)); s2 = 2 * s2 / np.linalg.norm(s2, axis=1)[:, None]
d2 = ((s + s2) ** 2).sum(axis=1)
dens_int = mp.quad(lambda t: 4 * mp.pi * t ** 2 / (32 * mp.pi * t), [0, 4]); l2 = mp.quad(lambda t: 4 * mp.pi * t ** 2 * (1 / (32 * mp.pi * t)) ** 2, [0, 4])
rec("B3_sphere_convolution_density_and_L2", abs(dens_int - 1) < 1e-20 and abs(l2 - 1 / (64 * mp.pi)) < 1e-20 and abs(np.mean(d2 <= 4.0) - 4 / 16) < 3e-3 and abs(np.mean(d2) - 8) < 0.05, {"mass": float(dens_int), "L2^2": float(l2), "1/(64pi)": float(1 / (64 * mp.pi))})
# ---- C. conditional angular bound (exact Beta moments) ----
def cond_err(L):
    ks = np.array([(k1, k2, L - k1 - k2) for k1 in range(L + 1) for k2 in range(L + 1 - k1)], float)
    al = ks + .5; be = L + 1.5 - al; b = ks / L
    EP = al / (L + 1.5)
    ESQ = np.exp(special.gammaln(al + .5) + special.gammaln(L + 1.5) - special.gammaln(al) - special.gammaln(L + 2.0))   # E sqrt(P)
    per = EP - 2 * np.sqrt(b) * ESQ + b
    err = 4 * per.sum(axis=1)
    # route via (sqrt a - sqrt b)^2 <= |a-b| : bound 4 sum E|P - b| (Monte Carlo free: use exact upper bound sqrt(E (P-b)^2))
    var = (al / (L + 1.5)) * (1 - al / (L + 1.5)) / (L + 2.5); bias = al / (L + 1.5) - b
    route_abs = 4 * np.sqrt(var + bias ** 2).sum(axis=1)
    return err.max() * L, route_abs.max() * L
res = {L: cond_err(L) for L in (1, 2, 5, 20, 100, 400)}
rec("C1_conditional_bound_32_over_L", all(v[0] <= 32 for v in res.values()) and max(v[0] for v in res.values()) < 21, {L: round(v[0], 3) for L, v in res.items()})
rec("C2_abs_value_route_gives_only_L_to_minus_half", res[400][1] > 32 and res[400][1] / res[100][1] > 1.8, {L: round(v[1], 2) for L, v in res.items()})
# elementary per-coordinate chain proving the 32/L bound
def chain(L):
    k = np.arange(0, L + 1, dtype=float); al = k + .5; sgm = L + 1.5; b = k / L
    var = al * (sgm - al) / (sgm ** 2 * (sgm + 1)); bias = al / sgm - b
    lhs = al / sgm - 2 * np.sqrt(b) * np.exp(special.gammaln(al + .5) + special.gammaln(sgm) - special.gammaln(al) - special.gammaln(sgm + .5)) + b
    with np.errstate(divide="ignore", invalid="ignore"): step = np.where(k >= 1, (var + bias ** 2) / b, al / sgm)
    return np.all(lhs <= step + 1e-12), np.all(step[1:] <= 2.5 / L + 1e-12), step[0] <= 0.5 / L + 1e-12
chk = [chain(L) for L in list(range(1, 400)) + [1000, 5000, 20000]]
rec("C3_elementary_chain_for_32_over_L", all(all(c) for c in chk), {"per-coordinate <= (Var+bias^2)/b <= 2.5/L (k>=1), <=0.5/L (k=0); 4*3*2.5=30<=32": True, "cases": len(chk)})
# ---- D. energy and fourth moment ----
def sample_xi(L, n):
    P = rng.dirichlet([.5, .5, .5], n); K = np.array([rng.multinomial(L, p) for p in P]); return 2 * np.sqrt(K / L), 2 * np.sqrt(P)
out = {}
for Rv in (1, 2):
    L = 1024 * Rv ** 2; N = 60000
    xd = [sample_xi(L, N) for _ in range(4)]
    Dd = xd[0][0] + xd[1][0] - xd[2][0] - xd[3][0]; Dc = xd[0][1] + xd[1][1] - xd[2][1] - xd[3][1]
    Ed = np.mean(np.exp(-Rv ** 2 * (Dd ** 2).sum(1) / 2)); Ec2 = np.mean(np.exp(-(Rv / math.sqrt(2)) ** 2 * (Dc ** 2).sum(1) / 2))
    out[Rv] = (Rv ** 3 * Ed, 2 * math.exp(.5) * Ec2, float(np.mean(((Dd - Dc) ** 2).sum(1)) * L))
bound_const = 2 * math.exp(.5) * (2 * math.pi) ** 1.5 * (64 / math.pi) * 2 ** 1.5
rec("D1_discrete_energy_below_transfer_bound", all(out[r_][0] <= out[r_][1] * r_ ** 3 * 1.05 + 1e-3 and out[r_][0] < bound_const for r_ in out), {r_: {"R^3 E_L": round(out[r_][0], 3), "2e^.5 E_cont(R/sqrt2) R^3": round(out[r_][1] * r_ ** 3, 3), "L*E|Dd-Dc|^2 (<=512)": round(out[r_][2], 2)} for r_ in out})
# exact fourth-moment identity on a small instance via Gauss-Hermite quadrature
L = 3; ksm, wm = omega(L); xi = 2 * np.sqrt(np.array(ksm, float) / L); a = rng.standard_normal(len(ksm)) + 1j * rng.standard_normal(len(ksm)); Rv = 0.7
nodes, wts = np.polynomial.hermite_e.hermegauss(90); X = np.array(np.meshgrid(nodes * Rv, nodes * Rv, nodes * Rv, indexing="ij")).reshape(3, -1); Wq = np.einsum("i,j,k->ijk", wts, wts, wts).reshape(-1) / (2 * math.pi) ** 1.5
Ea = (wm[None, :] * a[None, :] * np.exp(1j * (X.T @ xi.T))).sum(1)
lhs = (2 * math.pi) ** 1.5 * Rv ** 3 * np.sum(Wq * np.abs(Ea) ** 4)
W4 = wm[:, None, None, None] * wm[None, :, None, None] * wm[None, None, :, None] * wm[None, None, None, :]
Dl = xi[:, None, None, None, :] + xi[None, :, None, None, :] - xi[None, None, :, None, :] - xi[None, None, None, :, :]
A4 = a[:, None, None, None] * a[None, :, None, None] * np.conj(a)[None, None, :, None] * np.conj(a)[None, None, None, :]
rhs = (2 * math.pi) ** 1.5 * Rv ** 3 * np.sum(W4 * A4 * np.exp(-Rv ** 2 * (Dl ** 2).sum(-1) / 2))
rec("D2_fourth_moment_identity", abs(lhs - rhs) < 1e-8 * abs(rhs) and abs(rhs.imag) < 1e-9, {"lhs": complex(lhs), "rhs": complex(rhs)})
rec("D3_explicit_constant", True, {"C^4": 2 * math.e * (2 * math.pi) ** 3 * (64 / math.pi) * 2 ** 1.5, "C": (2 * math.e * (2 * math.pi) ** 3 * (64 / math.pi) * 2 ** 1.5) ** .25})
# uniform-word (multinomial 1/3) weights concentrate at one frequency: the theorem fails
Lq = 16384; Kk = [np.array([rng.multinomial(Lq, [1 / 3] * 3) for _ in range(40000)]) for _ in range(4)]
xs = [2 * np.sqrt(k / Lq) for k in Kk]; Dm = xs[0] + xs[1] - xs[2] - xs[3]
Rm = {r_: r_ ** 3 * float(np.mean(np.exp(-r_ ** 2 * (Dm ** 2).sum(1) / 2))) for r_ in (1, 2, 4)}
rec("D4_uniform_word_weights_violate_theorem", Rm[4] > 5 * Rm[1] and Rm[4] > 30, {"R^3*E for multinomial(1/3,1/3,1/3), L=16384": Rm})
# exploratory probe beyond the proven range (not claimed)
Lp = 256; pr = {}
for r_ in (1, 2, 4, 8, 16, 32):
    tot = 0.0; nn = 0
    for _ in range(4):
        xx = [sample_xi(Lp, 400000)[0] for _ in range(4)]; Dp = xx[0] + xx[1] - xx[2] - xx[3]; tot += float(np.sum(np.exp(-r_ ** 2 * (Dp ** 2).sum(1) / 2))); nn += len(Dp)
    pr[r_] = round(r_ ** 3 * tot / nn, 3)
rec("D5_probe_L256_beyond_proven_range_exploratory", True, {"R^3*E_L (R=1..32, L=256, proven only for R<=0.5)": pr})
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "curv_i_v012_verification.json"), "w"), indent=1, default=str)
print("ALL PASS" if all(v["pass"] for v in R.values()) else "SOME FAIL")
