# CURV-I v014 verification: SSS resonances (rectangle characterization), separation bound, near-resonance mass bound.
import sys, os, json, math, itertools, time
from collections import defaultdict
import numpy as np
from scipy.spatial import cKDTree
from scipy.special import gammaln
R = {}
def rec(k, ok, info): R[k] = {"pass": bool(ok), "info": info}; print(k, "PASS" if ok else "FAIL", str(info)[:320], flush=True)
rng = np.random.default_rng(14)
def sqfree(n):
    if n == 0: return (1, 0)
    m = 1; s = 1; d = 2; x = n
    while d * d <= x:
        e = 0
        while x % d == 0: x //= d; e += 1
        if e % 2: m *= d
        s *= d ** (e // 2); d += 1
    return (m * x, s)
SFc = {}
def sf(n):
    if n not in SFc: SFc[n] = sqfree(n)
    return SFc[n]
Pm = (1 << 61) - 1; Hh = {}
def Hval(i, m):
    if (i, m) not in Hh: Hh[(i, m)] = int(rng.integers(1, Pm))
    return Hh[(i, m)]
def pts_of(L): return [(a, b, L - a - b) for a in range(L + 1) for b in range(L + 1 - a)]
def exact_pair(a, b):
    key = []
    for i in range(3):
        d = defaultdict(int)
        for k in (a, b):
            if k[i]: m, s = sf(k[i]); d[m] += s
        key.append(tuple(sorted(d.items())))
    return tuple(key)
def hash_keys(pts):
    key = np.zeros(len(pts), dtype=np.uint64)
    for j, k in enumerate(pts):
        t = 0
        for i in range(3):
            m, s = sf(k[i]); t = (t + s * Hval(i, m)) % Pm
        key[j] = t
    return key
def resonances(L):
    pts = pts_of(L); N = len(pts); key = hash_keys(pts)
    pk = ((key[:, None] + key[None, :]) % np.uint64(Pm)).ravel(); order = np.argsort(pk, kind="stable"); ps = pk[order]
    bnd = np.flatnonzero(np.diff(ps)) + 1; st = np.concatenate(([0], bnd)); en = np.concatenate((bnd, [len(ps)]))
    quads = []
    for s, e in zip(st, en):
        if e - s < 2: continue
        pairs = [(int(i) // N, int(i) % N) for i in order[s:e]]
        for p in pairs:
            for q in pairs:
                if sorted(p) == sorted(q): continue
                A = (pts[p[0]], pts[p[1]], pts[q[0]], pts[q[1]])
                if exact_pair(A[0], A[1]) != exact_pair(A[2], A[3]): continue
                t = ''.join('T' if sorted([A[0][c], A[1][c]]) == sorted([A[2][c], A[3][c]]) else 'S' for c in range(3))
                quads.append((A, ''.join(sorted(t, reverse=True)).replace('TSS', 'SST')))
    return quads
# ---- A. SSS resonances ----
cnt = {}; first = None; ex32 = None
for L in range(1, 46):
    qs = resonances(L); c = defaultdict(int)
    for A, t in qs: c[t] += 1
    cnt[L] = dict(c)
    if c.get('SSS') and first is None: first = L
sss_L = [L for L in cnt if cnt[L].get('SSS')]
rec("A1_SSS_enumeration_L_le_45", first == 32 and sss_L == [32, 41] and cnt[32]['SSS'] == 24 and cnt[41]['SSS'] == 48 and all(set(v) <= {'SST', 'SSS'} for v in cnt.values()), {"L with SSS": sss_L, "counts": {32: cnt[32], 41: cnt[41]}, "no TTS/TTT-nontrivial types": True})
A, B, C, D = (4, 4, 24), (16, 16, 0), (1, 25, 6), (25, 1, 6)
xi = lambda k, L=32: 2 * np.sqrt(np.array(k, float) / L)
ok = np.allclose(xi(A) + xi(B), xi(C) + xi(D), atol=1e-14) and exact_pair(A, B) == exact_pair(C, D) and all(sum(k) == 32 for k in (A, B, C, D))
types = ''.join('T' if sorted([A[c], B[c]]) == sorted([C[c], D[c]]) else 'S' for c in range(3))
rec("A2_example_L32", ok and types == "SSS", {"A,B,C,D": (A, B, C, D), "types": types})

# exact (tuple-verified) recount of the v013 table entries
ex = {}
for L in (64, 100):
    qs = resonances(L); c = defaultdict(int)
    for A_, t in qs: c[t] += 1
    ex[L] = dict(c)
rec("A6_exact_recount_v013_table", sum(ex[64].values()) == 2328 and sum(ex[100].values()) == 5664 and set(ex[100]) <= {"SST", "SSS"}, {"L=64": ex[64], "L=100": ex[100], "note": "hash only groups candidates; every reported quadruple is verified with exact squarefree arithmetic"})
# rectangle characterization: nontrivial resonance <=> the four generated points form a nondegenerate rectangle
okrect = True; nq = 0
for L in (8, 16, 24, 32, 41):
    for (Aq, t) in resonances(L):
        X = [xi(k, L) for k in Aq]; nq += 1
        d1 = np.dot(X[0] - X[2], X[0] - X[3]); okrect &= abs(d1) < 1e-12 and np.linalg.norm(X[0] - X[2]) > 1e-9 and np.linalg.norm(X[0] - X[3]) > 1e-9
rec("A3_resonance_is_inscribed_rectangle", okrect, {"quadruples checked": nq, "statement": "xi_A+xi_B=xi_C+xi_D on a sphere with {A,B}!={C,D} <=> A,C,B,D vertices of a nondegenerate rectangle (AB, CD diameters of one circle)"})
# infinite family: u=(x,y,-x-y), v=(x',y',-x'-y') with equal norm, |u_i|!=|v_i|, c>=max
def family(u, v, c):
    A = tuple((c + a) ** 2 for a in u); B = tuple((c - a) ** 2 for a in u); C = tuple((c + a) ** 2 for a in v); D = tuple((c - a) ** 2 for a in v)
    L = sum(A); return A, B, C, D, L
u = (1, 2, -3); v = (2, -3, 1); allok = True; Ls = []
for c in range(3, 40):
    A_, B_, C_, D_, L_ = family(u, v, c); Ls.append(L_)
    X = [xi(k, L_) for k in (A_, B_, C_, D_)]
    allok &= all(sum(k) == L_ for k in (A_, B_, C_, D_)) and np.allclose(X[0] + X[1], X[2] + X[3], atol=1e-13) and L_ == 3 * c * c + 14
    allok &= all(sorted([A_[i], B_[i]]) != sorted([C_[i], D_[i]]) for i in range(3))
rec("A4_infinite_SSS_family_distinct_points", allok and Ls[0] == 41 and len(set(Ls)) == len(Ls), {"L=3c^2+14, c>=3": Ls[:5], "c=3 gives L=41": Ls[0] == 41, "note": "(k,L)->(tk,tL) leaves xi unchanged, so scaling by t re-uses the same four points"})
# scaling invariance of xi
rec("A5_scaling_leaves_frequencies_unchanged", all(np.allclose(xi(tuple(t * x for x in A), 32 * t), xi(A, 32)) for t in range(1, 8)), {"xi_{tk} at tL equals xi_k at L": True})
# ---- B. separation ----
def min_z(n):
    r = np.sqrt(np.arange(n + 1, dtype=float)); best = 1.0
    S = (r[:, None] + r[None, :]); iu = np.triu_indices(n + 1)
    sums = np.sort(S[iu]); d = np.diff(sums); d = d[d > 1e-9]   # exact ties between distinct pairs give 0; tolerance well below any gap checked here
    return d.min()
mz = {n: min_z(n) for n in (10, 20, 40, 80, 160)}
okz = all(mz[n] >= 1 / (864 * n ** 3.5) for n in mz)
slope = math.log(mz[160] / mz[40]) / math.log(4)
rec("B1_coordinate_separation_bound", okz, {n: (float(mz[n]), 1 / (864 * n ** 3.5)) for n in mz} | {"empirical slope n=40..160": round(slope, 2)})
def min_gap3(L):
    pts = pts_of(L); key = hash_keys(pts); X = 2 * np.sqrt(np.array(pts, float) / L); N = len(pts)
    pk = ((key[:, None] + key[None, :]) % np.uint64(Pm)).ravel(); u_, idx = np.unique(pk, return_index=True)
    ii, jj = idx // N, idx % N; S = X[ii] + X[jj]; tr = cKDTree(S); d, _ = tr.query(S, k=2); return d[:, 1].min(), len(u_)
mg = {L: min_gap3(L) for L in (8, 12, 16, 24, 32, 40)}
okg = all(mg[L][0] >= 1 / (432 * L ** 4) for L in mg)
sg = math.log(mg[40][0] / mg[16][0]) / math.log(40 / 16)
rec("B2_vector_separation_bound_1_over_432_L4", okg, {L: (float(v[0]), 1 / (432 * L ** 4)) for L, v in mg.items()} | {"empirical log-log slope L=16..40": round(sg, 2)})
# ---- C. near-resonance mass ----
def sample_K(L, n):
    P = rng.dirichlet([.5, .5, .5], n); k1 = rng.binomial(L, P[:, 0]); k2 = rng.binomial(L - k1, np.clip(P[:, 1] / (1 - P[:, 0]), 0, 1)); return np.stack([k1, k2, L - k1 - k2], 1)
L = 10 ** 6; n = 2000000
xs = [2 * np.sqrt(sample_K(L, n) / L) for _ in range(4)]; Dd = xs[0] + xs[1] - xs[2] - xs[3]; nd = np.linalg.norm(Dd, axis=1)
h = math.sqrt(960 / L); out = {}; okm = True
for dl in (0.002, 0.005, 0.01, 0.02):
    mc = float(np.mean(nd <= dl)); bd = min(1, 512 / 3 * (dl + h) ** 3); out[dl] = (mc, bd); okm &= mc <= bd
rec("C1_near_resonance_mass_bound", okm, {"L=1e6, h": h, "delta: (MC mass, bound)": out})
# the intermediate second-moment constant: E|Delta_c - Delta_d|^2 <= 480/L (measured L*E)
Lc = 4096; Pc = [rng.dirichlet([.5, .5, .5], 100000) for _ in range(4)]
Kc = []; 
for Pp in Pc:
    k1 = rng.binomial(Lc, Pp[:, 0]); k2 = rng.binomial(Lc - k1, np.clip(Pp[:, 1] / (1 - Pp[:, 0]), 0, 1)); Kc.append(np.stack([k1, k2, Lc - k1 - k2], 1))
Dc = 2 * (np.sqrt(Pc[0]) + np.sqrt(Pc[1]) - np.sqrt(Pc[2]) - np.sqrt(Pc[3])); Ddc = 2 * (np.sqrt(Kc[0] / Lc) + np.sqrt(Kc[1] / Lc) - np.sqrt(Kc[2] / Lc) - np.sqrt(Kc[3] / Lc))
rec("C2_coupling_second_moment_480_over_L", float(np.mean(((Dc - Ddc) ** 2).sum(1)) * Lc) <= 480, {"measured L*E|Dc-Dd|^2 (unconditional coupling, independent K given P)": float(np.mean(((Dc - Ddc) ** 2).sum(1)) * Lc)})
# energy consequence: E_L(R) <= (2048/3)[3 sqrt(pi/2) R^-3 + (960/L)^{3/2}]
def Ebound(Rr, Lr): return 2048 / 3 * (3 * math.sqrt(math.pi / 2) * Rr ** -3 + (960 / Lr) ** 1.5)
Lq = 10 ** 6; Rv = {r_: float(np.mean(np.exp(-r_ ** 2 * (Dd ** 2).sum(1) / 2))) for r_ in (4, 8, 16)}
rec("C3_energy_consequence", all(Rv[r_] <= Ebound(r_, Lq) for r_ in Rv) and abs(2048 / 3 * 3 * math.sqrt(math.pi / 2) - 2566.9) < 1, {"R: (E_L(R) MC at L=1e6, bound)": {r_: (Rv[r_], Ebound(r_, Lq)) for r_ in Rv}, "R^3 E MC": {r_: Rv[r_] * r_ ** 3 for r_ in Rv}})
# ---- D. near-resonance population below the statistical scale (data, L=40) ----
def population(L, deltas):
    pts = pts_of(L); key = hash_keys(pts); X = 2 * np.sqrt(np.array(pts, float) / L); N = len(pts)
    pk = ((key[:, None] + key[None, :]) % np.uint64(Pm)).ravel(); u_, idx, mult = np.unique(pk, return_index=True, return_counts=True)
    ii, jj = idx // N, idx % N; S = X[ii] + X[jj]; tr = cKDTree(S); w = mult.astype(float)
    E4 = float((w ** 2).sum()); res = {}
    for dl in deltas: res[dl] = (tr.count_neighbors(tr, dl, weights=(w, w)) - E4) / float(N) ** 4
    return res
Lp = 40; dl = [0.2, 0.1, 0.05, 0.025, 0.0125, 0.00625, 0.003, 0.0015]
pop = population(Lp, dl)
ratio = {d: pop[d] / d ** 3 for d in dl}
rec("D1_population_data_L40", True, {"delta: fraction of ordered quadruples with 0<|Delta|<=delta": {d: pop[d] for d in dl}, "fraction/delta^3": {d: round(ratio[d], 3) for d in dl}, "L^-1/2": Lp ** -0.5})
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "curv_i_v014_verification.json"), "w"), indent=1, default=str)
print("ALL PASS" if all(v["pass"] for v in R.values()) else "SOME FAIL")
