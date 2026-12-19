# CURV-I v013 verification: discrete<->continuum transfer; arithmetic classification of exact additive resonances.
import sys, os, json, math, itertools, time
from collections import defaultdict
import numpy as np, mpmath as mp
from scipy.special import gammaln
from decimal import Decimal, getcontext
R = {}
def rec(k, ok, info): R[k] = {"pass": bool(ok), "info": info}; print(k, "PASS" if ok else "FAIL", str(info)[:300], flush=True)
rng = np.random.default_rng(2026)
def pts_of(L): return [(a, b, L - a - b) for a in range(L + 1) for b in range(L + 1 - a)]
def omega(pts, L):
    lw = np.array([gammaln(L + 1) - sum(gammaln(c + 1) for c in k) + gammaln(1.5) - gammaln(L + 1.5) + sum(gammaln(c + .5) - gammaln(.5) for c in k) for k in pts])
    w = np.exp(lw); return w
# ---------- A. transfer ----------
def coupled_diff(L, a_fun, xs, n=300000):
    P = rng.dirichlet([.5, .5, .5], n); K = np.array([rng.multinomial(L, p) for p in P])
    xiK = 2 * np.sqrt(K / L); Phi = 2 * np.sqrt(P); aK = a_fun(K); out = []
    for x in xs:
        d = aK * (np.exp(1j * (xiK @ x)) - np.exp(1j * (Phi @ x)))
        out.append((abs(d.mean()), 4 * d.std() / math.sqrt(n)))
    return out
xs = [np.array(v, float) for v in ([3, 0, 0], [0, 5, 5], [8, 8, 8], [1, 2, 3])]
res = {}; ok = True
for L in (5, 20, 100):
    cts = {}
    def afun(K, L=L):   # a_k = unimodular, deterministic function of k
        return np.exp(1j * (0.7 * K[:, 0] + 1.9 * K[:, 1] ** 1.0 / (1 + K[:, 2])))
    cd = coupled_diff(L, afun, xs)
    for x, (m, se) in zip(xs, cd):
        bound = math.sqrt(30 / L) * np.linalg.norm(x); ok &= (m <= bound + se)
        res[(L, tuple(x))] = (round(m, 4), round(bound, 3))
rec("A1_pointwise_transfer_bound", ok, {str(k): v for k, v in list(res.items())[:6]})
# tower identity: E[a_K e^{ix.Phi(P)}] = E[f_L(Phi P) e^{ix.Phi(P)}] with f_L(p)=E[a_K|P=p]
L = 10; pts = pts_of(L); ka = np.array(pts); aL = np.exp(1j * (0.7 * ka[:, 0] + 1.9 * ka[:, 1] / (1 + ka[:, 2])))
n = 200000; P = rng.dirichlet([.5, .5, .5], n)
lg = gammaln(L + 1) - gammaln(ka + 1).sum(1)
logpmf = lg[None, :] + (ka[None, :, :] * np.log(P[:, None, :])).sum(2)
fL = (np.exp(logpmf) * aL[None, :]).sum(1)
x = np.array([2., 1., 3.]); lhs1 = np.mean(fL * np.exp(1j * (2 * np.sqrt(P) @ x)))
K = np.array([rng.multinomial(L, p) for p in P]); idx = {k: i for i, k in enumerate(pts)}
aK = aL[[idx[tuple(k)] for k in K]]; lhs2 = np.mean(aK * np.exp(1j * (2 * np.sqrt(P) @ x)))
rec("A2_tower_identity_f_L", abs(lhs1 - lhs2) < 0.012 and np.max(np.abs(fL)) <= 1 + 1e-9, {"E f_L e^{ix.Phi}": complex(lhs1), "E a_K e^{ix.Phi}": complex(lhs2), "max|f_L|": float(np.max(np.abs(fL)))})
qv = [1, 2, 3.5, 4, 6]
ok = all(abs(mp.quad(lambda t: 4 * mp.pi * t ** (q + 2), [0, 2.5]) - 4 * mp.pi * mp.mpf(2.5) ** (q + 3) / (q + 3)) < 1e-9 for q in qv)
rec("A3_ball_moment_formula", ok, {"int_{B_R}|x|^q = 4 pi R^{q+3}/(q+3)": True, "A(q)=C_q+sqrt(30)(4pi/(q+3))^{1/q}": {q: round(math.sqrt(30) * (4 * math.pi / (q + 3)) ** (1 / q), 3) for q in qv}})
# reverse direction: smoothing error ||f - T_L f||_{L1(Jeffreys)} <= Lip sqrt(120/L)   (f(xi)=xi_1, Lip=1)
def smooth_err(L, n=20000):
    pts = pts_of(L); ka = np.array(pts, float); al = ka + .5; s = L + 1.5
    ak = 2 * np.exp(gammaln(al[:, 0] + .5) + gammaln(s) - gammaln(al[:, 0]) - gammaln(s + .5))   # E[2 sqrt(P1)|K=k]
    lg = gammaln(L + 1) - gammaln(ka + 1).sum(1); P = rng.dirichlet([.5, .5, .5], n); tot = 0.0
    for c in range(0, n, 500):
        Pc = P[c:c + 500]; lp = lg[None, :] + (ka[None, :, :] * np.log(Pc[:, None, :])).sum(2)
        Tf = (np.exp(lp) * ak[None, :]).sum(1); tot += np.abs(2 * np.sqrt(Pc[:, 0]) - Tf).sum()
    return tot / n
se = {L: smooth_err(L) for L in (10, 40, 100)}
rec("A4_reverse_smoothing_bound", all(se[L] <= math.sqrt(120 / L) for L in se) and se[100] < se[40] < se[10] and se[10] / se[100] > 2, {L: (round(v, 4), round(math.sqrt(120 / L), 3)) for L, v in se.items()})
# ---------- B. classification of exact additive resonances ----------
getcontext().prec = 60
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
Nn = 250
groups_num = defaultdict(list); groups_can = defaultdict(list)
for a in range(0, Nn + 1):
    for b in range(a, Nn + 1):
        v = (Decimal(a).sqrt() + Decimal(b).sqrt()).quantize(Decimal(10) ** -40)
        groups_num[v].append((a, b))
        d = defaultdict(int)
        for t in (a, b):
            if t: m, s = sf(t); d[m] += s
        groups_can[tuple(sorted(d.items()))].append((a, b))
pn = sorted(sorted(g) for g in groups_num.values()); pc = sorted(sorted(g) for g in groups_can.values())
def is_single_class_or_trivial(g):
    return True
rec("B1_square_root_relation_classification", pn == pc, {"pairs a<=b<=250": sum(len(g) for g in pn), "classes": len(pn), "nontrivial groups (size>1)": sum(1 for g in pn if len(g) > 1), "example": [g for g in pn if len(g) > 1 and (8, 18) in g or (0, 50) in g][:1]})
# check: every group of size>1 consists of pairs all lying in one squarefree class (zero allowed)
ok = True
for g in pn:
    if len(g) > 1:
        cl = {sf(t)[0] for p in g for t in p if t}
        ok &= len(cl) == 1
rec("B2_nontrivial_relations_single_squarefree_class", ok, {"statement": "sqrt a+sqrt b=sqrt c+sqrt d with {a,b}!={c,d} iff all nonzero terms are m*s^2 for one squarefree m and s_a+s_b=s_c+s_d"})
# exact enumeration of resonances among generated frequencies, classified
def exact_key(k):
    out = []
    for c in k:
        out.append(sf(c))
    return out
def vec_pair_key(k1, k2):
    key = []
    for i in range(3):
        d = defaultdict(int)
        for k in (k1, k2):
            if k[i]: m, s = sf(k[i]); d[m] += s
        key.append(tuple(sorted(d.items())))
    return tuple(key)
def exact_resonances(L):
    pts = pts_of(L); gp = defaultdict(list)
    for i, a in enumerate(pts):
        for j, b in enumerate(pts): gp[vec_pair_key(a, b)].append((i, j))
    E4 = sum(len(g) ** 2 for g in gp.values()); N = len(pts); triv = 2 * N * N - N
    types = defaultdict(int)
    for g in gp.values():
        if len(g) < 2: continue
        for (i, j) in g:
            for (k, l) in g:
                if {i, j} == {k, l} and sorted((i, j)) == sorted((k, l)): continue
                A = [pts[i], pts[j], pts[k], pts[l]]; t = []
                for c in range(3):
                    v = [A[r][c] for r in range(4)]
                    if sorted(v[:2]) == sorted(v[2:]): t.append("T")
                    else: t.append("S")
                types["".join(sorted(t))] += 1
    return N, E4, triv, dict(types)
ex = {L: exact_resonances(L) for L in (8, 12, 16, 24)}
for L, (N, E4, triv, ty) in ex.items(): print(" exact L=%d: nontrivial=%d types=%s" % (L, E4 - triv, ty))
rec("B3_exact_enumeration_types", all(sum(ty.values()) == E4 - triv for (N, E4, triv, ty) in ex.values()), {L: {"nontrivial": v[1] - v[2], "types": v[3]} for L, v in ex.items()})
# hash-based count (fast) for larger L, validated against exact on small L
Pm = (1 << 61) - 1; Hh = {}
def Hval(i, m):
    if (i, m) not in Hh: Hh[(i, m)] = int(rng.integers(1, Pm))
    return Hh[(i, m)]
def energy_hash(L):
    pts = pts_of(L); N = len(pts); key = np.zeros(N, dtype=np.uint64)
    for j, k in enumerate(pts):
        t = 0
        for i in range(3):
            m, s = sf(k[i]); t = (t + s * Hval(i, m)) % Pm
        key[j] = t
    w = omega(pts, L); w = w / w.sum()
    pk = ((key[:, None] + key[None, :]) % np.uint64(Pm)).ravel(); pw = (w[:, None] * w[None, :]).ravel()
    u, inv, cnt = np.unique(pk, return_inverse=True, return_counts=True)
    E4 = sum(int(c) ** 2 for c in cnt); sw = np.bincount(inv, weights=pw); W = float((sw ** 2).sum())
    s2 = float((w ** 2).sum()); s4 = float((w ** 4).sum()); TW = 2 * s2 * s2 - s4
    return N, E4 - (2 * N * N - N), W, TW
tab = {}
for L in (8, 12, 16, 24, 32, 48, 64, 80, 100):
    N, nt, W, TW = energy_hash(L); tab[L] = (N, nt, (W - TW) / TW)
okh = all(tab[L][1] == ex[L][1] - ex[L][2] for L in ex)
sl = math.log(tab[100][1] / tab[32][1]) / math.log(100 / 32)
rec("B4_hash_count_matches_exact_and_table", okh and tab[100][1] < 1e-3 * (2 * tab[100][0] ** 2), {"L:(N, nontrivial ordered quadruples, weighted nontriv/trivial)": {L: (v[0], v[1], round(v[2], 4)) for L, v in tab.items()}, "log-log slope L=32..100 of nontrivial count": round(sl, 2), "trivial count ~ 2N^2 ~ L^4": True})
# generic real discretization: no nontrivial coincidences
Ng = 561; Pg = rng.dirichlet([.5, .5, .5], Ng); Xg = 2 * np.sqrt(Pg)
S = (Xg[:, None, :] + Xg[None, :, :]).reshape(-1, 3); order = np.lexsort((S[:, 2], S[:, 1], S[:, 0])); Ss = S[order]
close = np.sum(np.all(np.abs(np.diff(Ss, axis=0)) < 1e-10, axis=1))
# pairs (i,j),(j,i) coincide exactly: expect close == N(N-1)/2 only
rec("B5_generic_discretization_has_only_trivial_coincidences", int(close) == Ng * (Ng - 1) // 2, {"coincident pair-sums": int(close), "N(N-1)/2": Ng * (Ng - 1) // 2})
# ---------- C. decay of the continuum orthant measure (exploratory) ----------
def ext_orthant(t, M=2400):
    th = (np.arange(M) + .5) * (math.pi / 2) / M; ph = (np.arange(M) + .5) * (math.pi / 2) / M
    T, Pp = np.meshgrid(th, ph, indexing="ij"); d = np.array([1, 1, 1]) / math.sqrt(3)
    xi = 2 * np.stack([np.sin(T) * np.cos(Pp), np.sin(T) * np.sin(Pp), np.cos(T)])
    ph_ = t * (d[0] * xi[0] + d[1] * xi[1] + d[2] * xi[2]); wgt = np.sin(T)
    return abs((wgt * np.exp(1j * ph_)).sum() * (math.pi / 2 / M) ** 2 / (math.pi / 2))
dec = {t: ext_orthant(t) for t in (10, 20, 40)}
rec("C1_orthant_extension_decays_like_1_over_t", abs(dec[10] * 10 / (dec[40] * 40) - 1) < 0.15 and dec[40] * 40 > 0.2, {t: (round(v, 5), round(v * t, 4)) for t, v in dec.items()})
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "curv_i_v013_verification.json"), "w"), indent=1, default=str)
print("ALL PASS" if all(v["pass"] for v in R.values()) else "SOME FAIL")
